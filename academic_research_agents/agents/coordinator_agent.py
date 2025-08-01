"""
Coordinator Agent - Orchestrates multi-agent workflows
"""

from typing import Dict, Any, List, Optional
import asyncio
from datetime import datetime

from ..base_agent import BaseAgent, AgentResult, MessageType
from ..config import AgentType, WorkflowType, AGENT_CONFIGS, WORKFLOW_TEMPLATES

class CoordinatorAgent(BaseAgent):
    """Agent that coordinates workflows between other agents"""
    
    def __init__(self, agent_id: str = "coordinator-agent", 
                 agents: Optional[Dict[AgentType, BaseAgent]] = None,
                 config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.agent_config = AGENT_CONFIGS[AgentType.COORDINATOR]
        self.agents = agents or {}
        self.active_workflows: Dict[str, Dict] = {}
    
    async def _setup_resources(self) -> None:
        """Initialize coordinator resources"""
        # Initialize all managed agents
        if self.agents:
            init_tasks = []
            for agent in self.agents.values():
                if agent and agent != self:
                    init_tasks.append(agent.initialize())
            if init_tasks:
                await asyncio.gather(*init_tasks)
        
        self.logger.info("Coordinator agent initialized")
    
    async def _cleanup_resources(self) -> None:
        """Cleanup coordinator resources"""
        # Cleanup all managed agents
        if self.agents:
            cleanup_tasks = []
            for agent in self.agents.values():
                if agent and agent != self:
                    cleanup_tasks.append(agent.cleanup())
            if cleanup_tasks:
                await asyncio.gather(*cleanup_tasks)
    
    def get_capabilities(self) -> List[str]:
        """Return list of agent capabilities"""
        return [cap.name for cap in self.agent_config.capabilities]
    
    async def process(self, task: Dict[str, Any]) -> AgentResult:
        """Process coordinator tasks"""
        start_time = datetime.now()
        task_type = task.get("type", "")
        
        try:
            if task_type == "workflow":
                result = await self._execute_workflow(task)
            elif task_type == "orchestrate":
                result = await self._orchestrate_agents(task)
            elif task_type == "status":
                result = await self._get_workflow_status(task)
            else:
                return self.create_result(
                    False,
                    errors=[f"Unknown task type: {task_type}"]
                )
            
            return self.create_result(
                True,
                data=result,
                start_time=start_time
            )
            
        except Exception as e:
            self.logger.error(f"Error in coordinator: {str(e)}")
            return self.create_result(
                False,
                errors=[str(e)],
                start_time=start_time
            )
    
    async def _execute_workflow(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a predefined workflow"""
        workflow_type_str = task.get("workflow_type", "")
        parameters = task.get("parameters", {})
        options = task.get("options", {})
        
        try:
            workflow_type = WorkflowType(workflow_type_str)
        except ValueError:
            raise ValueError(f"Invalid workflow type: {workflow_type_str}")
        
        # Get workflow template
        if workflow_type not in WORKFLOW_TEMPLATES:
            raise ValueError(f"No template for workflow: {workflow_type.value}")
        
        workflow_stages = WORKFLOW_TEMPLATES[workflow_type]
        workflow_id = f"{workflow_type.value}_{datetime.now().timestamp()}"
        
        # Initialize workflow tracking
        self.active_workflows[workflow_id] = {
            "type": workflow_type.value,
            "status": "running",
            "stages": {stage.name: "pending" for stage in workflow_stages},
            "results": {},
            "start_time": datetime.now()
        }
        
        # Execute workflow stages
        stage_results = {}
        workflow_data = parameters.copy()
        
        for stage in workflow_stages:
            self.logger.info(f"Executing stage: {stage.name}")
            self.active_workflows[workflow_id]["stages"][stage.name] = "running"
            
            # Check if stage can run in parallel
            if stage.parallel_with:
                # Execute parallel stages
                parallel_results = await self._execute_parallel_stages(
                    stage, stage.parallel_with, workflow_data, workflow_stages
                )
                stage_results.update(parallel_results)
            else:
                # Execute single stage
                stage_result = await self._execute_stage(stage, workflow_data)
                stage_results[stage.name] = stage_result
                
                # Update workflow data with stage outputs
                if stage_result["success"]:
                    for output_key in stage.expected_outputs:
                        if output_key in stage_result["data"]:
                            workflow_data[output_key] = stage_result["data"][output_key]
            
            self.active_workflows[workflow_id]["stages"][stage.name] = "completed"
            self.active_workflows[workflow_id]["results"][stage.name] = stage_result
        
        # Finalize workflow
        self.active_workflows[workflow_id]["status"] = "completed"
        self.active_workflows[workflow_id]["end_time"] = datetime.now()
        
        return {
            "workflow_id": workflow_id,
            "workflow_type": workflow_type.value,
            "stages_completed": len(stage_results),
            "results": stage_results,
            "final_outputs": self._extract_final_outputs(stage_results, workflow_stages)
        }
    
    async def _execute_stage(self, stage, workflow_data: Dict) -> Dict[str, Any]:
        """Execute a single workflow stage"""
        # Get the appropriate agent
        agent = self.agents.get(stage.agent_type)
        if not agent:
            return {
                "success": False,
                "error": f"Agent not available: {stage.agent_type.value}",
                "data": {}
            }
        
        # Prepare task for agent
        agent_task = self._prepare_agent_task(stage, workflow_data)
        
        # Execute task
        try:
            result = await agent.process(agent_task)
            return {
                "success": result.success,
                "data": result.data,
                "errors": result.errors,
                "warnings": result.warnings
            }
        except Exception as e:
            self.logger.error(f"Stage {stage.name} failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "data": {}
            }
    
    async def _execute_parallel_stages(self, main_stage, parallel_names: List[str],
                                      workflow_data: Dict, all_stages) -> Dict[str, Any]:
        """Execute stages in parallel"""
        # Find parallel stages
        parallel_stages = [main_stage]
        for stage in all_stages:
            if stage.name in parallel_names:
                parallel_stages.append(stage)
        
        # Execute all parallel stages
        tasks = []
        for stage in parallel_stages:
            tasks.append(self._execute_stage(stage, workflow_data))
        
        results = await asyncio.gather(*tasks)
        
        # Return results mapped by stage name
        return {
            stage.name: result 
            for stage, result in zip(parallel_stages, results)
        }
    
    def _prepare_agent_task(self, stage, workflow_data: Dict) -> Dict[str, Any]:
        """Prepare task for specific agent based on stage"""
        # Map stage requirements to agent task format
        task = {
            "type": self._get_task_type_for_stage(stage),
            "stage_name": stage.name
        }
        
        # Add required inputs from workflow data
        for input_key in stage.required_inputs:
            if input_key in workflow_data:
                task[input_key] = workflow_data[input_key]
        
        return task
    
    def _get_task_type_for_stage(self, stage) -> str:
        """Map workflow stage to agent task type"""
        # This would be more sophisticated in a full implementation
        stage_task_mapping = {
            "literature_search": "search",
            "screening": "appraise",
            "data_extraction": "extract",
            "quality_assessment": "assess_quality",
            "synthesis": "synthesize",
            "writing": "write",
            "citations": "format",
            "editing": "edit"
        }
        
        return stage_task_mapping.get(stage.name, "process")
    
    def _extract_final_outputs(self, stage_results: Dict, stages) -> Dict[str, Any]:
        """Extract final outputs from all stage results"""
        final_outputs = {}
        
        # Get outputs from the last stage
        if stages:
            last_stage = stages[-1]
            last_result = stage_results.get(last_stage.name, {})
            if last_result.get("success") and "data" in last_result:
                final_outputs.update(last_result["data"])
        
        return final_outputs
    
    async def _orchestrate_agents(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Orchestrate custom agent interactions"""
        # Placeholder for custom orchestration logic
        return {"message": "Custom orchestration not yet implemented"}
    
    async def _get_workflow_status(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Get status of active or completed workflows"""
        workflow_id = task.get("workflow_id")
        
        if workflow_id:
            if workflow_id in self.active_workflows:
                return self.active_workflows[workflow_id]
            else:
                return {"error": f"Workflow {workflow_id} not found"}
        else:
            # Return all workflows
            return {
                "active_workflows": [
                    {
                        "id": wf_id,
                        "type": wf_data["type"],
                        "status": wf_data["status"]
                    }
                    for wf_id, wf_data in self.active_workflows.items()
                ]
            }
    
    def register_agent(self, agent_type: AgentType, agent: BaseAgent) -> None:
        """Register an agent with the coordinator"""
        self.agents[agent_type] = agent
        self.logger.info(f"Registered agent: {agent_type.value}")
    
    def unregister_agent(self, agent_type: AgentType) -> None:
        """Unregister an agent"""
        if agent_type in self.agents:
            del self.agents[agent_type]
            self.logger.info(f"Unregistered agent: {agent_type.value}")
"""
MCP Server for Academic Research Agents

This allows the agents to be used as Claude MCP tools.
"""

import asyncio
import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn

from .agents import (
    LiteratureAgent, CriticalAppraisalAgent, DataAnalysisAgent,
    AcademicWritingAgent, CitationAgent, ReviewEditingAgent,
    ResearchDesignAgent, CoordinatorAgent
)
from .config import AgentType, WorkflowType, WORKFLOW_TEMPLATES

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FastAPI app
app = FastAPI(
    title="Academic Research Agents MCP Server",
    description="MCP server for academic research AI agents",
    version="1.0.0"
)

# Request/Response models
class AgentRequest(BaseModel):
    agent_type: str = Field(..., description="Type of agent to use")
    task: Dict[str, Any] = Field(..., description="Task configuration")
    options: Optional[Dict[str, Any]] = Field(default={}, description="Additional options")

class WorkflowRequest(BaseModel):
    workflow_type: str = Field(..., description="Type of workflow to execute")
    parameters: Dict[str, Any] = Field(..., description="Workflow parameters")
    options: Optional[Dict[str, Any]] = Field(default={}, description="Additional options")

class AgentResponse(BaseModel):
    success: bool
    data: Any
    errors: List[str] = []
    warnings: List[str] = []
    metadata: Dict[str, Any] = {}
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

# Agent registry
class AgentRegistry:
    """Manages agent instances"""
    
    def __init__(self):
        self.agents: Dict[AgentType, Any] = {}
        self._initialized = False
    
    async def initialize(self):
        """Initialize all agents"""
        if self._initialized:
            return
            
        logger.info("Initializing agents...")
        
        # Create agent instances
        self.agents = {
            AgentType.LITERATURE: LiteratureAgent("mcp-literature"),
            AgentType.APPRAISAL: CriticalAppraisalAgent("mcp-appraisal"),
            AgentType.DATA_ANALYSIS: DataAnalysisAgent("mcp-analysis"),
            AgentType.WRITING: AcademicWritingAgent("mcp-writing"),
            AgentType.CITATION: CitationAgent("mcp-citation"),
            AgentType.EDITING: ReviewEditingAgent("mcp-editing"),
            AgentType.RESEARCH_DESIGN: ResearchDesignAgent("mcp-design"),
            AgentType.COORDINATOR: CoordinatorAgent("mcp-coordinator", self.agents)
        }
        
        # Initialize each agent
        init_tasks = [agent.initialize() for agent in self.agents.values()]
        await asyncio.gather(*init_tasks)
        
        self._initialized = True
        logger.info("All agents initialized")
    
    async def cleanup(self):
        """Cleanup all agents"""
        if not self._initialized:
            return
            
        cleanup_tasks = [agent.cleanup() for agent in self.agents.values()]
        await asyncio.gather(*cleanup_tasks)
        self._initialized = False
    
    def get_agent(self, agent_type: AgentType) -> Any:
        """Get agent by type"""
        return self.agents.get(agent_type)

# Global agent registry
agent_registry = AgentRegistry()

# MCP Tool definitions
MCP_TOOLS = [
    {
        "name": "literature_search",
        "description": "Search academic literature across multiple databases",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                },
                "databases": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Databases to search (pubmed, arxiv, semantic_scholar)"
                },
                "max_results": {
                    "type": "integer",
                    "description": "Maximum results to return",
                    "default": 50
                },
                "filters": {
                    "type": "object",
                    "description": "Search filters (e.g., year range, study type)"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "critical_appraisal",
        "description": "Critically appraise research papers for quality and bias",
        "parameters": {
            "type": "object",
            "properties": {
                "papers": {
                    "type": "array",
                    "description": "Papers to appraise"
                },
                "appraisal_type": {
                    "type": "string",
                    "description": "Type of appraisal (bias, quality, methodology)"
                },
                "framework": {
                    "type": "string",
                    "description": "Appraisal framework to use"
                }
            },
            "required": ["papers"]
        }
    },
    {
        "name": "analyze_data",
        "description": "Perform statistical analysis on research data",
        "parameters": {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "description": "Data to analyze"
                },
                "analysis_type": {
                    "type": "string",
                    "description": "Type of analysis (descriptive, inferential, meta-analysis)"
                },
                "visualization": {
                    "type": "boolean",
                    "description": "Generate visualizations",
                    "default": true
                }
            },
            "required": ["data", "analysis_type"]
        }
    },
    {
        "name": "write_paper",
        "description": "Generate academic paper draft or sections",
        "parameters": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "object",
                    "description": "Content to write about"
                },
                "section": {
                    "type": "string",
                    "description": "Paper section to write (intro, methods, results, discussion)"
                },
                "style": {
                    "type": "string",
                    "description": "Writing style/journal format"
                }
            },
            "required": ["content"]
        }
    },
    {
        "name": "manage_citations",
        "description": "Format and manage citations and references",
        "parameters": {
            "type": "object",
            "properties": {
                "references": {
                    "type": "array",
                    "description": "References to format"
                },
                "style": {
                    "type": "string",
                    "description": "Citation style (APA, MLA, Chicago, Vancouver)"
                },
                "check_accuracy": {
                    "type": "boolean",
                    "description": "Verify citation accuracy",
                    "default": true
                }
            },
            "required": ["references", "style"]
        }
    },
    {
        "name": "systematic_review",
        "description": "Conduct a systematic review following PRISMA guidelines",
        "parameters": {
            "type": "object",
            "properties": {
                "research_question": {
                    "type": "string",
                    "description": "Research question for the review"
                },
                "protocol": {
                    "type": "object",
                    "description": "Review protocol with search strategy and criteria"
                },
                "databases": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Databases to search"
                }
            },
            "required": ["research_question"]
        }
    }
]

@app.on_event("startup")
async def startup_event():
    """Initialize agents on startup"""
    await agent_registry.initialize()

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup agents on shutdown"""
    await agent_registry.cleanup()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Academic Research Agents MCP Server",
        "version": "1.0.0",
        "status": "running",
        "available_agents": [agent.value for agent in AgentType],
        "available_workflows": [workflow.value for workflow in WorkflowType]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    agent_statuses = {}
    for agent_type, agent in agent_registry.agents.items():
        status = await agent.health_check()
        agent_statuses[agent_type.value] = status
    
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "agents": agent_statuses
    }

@app.get("/tools")
async def list_tools():
    """List available MCP tools"""
    return {"tools": MCP_TOOLS}

@app.post("/agent/execute", response_model=AgentResponse)
async def execute_agent_task(request: AgentRequest):
    """Execute a task with a specific agent"""
    try:
        # Parse agent type
        agent_type = AgentType(request.agent_type)
        agent = agent_registry.get_agent(agent_type)
        
        if not agent:
            raise HTTPException(status_code=404, detail=f"Agent {request.agent_type} not found")
        
        # Execute task
        result = await agent.process(request.task)
        
        return AgentResponse(
            success=result.success,
            data=result.data,
            errors=result.errors,
            warnings=result.warnings,
            metadata=result.metadata
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid agent type: {request.agent_type}")
    except Exception as e:
        logger.error(f"Error executing agent task: {e}")
        return AgentResponse(
            success=False,
            data=None,
            errors=[str(e)],
            metadata={"agent_type": request.agent_type}
        )

@app.post("/workflow/execute", response_model=AgentResponse)
async def execute_workflow(request: WorkflowRequest):
    """Execute a predefined workflow"""
    try:
        # Parse workflow type
        workflow_type = WorkflowType(request.workflow_type)
        
        # Get coordinator agent
        coordinator = agent_registry.get_agent(AgentType.COORDINATOR)
        
        # Create workflow task
        workflow_task = {
            "type": "workflow",
            "workflow_type": workflow_type.value,
            "parameters": request.parameters,
            "options": request.options
        }
        
        # Execute workflow
        result = await coordinator.process(workflow_task)
        
        return AgentResponse(
            success=result.success,
            data=result.data,
            errors=result.errors,
            warnings=result.warnings,
            metadata={
                "workflow_type": workflow_type.value,
                "duration_ms": result.duration_ms
            }
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid workflow type: {request.workflow_type}")
    except Exception as e:
        logger.error(f"Error executing workflow: {e}")
        return AgentResponse(
            success=False,
            data=None,
            errors=[str(e)],
            metadata={"workflow_type": request.workflow_type}
        )

@app.post("/mcp/{tool_name}")
async def execute_mcp_tool(tool_name: str, parameters: Dict[str, Any]):
    """Execute MCP tool by name"""
    
    # Map tool names to agent tasks
    tool_mapping = {
        "literature_search": (AgentType.LITERATURE, lambda p: {
            "type": "search",
            "query": p["query"],
            "databases": p.get("databases", ["pubmed", "arxiv"]),
            "max_results": p.get("max_results", 50),
            "filters": p.get("filters", {})
        }),
        "critical_appraisal": (AgentType.APPRAISAL, lambda p: {
            "type": "appraise",
            "papers": p["papers"],
            "appraisal_type": p.get("appraisal_type", "quality"),
            "framework": p.get("framework", "default")
        }),
        "analyze_data": (AgentType.DATA_ANALYSIS, lambda p: {
            "type": "analyze",
            "data": p["data"],
            "analysis_type": p["analysis_type"],
            "visualization": p.get("visualization", True)
        }),
        "write_paper": (AgentType.WRITING, lambda p: {
            "type": "write",
            "content": p["content"],
            "section": p.get("section", "full"),
            "style": p.get("style", "default")
        }),
        "manage_citations": (AgentType.CITATION, lambda p: {
            "type": "format",
            "references": p["references"],
            "style": p["style"],
            "check_accuracy": p.get("check_accuracy", True)
        }),
        "systematic_review": (AgentType.COORDINATOR, lambda p: {
            "type": "workflow",
            "workflow_type": "systematic_review",
            "parameters": p
        })
    }
    
    if tool_name not in tool_mapping:
        raise HTTPException(status_code=404, detail=f"Tool {tool_name} not found")
    
    agent_type, task_builder = tool_mapping[tool_name]
    
    try:
        # Build task from parameters
        task = task_builder(parameters)
        
        # Get agent
        agent = agent_registry.get_agent(agent_type)
        
        # Execute task
        result = await agent.process(task)
        
        return {
            "success": result.success,
            "result": result.data,
            "errors": result.errors,
            "warnings": result.warnings
        }
        
    except Exception as e:
        logger.error(f"Error executing MCP tool {tool_name}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

def main():
    """Main entry point for MCP server"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Academic Research Agents MCP Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind to")
    parser.add_argument("--port", type=int, default=8080, help="Port to bind to")
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    
    args = parser.parse_args()
    
    uvicorn.run(
        "academic_research_agents.mcp_server:app",
        host=args.host,
        port=args.port,
        reload=args.reload
    )

if __name__ == "__main__":
    main()
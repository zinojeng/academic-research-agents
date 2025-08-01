# Coordinator Agent

## Overview

The Coordinator Agent serves as the orchestrator for complex research workflows, managing multiple specialized agents to complete comprehensive academic tasks. It ensures seamless collaboration between agents, maintains workflow state, and delivers integrated results.

## Core Capabilities

### 1. Workflow Management
- Sequential task execution
- Parallel agent coordination
- Dependency resolution
- State management
- Error recovery
- Progress tracking

### 2. Predefined Workflows
- **Systematic Review**: Complete PRISMA-compliant reviews
- **Meta-Analysis**: From search to forest plots
- **Literature Review**: Comprehensive literature synthesis
- **Empirical Research**: Study design to manuscript
- **Grant Writing**: Proposal development workflow
- **Manuscript Preparation**: Draft to submission-ready

### 3. Agent Orchestration
- Task delegation
- Result aggregation
- Inter-agent communication
- Resource allocation
- Conflict resolution
- Quality assurance

### 4. Custom Workflows
- Workflow definition
- Agent selection
- Task sequencing
- Conditional branching
- Loop handling
- Dynamic adaptation

## Functions

### `execute_workflow`
Run a predefined research workflow.

**Parameters:**
- `workflow_type` (string, required): Type of workflow ["systematic_review", "meta_analysis", "literature_review"]
- `parameters` (object, required): Workflow-specific parameters
- `options` (object): Execution options
- `agents` (array): Specific agents to use

**Example:**
```python
{
    "type": "execute_workflow",
    "workflow_type": "systematic_review",
    "parameters": {
        "research_question": "Effectiveness of telehealth for mental health",
        "databases": ["pubmed", "psychinfo", "cochrane"],
        "inclusion_criteria": ["RCTs", "adults", "depression or anxiety"],
        "exclusion_criteria": ["protocols", "children"]
    },
    "options": {
        "parallel_execution": true,
        "save_intermediate": true
    }
}
```

### `orchestrate`
Create and run custom agent workflow.

**Parameters:**
- `tasks` (array, required): Ordered list of tasks
- `dependencies` (object): Task dependencies
- `agents_config` (object): Agent-specific settings
- `error_handling` (string): How to handle errors ["stop", "continue", "retry"]

**Example:**
```python
{
    "type": "orchestrate",
    "tasks": [
        {
            "id": "search",
            "agent": "literature",
            "action": "search",
            "params": {"query": "AI in healthcare"}
        },
        {
            "id": "appraise",
            "agent": "appraisal",
            "action": "assess_quality",
            "depends_on": ["search"]
        },
        {
            "id": "analyze",
            "agent": "data_analysis",
            "action": "meta_analysis",
            "depends_on": ["appraise"]
        }
    ],
    "error_handling": "retry"
}
```

### `status`
Get workflow execution status.

**Parameters:**
- `workflow_id` (string): Specific workflow ID
- `include_details` (boolean): Include task-level details
- `format` (string): Output format ["summary", "detailed", "timeline"]

**Example:**
```python
{
    "type": "status",
    "workflow_id": "sr_2024_001",
    "include_details": true,
    "format": "timeline"
}
```

### `coordinate_agents`
Manage real-time agent collaboration.

**Parameters:**
- `agents` (array, required): Agents to coordinate
- `task` (object, required): Collaborative task
- `communication_mode` (string): How agents communicate ["sequential", "parallel", "interactive"]
- `consensus_method` (string): Decision making ["unanimous", "majority", "weighted"]

**Example:**
```python
{
    "type": "coordinate_agents",
    "agents": ["appraisal", "data_analysis"],
    "task": {
        "type": "quality_assessment",
        "papers": paper_list
    },
    "communication_mode": "interactive",
    "consensus_method": "weighted"
}
```

### `manage_project`
Oversee complete research project.

**Parameters:**
- `project_type` (string, required): Type of project
- `phases` (array): Project phases
- `timeline` (object): Time constraints
- `deliverables` (array): Expected outputs

**Example:**
```python
{
    "type": "manage_project",
    "project_type": "research_paper",
    "phases": [
        "literature_review",
        "study_design",
        "data_collection",
        "analysis",
        "writing"
    ],
    "timeline": {
        "start_date": "2024-01-01",
        "end_date": "2024-12-31",
        "milestones": [...]
    },
    "deliverables": ["manuscript", "datasets", "code"]
}
```

## Predefined Workflows

### Systematic Review Workflow
```
1. Protocol Development (Research Design Agent)
   - Formulate PICO question
   - Define inclusion/exclusion criteria
   - Register protocol

2. Literature Search (Literature Agent)
   - Execute search strategy
   - Download papers
   - Remove duplicates

3. Screening (Literature + Appraisal Agents)
   - Title/abstract screening
   - Full-text screening
   - Document decisions

4. Quality Assessment (Appraisal Agent)
   - Apply quality tools
   - Risk of bias assessment
   - Create quality matrix

5. Data Extraction (Data Analysis Agent)
   - Extract outcomes
   - Standardize data
   - Handle missing data

6. Synthesis (Data Analysis Agent)
   - Statistical analysis
   - Create visualizations
   - Sensitivity analyses

7. Writing (Writing Agent)
   - Draft manuscript
   - PRISMA compliance
   - Generate tables/figures

8. Finalization (Citation + Editing Agents)
   - Format references
   - Polish text
   - Submission preparation
```

### Meta-Analysis Workflow
```
1. Problem Definition
2. Search Strategy Development
3. Study Selection
4. Data Extraction
5. Quality Assessment
6. Statistical Analysis
7. Publication Bias Assessment
8. Report Writing
```

### Grant Proposal Workflow
```
1. Literature Review
2. Gap Analysis
3. Hypothesis Development
4. Study Design
5. Budget Planning
6. Writing Sections
7. Integration & Editing
8. Final Review
```

## Usage Examples

### Running Systematic Review
```
User: "Conduct a systematic review on AI applications in radiology diagnosis"

Coordinator Action:
1. Initiates systematic review workflow
2. Delegates literature search to Literature Agent
3. Coordinates screening between agents
4. Manages quality assessment process
5. Oversees data extraction
6. Supervises meta-analysis
7. Orchestrates manuscript writing
8. Ensures all steps follow PRISMA
9. Delivers complete review package
```

### Custom Research Workflow
```
User: "Analyze trends in my field and write a perspective paper"

Coordinator Action:
1. Plans custom workflow
2. Literature Agent: searches recent papers
3. Data Agent: analyzes publication trends
4. Literature Agent: identifies key themes
5. Writing Agent: drafts perspective
6. Citation Agent: formats references
7. Editing Agent: polishes manuscript
8. Delivers finished paper
```

### Multi-Agent Collaboration
```
User: "Three papers need different analyses then combined interpretation"

Coordinator Action:
1. Assigns papers to agents
2. Parallel processing:
   - Agent 1: Statistical analysis
   - Agent 2: Qualitative synthesis
   - Agent 3: Quality assessment
3. Collects all results
4. Facilitates agent discussion
5. Synthesizes findings
6. Produces integrated report
```

## Best Practices

### For Workflow Design
1. **Define clear objectives**: Specific end goals
2. **Map dependencies**: Understand task relationships
3. **Plan contingencies**: Handle potential failures
4. **Set checkpoints**: Quality control points
5. **Document decisions**: Maintain audit trail

### For Agent Coordination
1. **Clear task allocation**: No ambiguity
2. **Standardize interfaces**: Consistent data formats
3. **Monitor progress**: Real-time tracking
4. **Handle conflicts**: Resolution strategies
5. **Aggregate effectively**: Meaningful synthesis

### For Error Handling
1. **Graceful degradation**: Partial results better than none
2. **Retry logic**: Transient failure handling
3. **Alternative paths**: Backup strategies
4. **User notification**: Transparent communication
5. **State preservation**: Resume capabilities

### For Performance
1. **Parallel execution**: When possible
2. **Resource management**: Prevent bottlenecks
3. **Caching strategies**: Reuse results
4. **Progressive delivery**: Intermediate outputs
5. **Scalability planning**: Handle large projects

## Workflow States

### Task States
- **Pending**: Not yet started
- **Assigned**: Delegated to agent
- **Running**: Currently executing
- **Completed**: Successfully finished
- **Failed**: Error occurred
- **Skipped**: Conditional skip

### Workflow States
- **Initialized**: Setup complete
- **Running**: In progress
- **Paused**: Temporarily stopped
- **Completed**: All tasks done
- **Failed**: Critical error
- **Cancelled**: User terminated

## Output Formats

### Workflow Status
```json
{
    "workflow_id": "sr_2024_001",
    "type": "systematic_review",
    "status": "running",
    "progress": {
        "total_tasks": 8,
        "completed_tasks": 3,
        "current_task": "screening",
        "percentage": 37.5
    },
    "stages": {
        "protocol": "completed",
        "search": "completed",
        "screening": "running",
        "quality_assessment": "pending"
    },
    "estimated_completion": "2024-03-15T14:00:00Z"
}
```

### Execution Report
```json
{
    "workflow_summary": {
        "type": "meta_analysis",
        "duration_hours": 4.5,
        "agents_used": 5,
        "tasks_completed": 12,
        "success_rate": 100
    },
    "results": {
        "papers_found": 156,
        "papers_included": 23,
        "pooled_effect": 0.72,
        "confidence_interval": [0.61, 0.85]
    },
    "deliverables": {
        "manuscript": "path/to/manuscript.docx",
        "figures": ["forest_plot.png", "funnel_plot.png"],
        "data": "extracted_data.csv",
        "prisma_diagram": "prisma_flow.png"
    }
}
```

### Agent Coordination Log
```json
{
    "coordination_event": {
        "timestamp": "2024-03-01T10:30:00Z",
        "agents": ["literature", "appraisal"],
        "task": "paper_screening",
        "communication": [
            {
                "from": "literature",
                "to": "appraisal",
                "message": "Found 45 potential papers",
                "data": "paper_list.json"
            },
            {
                "from": "appraisal",
                "to": "literature",
                "message": "Need full text for 12 papers",
                "data": "pdf_requests.json"
            }
        ],
        "outcome": "success"
    }
}
```

## Integration Features

### With External Systems
- Project management tools
- Reference managers
- Cloud storage
- Version control
- Collaboration platforms

### With Other Agents
- Bidirectional communication
- Shared state management
- Result aggregation
- Conflict resolution
- Quality assurance

## Common Issues and Solutions

### Workflow Bottlenecks
- **Issue**: One agent slowing workflow
- **Solution**: Parallel processing, caching

### Agent Conflicts
- **Issue**: Disagreement between agents
- **Solution**: Defined resolution protocols

### State Management
- **Issue**: Lost progress on failure
- **Solution**: Checkpoint system

### Resource Constraints
- **Issue**: Too many parallel tasks
- **Solution**: Queue management

## Advanced Features

### Dynamic Workflows
Adapt workflow based on intermediate results.

### Machine Learning
Learn optimal agent combinations.

### Predictive Planning
Estimate completion times and resources.

### Quality Optimization
Automatically improve workflow efficiency.

### Collaborative Intelligence
Multi-agent reasoning and decision making.

### Workflow Templates
Save and reuse successful workflows.

### Performance Analytics
Track and optimize agent performance.
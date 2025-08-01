# Research Design Agent

## Overview

The Research Design Agent assists researchers in planning and designing studies with robust methodology. It helps formulate research questions, select appropriate study designs, calculate sample sizes, and develop comprehensive research protocols that meet scientific standards.

## Core Capabilities

### 1. Research Question Formulation
- PICO/PICOS framework (Population, Intervention, Comparison, Outcome, Study design)
- SPIDER framework (Sample, Phenomenon, Design, Evaluation, Research type)
- Research hypothesis development
- Objective specification
- Scope definition

### 2. Study Design Selection
- **Experimental**: RCT, quasi-experimental, crossover
- **Observational**: Cohort, case-control, cross-sectional
- **Qualitative**: Phenomenology, grounded theory, ethnography
- **Mixed methods**: Convergent, explanatory, exploratory
- **Systematic reviews**: Meta-analysis, scoping, realist

### 3. Sampling & Power
- Sample size calculation
- Power analysis
- Sampling strategies
- Recruitment planning
- Attrition estimation
- Stratification design

### 4. Protocol Development
- Study protocol writing
- Ethics considerations
- Data collection instruments
- Timeline development
- Budget planning
- Risk assessment

### 5. Statistical Planning
- Analysis plan specification
- Variable definition
- Endpoint selection
- Interim analysis planning
- Multiplicity adjustment
- Missing data strategy

## Functions

### `formulate_question`
Develop well-structured research questions.

**Parameters:**
- `topic` (string, required): Research topic/area
- `framework` (string): Framework to use ["PICO", "SPIDER", "custom"]
- `study_type` (string): Type of study planned
- `feasibility_check` (boolean): Assess practicality

**Example:**
```python
{
    "type": "formulate_question",
    "topic": "Exercise intervention for depression",
    "framework": "PICO",
    "study_type": "rct",
    "feasibility_check": true
}
```

### `design_study`
Select and plan appropriate study design.

**Parameters:**
- `research_question` (string, required): Primary research question
- `constraints` (object): Practical limitations
- `outcomes` (array): Primary and secondary outcomes
- `setting` (string): Study setting/context

**Example:**
```python
{
    "type": "design_study",
    "research_question": "Does mindfulness reduce anxiety in students?",
    "constraints": {
        "budget": 50000,
        "timeline_months": 12,
        "available_participants": 200
    },
    "outcomes": ["anxiety_score", "academic_performance"],
    "setting": "university"
}
```

### `calculate_sample_size`
Determine required sample size.

**Parameters:**
- `study_design` (string, required): Design type
- `primary_outcome` (object): Outcome details
- `effect_size` (float): Expected effect
- `power` (float): Desired power (default: 0.8)
- `alpha` (float): Significance level (default: 0.05)
- `attrition_rate` (float): Expected dropout

**Example:**
```python
{
    "type": "calculate_sample_size",
    "study_design": "parallel_rct",
    "primary_outcome": {
        "type": "continuous",
        "baseline_mean": 50,
        "baseline_sd": 10,
        "expected_difference": 5
    },
    "power": 0.8,
    "alpha": 0.05,
    "attrition_rate": 0.15
}
```

### `develop_protocol`
Create comprehensive study protocol.

**Parameters:**
- `study_info` (object, required): Basic study information
- `sections` (array): Protocol sections needed
- `guidelines` (string): Specific guidelines to follow
- `registration` (boolean): Prepare for trial registration

**Example:**
```python
{
    "type": "develop_protocol",
    "study_info": {
        "title": "Efficacy of Drug X for Condition Y",
        "design": "double_blind_rct",
        "duration_months": 24,
        "sites": 5
    },
    "sections": ["background", "methods", "statistics", "ethics"],
    "guidelines": "SPIRIT",
    "registration": true
}
```

### `create_instruments`
Design data collection instruments.

**Parameters:**
- `instrument_type` (string): Type ["questionnaire", "interview", "observation"]
- `constructs` (array): What to measure
- `validated_scales` (boolean): Use existing validated tools
- `language` (string): Primary language

**Example:**
```python
{
    "type": "create_instruments",
    "instrument_type": "questionnaire",
    "constructs": ["quality_of_life", "treatment_satisfaction"],
    "validated_scales": true,
    "language": "en"
}
```

### `plan_analysis`
Develop statistical analysis plan.

**Parameters:**
- `outcomes` (object, required): All study outcomes
- `hypotheses` (array): Study hypotheses
- `analysis_levels` (array): Primary, secondary, exploratory
- `adjustment_method` (string): Multiple testing adjustment

**Example:**
```python
{
    "type": "plan_analysis",
    "outcomes": {
        "primary": ["change_in_pain_score"],
        "secondary": ["quality_of_life", "function"],
        "safety": ["adverse_events"]
    },
    "hypotheses": ["Treatment reduces pain by 30%"],
    "analysis_levels": ["intention_to_treat", "per_protocol"],
    "adjustment_method": "bonferroni"
}
```

## Usage Examples

### Developing RCT Protocol
```
User: "Help me design an RCT for a new diabetes medication"

Agent Action:
1. Formulates PICO question
2. Recommends parallel-group RCT
3. Calculates sample size (n=300)
4. Develops randomization scheme
5. Plans primary endpoint (HbA1c)
6. Designs visit schedule
7. Creates statistical plan
8. Drafts protocol sections
9. Prepares for registration
```

### Qualitative Study Design
```
User: "Design a study to understand patient experiences with chronic pain"

Agent Action:
1. Recommends phenomenological approach
2. Develops interview guide
3. Plans purposive sampling
4. Suggests sample size (n=20-30)
5. Outlines analysis approach
6. Addresses trustworthiness
7. Plans member checking
8. Considers ethical issues
```

### Sample Size Calculation
```
User: "How many participants for detecting 10% improvement with 90% power?"

Agent Action:
1. Clarifies outcome type
2. Requests baseline data
3. Confirms effect size
4. Accounts for clustering
5. Adds dropout buffer
6. Provides scenarios
7. Explains assumptions
8. Suggests alternatives
```

## Best Practices

### For Question Formulation
1. **Be specific**: Avoid vague questions
2. **Make measurable**: Define clear outcomes
3. **Ensure feasible**: Consider resources
4. **Address gaps**: Build on existing knowledge
5. **Stay focused**: One primary question

### For Study Design
1. **Match to question**: Design follows question
2. **Consider ethics**: Minimize harm
3. **Plan for bias**: Build in controls
4. **Be realistic**: Account for limitations
5. **Follow guidelines**: Use reporting standards

### For Sample Size
1. **Use pilot data**: Better estimates
2. **Be conservative**: Smaller effects
3. **Account for loss**: Dropout buffer
4. **Consider clustering**: Adjust if needed
5. **Document assumptions**: Transparency

### For Protocol Development
1. **Follow templates**: SPIRIT, CONSORT
2. **Be detailed**: Enable replication
3. **Plan ahead**: Anticipate issues
4. **Register early**: Before recruitment
5. **Version control**: Track changes

## Study Design Decision Tree

### Quantitative Designs
```
Research Question Type:
├── Causation → Experimental
│   ├── RCT (gold standard)
│   ├── Quasi-experimental
│   └── Single-subject
├── Association → Observational
│   ├── Cohort (prospective/retrospective)
│   ├── Case-control
│   └── Cross-sectional
└── Description → Descriptive
    ├── Case series
    ├── Case report
    └── Ecological
```

### Qualitative Designs
```
Research Purpose:
├── Lived Experience → Phenomenology
├── Process/Theory → Grounded Theory
├── Culture → Ethnography
├── Stories → Narrative
└── Case → Case Study
```

## Output Formats

### Research Question
```json
{
    "pico_framework": {
        "population": "Adults with type 2 diabetes",
        "intervention": "Continuous glucose monitoring",
        "comparison": "Standard fingerstick monitoring",
        "outcome": "Glycemic control (HbA1c)",
        "timeframe": "6 months"
    },
    "research_question": "In adults with type 2 diabetes, does continuous glucose monitoring compared to standard monitoring improve glycemic control over 6 months?",
    "hypothesis": "CGM will reduce HbA1c by ≥0.5% compared to control",
    "feasibility": {
        "score": 8.5,
        "strengths": ["Clear outcome", "Adequate population"],
        "challenges": ["Cost of devices", "Training needs"]
    }
}
```

### Sample Size Result
```json
{
    "calculation": {
        "test": "two_sample_t_test",
        "effect_size": 0.5,
        "alpha": 0.05,
        "power": 0.9,
        "allocation": "1:1"
    },
    "results": {
        "n_per_group": 86,
        "total_n": 172,
        "with_attrition": 203,
        "attrition_rate": 0.15
    },
    "sensitivity": {
        "power_80": 148,
        "effect_0.3": 295,
        "effect_0.7": 108
    }
}
```

### Study Protocol Outline
```json
{
    "protocol": {
        "title": "A Randomized Controlled Trial of...",
        "sections": {
            "background": {
                "rationale": "...",
                "objectives": "...",
                "hypotheses": "..."
            },
            "methods": {
                "design": "Parallel-group RCT",
                "participants": "...",
                "interventions": "...",
                "outcomes": "...",
                "sample_size": "...",
                "randomization": "...",
                "blinding": "...",
                "statistics": "..."
            },
            "ethics": {
                "approval": "...",
                "consent": "...",
                "data_management": "..."
            }
        },
        "registration": {
            "registry": "ClinicalTrials.gov",
            "fields_completed": 45,
            "ready_for_submission": true
        }
    }
}
```

## Integration with Other Agents

### Literature Agent Integration
- Find similar studies
- Identify research gaps
- Review existing protocols
- Gather effect size data

### Data Analysis Agent Integration
- Power calculations
- Statistical plan development
- Pilot data analysis
- Simulation studies

### Writing Agent Integration
- Protocol writing
- Grant proposal sections
- Ethics applications
- Registration documents

## Common Issues and Solutions

### Unclear Objectives
- **Issue**: Vague research goals
- **Solution**: Use structured frameworks

### Inadequate Power
- **Issue**: Sample size too small
- **Solution**: Adjust design or outcomes

### Complex Interventions
- **Issue**: Multiple components
- **Solution**: Factorial or adaptive designs

### Limited Resources
- **Issue**: Budget/time constraints
- **Solution**: Pragmatic design options

## Advanced Features

### Adaptive Designs
Plan for mid-study modifications.

### Bayesian Methods
Incorporate prior information.

### Simulation Studies
Test design performance.

### Multi-site Coordination
Plan for collaborative studies.

### Registry Integration
Direct submission to trial registries.

### Grant Alignment
Match design to funding requirements.

### Regulatory Compliance
Ensure design meets regulations.
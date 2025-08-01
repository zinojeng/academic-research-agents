# Critical Appraisal Agent

## Overview

The Critical Appraisal Agent is designed to evaluate the quality, validity, and reliability of research studies. It helps researchers systematically assess methodology, identify biases, and grade the strength of evidence using established frameworks and guidelines.

## Core Capabilities

### 1. Bias Assessment
- Selection bias evaluation
- Performance bias detection
- Detection bias analysis
- Attrition bias assessment
- Reporting bias identification
- Other sources of bias

### 2. Quality Evaluation Frameworks
- **Cochrane Risk of Bias (RoB 2)**: For randomized trials
- **ROBINS-I**: For non-randomized studies
- **GRADE**: Grading quality of evidence
- **CASP Checklists**: Various study designs
- **STROBE**: Observational studies
- **CONSORT**: Randomized controlled trials
- **PRISMA**: Systematic reviews

### 3. Methodology Review
- Study design appropriateness
- Sample size adequacy
- Statistical methods evaluation
- Control group suitability
- Randomization procedures
- Blinding assessment

### 4. Evidence Synthesis
- Strength of evidence grading
- Consistency across studies
- Directness of evidence
- Precision of results
- Publication bias detection

## Functions

### `appraise`
Perform critical appraisal of research papers.

**Parameters:**
- `papers` (array, required): List of papers to appraise
- `appraisal_type` (string): Type of appraisal ["bias", "quality", "methodology", "comprehensive"]
- `framework` (string): Appraisal framework to use ["cochrane_rob", "robins-i", "grade", "casp"]

**Example:**
```python
{
    "type": "appraise",
    "papers": [
        {
            "title": "RCT of Drug X for Condition Y",
            "full_text": "...",
            "study_type": "rct"
        }
    ],
    "appraisal_type": "comprehensive",
    "framework": "cochrane_rob"
}
```

### `assess_bias`
Detailed bias assessment across multiple domains.

**Parameters:**
- `study` (object, required): Study details including methodology
- `bias_tool` (string): Specific bias assessment tool
- `include_rationale` (boolean): Include detailed explanations

**Example:**
```python
{
    "type": "assess_bias",
    "study": study_object,
    "bias_tool": "rob2",
    "include_rationale": true
}
```

### `grade_evidence`
Grade quality of evidence using GRADE framework.

**Parameters:**
- `outcomes` (array, required): Outcomes to grade
- `studies` (array, required): Supporting studies
- `include_summary` (boolean): Generate summary of findings table

**Example:**
```python
{
    "type": "grade_evidence",
    "outcomes": ["mortality", "quality of life"],
    "studies": [study1, study2, study3],
    "include_summary": true
}
```

### `evaluate_methodology`
Assess study methodology and design quality.

**Parameters:**
- `paper` (object, required): Paper with methods section
- `study_type` (string): Type of study design
- `checklist` (string): Specific methodology checklist

**Example:**
```python
{
    "type": "evaluate_methodology",
    "paper": paper_object,
    "study_type": "cohort",
    "checklist": "strobe"
}
```

### `compare_quality`
Compare quality across multiple studies.

**Parameters:**
- `studies` (array, required): Studies to compare
- `criteria` (array): Specific quality criteria to assess
- `generate_matrix` (boolean): Create comparison matrix

**Example:**
```python
{
    "type": "compare_quality",
    "studies": [study1, study2, study3],
    "criteria": ["randomization", "blinding", "follow-up"],
    "generate_matrix": true
}
```

## Usage Examples

### RCT Critical Appraisal
```
User: "Critically appraise this randomized controlled trial"

Agent Action:
1. Identifies study as RCT
2. Applies Cochrane RoB 2 tool
3. Assesses randomization process
4. Evaluates deviations from protocol
5. Checks missing outcome data
6. Measures outcome assessment
7. Reviews selective reporting
8. Provides overall bias judgment
```

### Systematic Review Quality Check
```
User: "Evaluate the quality of this systematic review"

Agent Action:
1. Checks PRISMA compliance
2. Assesses search strategy completeness
3. Evaluates inclusion/exclusion criteria
4. Reviews data extraction methods
5. Examines bias assessment approach
6. Checks synthesis methods
7. Grades overall quality
```

### Evidence Grading for Guidelines
```
User: "Grade the evidence for this treatment recommendation"

Agent Action:
1. Collects all relevant studies
2. Applies GRADE framework
3. Starts with study design (high/low)
4. Evaluates risk of bias (-1 or -2)
5. Checks inconsistency
6. Assesses indirectness
7. Reviews imprecision
8. Looks for publication bias
9. Provides final grade (High/Moderate/Low/Very Low)
```

## Best Practices

### For Bias Assessment
1. **Use appropriate tools**: Match tool to study design
2. **Document judgments**: Provide clear rationale
3. **Consider all domains**: Don't focus on single bias type
4. **Be systematic**: Use same approach across studies
5. **Involve multiple reviewers**: When possible, compare assessments

### For Quality Evaluation
1. **Define criteria upfront**: Clear quality standards
2. **Use validated tools**: Established frameworks
3. **Consider context**: Field-specific standards
4. **Be transparent**: Report all assessments
5. **Update regularly**: New tools and standards emerge

### For Evidence Grading
1. **Start with outcomes**: Patient-important outcomes
2. **Group similar studies**: By design and intervention
3. **Apply consistently**: Same standards across outcomes
4. **Consider all factors**: Don't ignore any domain
5. **Provide summaries**: Clear, actionable grades

## Assessment Frameworks

### Cochrane Risk of Bias 2 (RoB 2)
For randomized trials:
- Domain 1: Randomization process
- Domain 2: Deviations from interventions
- Domain 3: Missing outcome data
- Domain 4: Measurement of outcome
- Domain 5: Selection of reported result

### ROBINS-I
For non-randomized studies:
- Confounding
- Selection of participants
- Classification of interventions
- Deviations from interventions
- Missing data
- Measurement of outcomes
- Selection of reported results

### GRADE Domains
- Risk of bias
- Inconsistency
- Indirectness
- Imprecision
- Publication bias
- Large effect (upgrade)
- Dose-response (upgrade)
- Confounding (upgrade)

## Output Formats

### Bias Assessment Result
```json
{
    "study_id": "Smith2024",
    "overall_bias": "high",
    "domains": {
        "randomization": {
            "judgment": "low",
            "rationale": "Computer-generated sequence, allocation concealed"
        },
        "deviations": {
            "judgment": "some_concerns",
            "rationale": "Participants aware of intervention"
        },
        "missing_data": {
            "judgment": "low",
            "rationale": "Less than 5% loss to follow-up"
        },
        "measurement": {
            "judgment": "low",
            "rationale": "Objective outcome, assessors blinded"
        },
        "reporting": {
            "judgment": "high",
            "rationale": "Protocol unavailable, outcomes changed"
        }
    }
}
```

### Quality Evaluation
```json
{
    "paper_id": "Jones2023",
    "quality_score": 7.5,
    "framework": "CASP",
    "strengths": [
        "Clear research question",
        "Appropriate methodology",
        "Rigorous analysis"
    ],
    "weaknesses": [
        "Small sample size",
        "Limited generalizability",
        "Potential selection bias"
    ],
    "recommendations": [
        "Increase sample size in future studies",
        "Use random sampling"
    ]
}
```

### GRADE Evidence Profile
```json
{
    "outcome": "30-day mortality",
    "studies": 5,
    "participants": 2340,
    "quality": "moderate",
    "factors": {
        "initial_quality": "high",
        "risk_of_bias": -1,
        "inconsistency": 0,
        "indirectness": 0,
        "imprecision": 0,
        "publication_bias": 0
    },
    "effect_estimate": {
        "relative_risk": 0.75,
        "confidence_interval": [0.60, 0.93]
    }
}
```

## Integration with Other Agents

### Literature Agent Integration
- Receive papers for appraisal
- Request additional studies for comparison
- Get full text for detailed assessment

### Data Analysis Agent Integration
- Provide quality weights for meta-analysis
- Share bias assessments for sensitivity analysis
- Send quality scores for subgroup analysis

### Writing Agent Integration
- Generate quality assessment tables
- Write methods sections for reviews
- Create evidence summaries

## Common Issues and Solutions

### Incomplete Information
- **Issue**: Missing methodology details
- **Solution**: Flag specific missing information, use "unclear risk"

### Subjective Judgments
- **Issue**: Different reviewers disagree
- **Solution**: Provide detailed rationale, seek consensus

### Multiple Frameworks
- **Issue**: Which framework to use?
- **Solution**: Match to study design and review purpose

### Time Constraints
- **Issue**: Detailed appraisal takes time
- **Solution**: Use rapid appraisal tools for screening

## Advanced Features

### Automated Screening
Quick quality screening for large numbers of papers.

### Machine Learning Enhancement
Pattern recognition for common quality issues.

### Comparative Analysis
Side-by-side quality comparison across studies.

### Temporal Trends
Track quality improvements in research over time.

### Custom Checklists
Create domain-specific appraisal tools.
# Academic Writing Agent

## Overview

The Academic Writing Agent specializes in generating high-quality academic text that follows scholarly conventions and journal-specific guidelines. It helps researchers draft papers, grants, and other academic documents with appropriate structure, style, and clarity.

## Core Capabilities

### 1. Document Types
- Research articles (original research)
- Review articles (narrative, systematic)
- Case reports and case series
- Letters to the editor
- Perspectives and commentaries
- Grant proposals
- Conference abstracts
- Thesis chapters

### 2. Paper Sections
- **Abstract**: Structured and unstructured
- **Introduction**: Background, rationale, objectives
- **Methods**: Study design, procedures, analysis
- **Results**: Findings, statistics, figures/tables
- **Discussion**: Interpretation, implications, limitations
- **Conclusion**: Summary and future directions

### 3. Writing Styles
- IMRaD (Introduction, Methods, Results, Discussion)
- STROBE (observational studies)
- CONSORT (randomized trials)
- PRISMA (systematic reviews)
- CARE (case reports)
- Journal-specific formats

### 4. Academic Features
- Technical terminology usage
- Citation integration
- Figure and table descriptions
- Statistical reporting
- Limitation acknowledgment
- Future research suggestions

## Functions

### `write`
Generate academic text for specific sections or complete papers.

**Parameters:**
- `content` (object, required): Information to write about
- `section` (string): Paper section ["abstract", "introduction", "methods", "results", "discussion", "full"]
- `style` (string): Writing style/format ["imrad", "nature", "nejm", "ieee"]
- `word_limit` (integer): Maximum word count
- `keywords` (array): Keywords to emphasize

**Example:**
```python
{
    "type": "write",
    "content": {
        "research_question": "Effect of Drug X on Disease Y",
        "methodology": "Double-blind RCT",
        "results": statistical_results,
        "significance": "First study to show..."
    },
    "section": "abstract",
    "style": "structured",
    "word_limit": 250
}
```

### `draft_paper`
Create a complete paper draft from outline and data.

**Parameters:**
- `outline` (object, required): Paper structure and content
- `data` (object): Research data and results
- `target_journal` (string): Target journal name
- `author_guidelines` (object): Specific requirements

**Example:**
```python
{
    "type": "draft_paper",
    "outline": {
        "title": "Novel Treatment Approach...",
        "sections": {
            "introduction": ["background", "gaps", "objectives"],
            "methods": ["design", "participants", "analysis"],
            "results": ["primary", "secondary", "safety"],
            "discussion": ["interpretation", "comparison", "implications"]
        }
    },
    "data": research_data,
    "target_journal": "Nature Medicine"
}
```

### `create_abstract`
Generate optimized abstract with keywords.

**Parameters:**
- `paper_content` (object, required): Full paper or key points
- `abstract_type` (string): Type ["structured", "unstructured"]
- `components` (array): Required components
- `emphasis` (array): Key findings to highlight

**Example:**
```python
{
    "type": "create_abstract",
    "paper_content": full_paper,
    "abstract_type": "structured",
    "components": ["background", "methods", "results", "conclusions"],
    "emphasis": ["novel finding", "clinical significance"]
}
```

### `write_grant`
Draft grant proposal sections.

**Parameters:**
- `proposal_type` (string): Grant type ["research", "training", "equipment"]
- `funder` (string): Funding agency
- `sections` (array): Sections to write
- `budget` (object): Budget information

**Example:**
```python
{
    "type": "write_grant",
    "proposal_type": "research",
    "funder": "NIH",
    "sections": ["specific_aims", "significance", "innovation"],
    "budget": budget_details
}
```

### `generate_response`
Create response to reviewers or letters.

**Parameters:**
- `response_type` (string): Type ["reviewer_response", "letter_editor"]
- `original_comments` (array): Comments to address
- `changes_made` (object): Revisions implemented
- `tone` (string): Response tone ["grateful", "professional", "assertive"]

**Example:**
```python
{
    "type": "generate_response",
    "response_type": "reviewer_response",
    "original_comments": reviewer_comments,
    "changes_made": revision_summary,
    "tone": "grateful"
}
```

## Usage Examples

### Writing a Research Paper Abstract
```
User: "Write an abstract for my RCT on diabetes medication"

Agent Action:
1. Analyzes provided data
2. Identifies key findings
3. Structures abstract (Background, Methods, Results, Conclusions)
4. Ensures word limit compliance
5. Integrates statistics appropriately
6. Adds clinical trial registration
7. Suggests keywords
```

### Drafting Introduction Section
```
User: "Help me write the introduction for my systematic review"

Agent Action:
1. Establishes background context
2. Reviews current knowledge
3. Identifies knowledge gaps
4. States review rationale
5. Defines research question
6. Outlines review objectives
7. Provides smooth transitions
```

### Creating Grant Proposal
```
User: "Draft specific aims for my NIH grant on Alzheimer's"

Agent Action:
1. Crafts compelling opening
2. States central hypothesis
3. Defines specific aims (usually 2-3)
4. Details expected outcomes
5. Emphasizes innovation
6. Addresses significance
7. Stays within page limits
```

## Best Practices

### For Abstract Writing
1. **Lead with importance**: Why this matters
2. **Be specific**: Avoid vague statements
3. **Include numbers**: Key statistics and effect sizes
4. **State conclusions**: Clear take-home message
5. **Check requirements**: Journal-specific rules

### For Introduction Writing
1. **Funnel approach**: Broad to specific
2. **Cite recent work**: Last 5 years preferred
3. **Define the gap**: What's unknown
4. **State objectives**: Clear research questions
5. **Keep it focused**: 3-4 paragraphs typical

### For Methods Writing
1. **Enable replication**: Sufficient detail
2. **Follow guidelines**: CONSORT, STROBE, etc.
3. **Justify choices**: Why this approach
4. **Address ethics**: IRB approval, consent
5. **Describe analysis**: Statistical plan

### For Results Writing
1. **Order logically**: Primary then secondary
2. **Reference all figures**: In sequence
3. **Report objectively**: No interpretation
4. **Include all outcomes**: Even negative
5. **Use past tense**: Study is complete

### For Discussion Writing
1. **Start with summary**: Main findings first
2. **Compare literature**: How this fits
3. **Explain mechanisms**: Why these results
4. **Acknowledge limits**: Be honest
5. **Suggest future**: Next steps

## Writing Styles and Formats

### Journal Styles
- **Nature/Science**: Brief, high-impact, general audience
- **NEJM/Lancet**: Clinical focus, structured
- **PLOS/BMC**: Open access, detailed methods
- **IEEE/ACM**: Technical, equation-heavy
- **APA/Chicago**: Social sciences format

### Section Templates

#### Structured Abstract Template
```
Background: [Context and problem]
Objective: [What this study aimed to do]
Methods: [Study design, participants, interventions]
Results: [Primary findings with statistics]
Conclusions: [Interpretation and implications]
Trial Registration: [If applicable]
```

#### IMRaD Introduction Template
```
Paragraph 1: General background
Paragraph 2: Specific background
Paragraph 3: Knowledge gap
Paragraph 4: Study objectives/hypothesis
```

## Output Formats

### Abstract Output
```json
{
    "abstract": {
        "background": "Diabetes affects millions worldwide...",
        "methods": "We conducted a double-blind RCT...",
        "results": "Among 500 participants, treatment reduced HbA1c by 1.2%...",
        "conclusions": "This novel treatment shows promise...",
        "word_count": 248,
        "keywords": ["diabetes", "randomized trial", "glycemic control"]
    }
}
```

### Section Output
```json
{
    "section": "introduction",
    "paragraphs": [
        {
            "topic": "background",
            "text": "Cardiovascular disease remains the leading...",
            "citations_needed": 3
        },
        {
            "topic": "current_knowledge",
            "text": "Recent studies have shown...",
            "citations_needed": 5
        }
    ],
    "word_count": 650,
    "reading_level": "graduate"
}
```

### Grant Aims Output
```json
{
    "specific_aims": {
        "narrative": "The long-term goal is to...",
        "central_hypothesis": "We hypothesize that...",
        "aims": [
            {
                "number": 1,
                "title": "Determine the mechanism...",
                "hypothesis": "We hypothesize...",
                "approach": "We will use..."
            }
        ],
        "expected_outcomes": "These studies will...",
        "impact": "This research will advance..."
    }
}
```

## Integration with Other Agents

### Literature Agent Integration
- Get background information
- Find supporting citations
- Identify knowledge gaps
- Update with recent findings

### Data Analysis Agent Integration
- Receive results to report
- Get statistical descriptions
- Obtain figures and tables
- Format statistical output

### Citation Agent Integration
- Insert formatted citations
- Manage reference list
- Ensure citation accuracy
- Match journal style

### Editing Agent Integration
- Polish drafted text
- Check consistency
- Improve clarity
- Verify formatting

## Common Issues and Solutions

### Writer's Block
- **Issue**: Unsure how to start
- **Solution**: Use templates and examples

### Word Limits
- **Issue**: Text too long
- **Solution**: Automatic summarization and trimming

### Technical Accuracy
- **Issue**: Complex concepts
- **Solution**: Verify with source data

### Style Compliance
- **Issue**: Journal requirements
- **Solution**: Built-in style templates

## Advanced Features

### Multi-Author Simulation
Maintain consistent voice across sections.

### Version Control
Track changes through drafts.

### Plagiarism Prevention
Ensure original phrasing.

### Readability Optimization
Adjust complexity for audience.

### SEO Optimization
Enhance article discoverability.

### Multilingual Support
Translate to other languages.

### LaTeX Generation
Create publication-ready formats.
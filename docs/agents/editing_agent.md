# Review & Editing Agent

## Overview

The Review & Editing Agent enhances academic writing by improving clarity, consistency, and correctness. It provides comprehensive editing services from basic grammar checking to sophisticated style improvements, ensuring manuscripts meet publication standards.

## Core Capabilities

### 1. Grammar & Mechanics
- Spelling correction
- Grammar checking
- Punctuation fixes
- Sentence structure
- Subject-verb agreement
- Tense consistency
- Word choice optimization

### 2. Style & Clarity
- Academic tone maintenance
- Jargon simplification
- Readability improvement
- Paragraph flow
- Transition enhancement
- Redundancy elimination
- Active/passive voice balance

### 3. Consistency Checking
- Terminology standardization
- Abbreviation management
- Number formatting
- Citation style uniformity
- Figure/table references
- Heading hierarchy
- Formatting consistency

### 4. Structural Editing
- Logical flow assessment
- Section organization
- Argument coherence
- Evidence support
- Conclusion alignment
- Abstract-body matching

## Functions

### `edit`
Perform comprehensive editing of academic text.

**Parameters:**
- `manuscript` (string, required): Text to edit
- `edit_type` (string): Type of editing ["grammar", "style", "consistency", "comprehensive"]
- `target_journal` (string): Target publication
- `preserve_voice` (boolean): Maintain author's voice
- `track_changes` (boolean): Show all edits

**Example:**
```python
{
    "type": "edit",
    "manuscript": manuscript_text,
    "edit_type": "comprehensive",
    "target_journal": "Nature",
    "preserve_voice": true,
    "track_changes": true
}
```

### `check_consistency`
Verify consistency throughout document.

**Parameters:**
- `document` (string, required): Full document text
- `check_types` (array): What to check ["terms", "abbreviations", "formatting", "references"]
- `custom_rules` (object): Specific consistency rules
- `generate_style_guide` (boolean): Create document-specific guide

**Example:**
```python
{
    "type": "check_consistency",
    "document": full_text,
    "check_types": ["terms", "abbreviations", "references"],
    "custom_rules": {
        "preferred_terms": {
            "utilize": "use",
            "novel": "new"
        }
    },
    "generate_style_guide": true
}
```

### `improve_clarity`
Enhance readability and comprehension.

**Parameters:**
- `text` (string, required): Text to improve
- `target_audience` (string): Reader level ["expert", "general", "student"]
- `simplify_jargon` (boolean): Replace technical terms
- `shorten_sentences` (boolean): Break long sentences

**Example:**
```python
{
    "type": "improve_clarity",
    "text": complex_paragraph,
    "target_audience": "general",
    "simplify_jargon": true,
    "shorten_sentences": true
}
```

### `check_references`
Verify all citations and references are properly connected.

**Parameters:**
- `manuscript` (string, required): Main text
- `reference_list` (array): Bibliography
- `citation_style` (string): Expected style
- `check_order` (boolean): Verify citation order

**Example:**
```python
{
    "type": "check_references",
    "manuscript": paper_text,
    "reference_list": references,
    "citation_style": "vancouver",
    "check_order": true
}
```

### `polish_abstract`
Optimize abstract for impact and clarity.

**Parameters:**
- `abstract` (string, required): Abstract text
- `word_limit` (integer): Maximum words
- `required_sections` (array): Required components
- `keywords` (array): Keywords to include

**Example:**
```python
{
    "type": "polish_abstract",
    "abstract": draft_abstract,
    "word_limit": 250,
    "required_sections": ["background", "methods", "results", "conclusions"],
    "keywords": ["machine learning", "diagnosis"]
}
```

### `language_edit`
Edit for non-native English speakers.

**Parameters:**
- `text` (string, required): Text to edit
- `preserve_meaning` (boolean): Maintain exact meaning
- `idiom_replacement` (boolean): Replace non-standard phrases
- `article_correction` (boolean): Fix a/an/the usage

**Example:**
```python
{
    "type": "language_edit",
    "text": manuscript_text,
    "preserve_meaning": true,
    "idiom_replacement": true,
    "article_correction": true
}
```

## Usage Examples

### Comprehensive Manuscript Edit
```
User: "Edit my research paper for journal submission"

Agent Action:
1. Checks grammar and spelling
2. Improves sentence structure
3. Ensures consistent terminology
4. Verifies all abbreviations defined
5. Checks figure/table references
6. Improves paragraph transitions
7. Ensures proper academic tone
8. Validates citation formatting
9. Generates tracked changes document
```

### Abstract Optimization
```
User: "Polish my abstract to exactly 250 words"

Agent Action:
1. Analyzes current word count
2. Identifies key messages
3. Removes redundancies
4. Ensures all sections present
5. Improves impact statements
6. Clarifies methodology
7. Highlights key findings
8. Adjusts to exact word count
```

### Consistency Check
```
User: "Check my thesis for consistency"

Agent Action:
1. Identifies all technical terms
2. Checks term usage throughout
3. Verifies abbreviation consistency
4. Ensures number formatting uniform
5. Checks citation style consistency
6. Verifies heading hierarchy
7. Creates consistency report
8. Suggests standardizations
```

## Best Practices

### For Grammar Editing
1. **Preserve meaning**: Don't change intended message
2. **Maintain voice**: Keep author's style
3. **Fix obvious errors**: Spelling, grammar
4. **Suggest improvements**: For unclear passages
5. **Document changes**: Use track changes

### For Style Enhancement
1. **Know the audience**: Adjust complexity
2. **Balance voice**: Active vs passive appropriately
3. **Vary sentences**: Mix lengths and structures
4. **Strengthen verbs**: Replace weak constructions
5. **Cut redundancy**: Remove unnecessary words

### For Consistency
1. **Create style sheet**: Document decisions
2. **Use find/replace**: For systematic changes
3. **Check thoroughly**: Every occurrence
4. **Maintain lists**: Terms, abbreviations
5. **Be systematic**: Same approach throughout

### For Clarity
1. **Simplify complex**: Break down difficult concepts
2. **Define terms**: First use explanation
3. **Use examples**: Clarify abstract ideas
4. **Check flow**: Logical progression
5. **Test readability**: Use metrics

## Editing Levels

### Light Edit
- Spelling and typos
- Basic grammar
- Obvious errors
- Formatting issues

### Medium Edit
- All light edit items
- Sentence structure
- Word choice
- Basic consistency
- Clarity improvements

### Heavy Edit
- All medium edit items
- Substantial rewriting
- Structural changes
- Style overhaul
- Fact checking

### Developmental Edit
- Conceptual issues
- Argument structure
- Evidence sufficiency
- Overall organization

## Output Formats

### Edit Report
```json
{
    "summary": {
        "total_changes": 145,
        "grammar_fixes": 23,
        "style_improvements": 45,
        "consistency_issues": 12,
        "clarity_enhancements": 35,
        "structural_suggestions": 30
    },
    "changes": [
        {
            "type": "grammar",
            "original": "The data shows",
            "edited": "The data show",
            "reason": "Data is plural"
        }
    ],
    "readability_scores": {
        "before": {
            "flesch_reading_ease": 28.5,
            "grade_level": 16.2
        },
        "after": {
            "flesch_reading_ease": 45.3,
            "grade_level": 12.8
        }
    }
}
```

### Consistency Report
```json
{
    "terminology": {
        "inconsistent_terms": [
            {
                "variations": ["tumor", "tumour", "neoplasm"],
                "occurrences": [12, 3, 5],
                "recommendation": "tumor"
            }
        ]
    },
    "abbreviations": {
        "undefined": ["EHR", "ML"],
        "inconsistent": [
            {
                "abbreviation": "AI",
                "definitions": ["artificial intelligence", "Artificial Intelligence"]
            }
        ]
    },
    "formatting": {
        "numbers": {
            "style_variations": ["5", "five", "V"],
            "recommendation": "Use numerals for >10"
        }
    }
}
```

### Tracked Changes
```json
{
    "document_with_changes": "edited_text_with_markup",
    "change_log": [
        {
            "position": 125,
            "type": "replacement",
            "original": "utilize",
            "new": "use",
            "comment": "Simpler word choice"
        }
    ],
    "statistics": {
        "original_word_count": 5420,
        "edited_word_count": 5180,
        "reduction_percentage": 4.4
    }
}
```

## Integration with Other Agents

### Writing Agent Integration
- Polish generated text
- Ensure style consistency
- Improve flow between sections

### Citation Agent Integration
- Verify citation formatting
- Check reference accuracy
- Ensure style compliance

### Coordinator Agent Integration
- Final quality check
- Multi-agent review process
- Consistency across sections

## Common Issues and Solutions

### Over-editing
- **Issue**: Losing author's voice
- **Solution**: Preserve voice option, minimal changes

### Technical Accuracy
- **Issue**: Changing meaning of technical terms
- **Solution**: Flag for expert review, preserve technical language

### Regional Variations
- **Issue**: US vs UK English
- **Solution**: Specify variant, apply consistently

### Journal Requirements
- **Issue**: Specific style needs
- **Solution**: Custom rule sets per journal

## Advanced Features

### AI-Enhanced Editing
Machine learning for context-aware suggestions.

### Collaborative Editing
Multiple reviewer integration.

### Version Comparison
Track changes across versions.

### Style Learning
Adapt to author's preferred style.

### Automated Fact-Checking
Verify claims against literature.

### Multilingual Support
Edit in multiple languages.

### Discipline-Specific Rules
Customized for different fields.

### Real-Time Editing
Live suggestions while writing.
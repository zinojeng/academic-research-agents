# Citation & Reference Agent

## Overview

The Citation Agent manages all aspects of academic references, from formatting citations in various styles to maintaining bibliographies and ensuring citation accuracy. It helps researchers handle references efficiently while maintaining compliance with journal requirements.

## Core Capabilities

### 1. Citation Styles
- **APA** (American Psychological Association) - 7th edition
- **MLA** (Modern Language Association) - 9th edition
- **Chicago** (Chicago Manual of Style) - 17th edition
- **Vancouver** (ICMJE)
- **Harvard** (author-date system)
- **IEEE** (Institute of Electrical and Electronics Engineers)
- **AMA** (American Medical Association)
- **Custom journal styles**

### 2. Reference Types
- Journal articles
- Books and book chapters
- Conference proceedings
- Dissertations and theses
- Websites and online resources
- Patents
- Technical reports
- Preprints
- Software and datasets

### 3. Reference Management
- Import from multiple formats (BibTeX, RIS, EndNote)
- Export to reference managers
- Deduplication
- Metadata enrichment
- DOI and PMID lookup
- CrossRef integration

### 4. Quality Control
- Citation accuracy checking
- Reference completeness verification
- In-text and bibliography matching
- Plagiarism detection
- Self-citation analysis

## Functions

### `format`
Format citations and references in specified styles.

**Parameters:**
- `references` (array, required): References to format
- `style` (string, required): Citation style ["apa", "mla", "chicago", "vancouver"]
- `format` (string): Output format ["text", "bibtex", "ris"]
- `include_doi` (boolean): Include DOIs (default: true)

**Example:**
```python
{
    "type": "format",
    "references": [
        {
            "authors": ["Smith, J.", "Jones, M."],
            "title": "Machine Learning in Medicine",
            "journal": "Nature Medicine",
            "year": 2024,
            "volume": 30,
            "pages": "123-135",
            "doi": "10.1038/nm.2024.1234"
        }
    ],
    "style": "apa",
    "format": "text"
}
```

### `check_accuracy`
Verify citation accuracy and completeness.

**Parameters:**
- `manuscript` (string, required): Full text with citations
- `references` (array, required): Reference list
- `style` (string): Expected citation style
- `check_types` (array): Types of checks ["matching", "formatting", "completeness"]

**Example:**
```python
{
    "type": "check_accuracy",
    "manuscript": manuscript_text,
    "references": reference_list,
    "style": "vancouver",
    "check_types": ["matching", "formatting", "completeness"]
}
```

### `convert_style`
Convert citations from one style to another.

**Parameters:**
- `references` (array, required): References to convert
- `from_style` (string, required): Source style
- `to_style` (string, required): Target style
- `preserve_formatting` (boolean): Keep special formatting

**Example:**
```python
{
    "type": "convert_style",
    "references": apa_references,
    "from_style": "apa",
    "to_style": "vancouver",
    "preserve_formatting": true
}
```

### `enrich_metadata`
Enhance references with missing information.

**Parameters:**
- `references` (array, required): References to enrich
- `lookup_doi` (boolean): Search for DOIs
- `verify_authors` (boolean): Check author names
- `add_abstracts` (boolean): Include abstracts

**Example:**
```python
{
    "type": "enrich_metadata",
    "references": incomplete_refs,
    "lookup_doi": true,
    "verify_authors": true,
    "add_abstracts": false
}
```

### `detect_plagiarism`
Check for potential plagiarism issues.

**Parameters:**
- `text` (string, required): Text to check
- `references` (array): Cited references
- `sensitivity` (string): Detection level ["high", "medium", "low"]
- `exclude_quotes` (boolean): Ignore quoted text

**Example:**
```python
{
    "type": "detect_plagiarism",
    "text": manuscript_text,
    "references": citation_list,
    "sensitivity": "medium",
    "exclude_quotes": true
}
```

### `manage_bibliography`
Organize and maintain reference library.

**Parameters:**
- `action` (string): Action type ["add", "remove", "merge", "organize"]
- `references` (array): References to manage
- `criteria` (object): Organization criteria
- `remove_duplicates` (boolean): Auto-deduplicate

**Example:**
```python
{
    "type": "manage_bibliography",
    "action": "organize",
    "references": all_references,
    "criteria": {
        "group_by": "topic",
        "sort_by": "year"
    },
    "remove_duplicates": true
}
```

## Usage Examples

### Format Journal Article Citation
```
User: "Format this reference in APA style"

Agent Action:
1. Parses reference components
2. Applies APA formatting rules
3. Orders authors correctly
4. Formats title in sentence case
5. Italicizes journal name
6. Adds volume and issue
7. Includes DOI
Result: "Smith, J., & Jones, M. (2024). Machine learning in medicine. Nature Medicine, 30(1), 123-135. https://doi.org/10.1038/nm.2024.1234"
```

### Check Manuscript Citations
```
User: "Check if all my citations match the reference list"

Agent Action:
1. Extracts in-text citations
2. Parses reference list
3. Matches citations to references
4. Identifies missing references
5. Finds uncited references
6. Checks citation format
7. Reports discrepancies
```

### Convert Bibliography Style
```
User: "Convert my references from MLA to Vancouver style"

Agent Action:
1. Parses MLA-formatted references
2. Extracts all components
3. Applies Vancouver rules
4. Renumbers references
5. Adjusts author format
6. Updates journal abbreviations
7. Produces converted list
```

## Best Practices

### For Citation Formatting
1. **Verify author names**: Check spelling and order
2. **Include all authors**: Or use "et al." appropriately
3. **Maintain consistency**: Same style throughout
4. **Update editions**: Use latest style guides
5. **Check special cases**: Government docs, websites

### For Reference Management
1. **Collect complete data**: All required fields
2. **Use persistent identifiers**: DOI, PMID, ISBN
3. **Regular deduplication**: Remove redundancies
4. **Backup references**: Export regularly
5. **Organize by project**: Separate bibliographies

### For Quality Control
1. **Match every citation**: No orphans
2. **Verify URLs**: Check accessibility
3. **Update old references**: Find newer editions
4. **Check journal names**: Official vs abbreviated
5. **Validate dates**: Publication years

## Citation Style Examples

### APA Style
```
Journal: Author, A. A., & Author, B. B. (Year). Title of article. Journal Name, volume(issue), pages. https://doi.org/xxx

Book: Author, A. A. (Year). Title of book (2nd ed.). Publisher.

Website: Author, A. A. (Year, Month Day). Title of page. Website Name. URL
```

### Vancouver Style
```
Journal: 1. Author AA, Author BB. Title of article. J Abbrev. Year;volume(issue):pages.

Book: 2. Author AA. Title of book. 2nd ed. Place: Publisher; Year.

Website: 3. Title of page [Internet]. Place: Publisher; Year [cited Year Mon Day]. Available from: URL
```

### MLA Style
```
Journal: Author, First. "Title of Article." Journal Name, vol. #, no. #, Year, pp. pages.

Book: Author, First. Title of Book. Publisher, Year.

Website: Author, First. "Title of Page." Website Name, Date, URL.
```

## Output Formats

### Formatted References
```json
{
    "formatted_references": [
        {
            "id": "smith2024",
            "formatted_text": "Smith, J., & Jones, M. (2024). Machine learning in medicine. Nature Medicine, 30(1), 123-135.",
            "in_text_citation": "(Smith & Jones, 2024)",
            "style": "apa"
        }
    ],
    "total_references": 25,
    "style_applied": "apa"
}
```

### Accuracy Check Report
```json
{
    "citation_check": {
        "total_citations": 45,
        "matched_citations": 42,
        "unmatched_citations": [
            "Jones, 2023",
            "Smith et al., 2022"
        ],
        "uncited_references": [
            "Reference #15",
            "Reference #23"
        ],
        "format_errors": [
            {
                "citation": "(Smith 2024)",
                "error": "Missing comma after author",
                "correction": "(Smith, 2024)"
            }
        ]
    }
}
```

### Bibliography Export
```bibtex
@article{smith2024machine,
  title={Machine learning in medicine},
  author={Smith, Jane and Jones, Michael},
  journal={Nature Medicine},
  volume={30},
  number={1},
  pages={123--135},
  year={2024},
  publisher={Nature Publishing Group},
  doi={10.1038/nm.2024.1234}
}
```

## Integration with Other Agents

### Literature Agent Integration
- Import references from search results
- Extract citations from PDFs
- Build bibliography from papers

### Writing Agent Integration
- Insert formatted citations
- Generate reference lists
- Ensure style consistency

### Editing Agent Integration
- Fix citation errors
- Update reference formatting
- Check citation placement

## Common Issues and Solutions

### Incomplete References
- **Issue**: Missing publication details
- **Solution**: Auto-lookup via DOI/title search

### Style Confusion
- **Issue**: Mixed citation styles
- **Solution**: Detect and standardize automatically

### Duplicate References
- **Issue**: Same work cited differently
- **Solution**: Intelligent deduplication

### Format Errors
- **Issue**: Incorrect punctuation/order
- **Solution**: Apply style rules strictly

### Broken Links
- **Issue**: URLs no longer work
- **Solution**: Find archived versions or DOIs

## Advanced Features

### Custom Style Creation
Define institution-specific citation formats.

### Collaborative Bibliography
Share and merge reference libraries.

### Citation Analytics
Track citation patterns and impact.

### Auto-Citation
Generate citations from minimal information.

### Reference Mining
Extract references from full text.

### Multi-language Support
Handle references in various languages.

### Legal Citation
Support for legal citation formats (Bluebook).

### Patent Citation
Specialized formatting for patent references.
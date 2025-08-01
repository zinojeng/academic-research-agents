# Literature Discovery & Review Agent

## Overview

The Literature Agent is a specialized AI assistant designed to help researchers discover, retrieve, analyze, and synthesize academic literature. It provides comprehensive support for literature reviews, systematic reviews, and staying current with research in any field.

## Core Capabilities

### 1. Multi-Database Search
- **PubMed**: Biomedical and life science literature
- **arXiv**: Preprints in physics, mathematics, computer science
- **Semantic Scholar**: AI-powered academic search engine
- **Google Scholar**: Broad academic search (when available)

### 2. Advanced Search Features
- Boolean operators (AND, OR, NOT)
- Field-specific searches (title, author, abstract)
- Date range filtering
- Study type filtering (RCT, meta-analysis, review)
- Language restrictions
- Citation count thresholds

### 3. PDF Processing
- Automatic PDF download from open access sources
- Text extraction with layout preservation
- Table and figure extraction
- Metadata extraction (title, authors, DOI)
- Reference list parsing

### 4. Paper Summarization
- Abstract-style summaries
- Detailed section-by-section analysis
- Key findings extraction
- Methodology summaries
- Limitation identification

### 5. Citation Analysis
- Citation network visualization
- Influential paper identification
- Citation trend analysis
- Co-citation analysis
- Research lineage tracking

## Functions

### `search`
Search for academic papers across multiple databases.

**Parameters:**
- `query` (string, required): Search query with optional boolean operators
- `databases` (array): List of databases to search ["pubmed", "arxiv", "semantic_scholar"]
- `max_results` (integer): Maximum number of results (default: 50, max: 1000)
- `filters` (object): Additional search filters
  - `year_from`: Start year for publication date
  - `year_to`: End year for publication date
  - `study_type`: Type of study (e.g., "RCT", "meta-analysis")
  - `language`: Language filter (default: "en")

**Example:**
```python
{
    "type": "search",
    "query": "machine learning AND cancer diagnosis",
    "databases": ["pubmed", "arxiv"],
    "max_results": 100,
    "filters": {
        "year_from": 2020,
        "year_to": 2024,
        "study_type": "clinical trial"
    }
}
```

### `parse_pdf`
Extract structured information from PDF papers.

**Parameters:**
- `pdf_path` (string): Local path to PDF file
- `pdf_url` (string): URL to PDF file
- `extract_figures` (boolean): Extract figures (default: false)
- `extract_tables` (boolean): Extract tables (default: true)

**Example:**
```python
{
    "type": "parse_pdf",
    "pdf_url": "https://arxiv.org/pdf/2301.12345.pdf",
    "extract_tables": true,
    "extract_figures": true
}
```

### `summarize`
Generate summaries of one or more papers.

**Parameters:**
- `papers` (array, required): List of papers to summarize
- `summary_type` (string): Type of summary ["abstract", "detailed", "comparative"]
- `max_length` (integer): Maximum summary length in words

**Example:**
```python
{
    "type": "summarize",
    "papers": [paper1, paper2, paper3],
    "summary_type": "comparative",
    "max_length": 500
}
```

### `analyze_citations`
Analyze citation patterns and relationships.

**Parameters:**
- `papers` (array, required): Papers to analyze
- `analysis_type` (string): Type of analysis ["network", "influence", "gaps"]
- `depth` (integer): How many citation levels to explore (default: 1)

**Example:**
```python
{
    "type": "analyze_citations",
    "papers": [paper_list],
    "analysis_type": "influence",
    "depth": 2
}
```

### `systematic_search`
Conduct systematic literature search with PRISMA compliance.

**Parameters:**
- `protocol` (object, required): Search protocol
  - `search_strings`: Array of search queries
  - `databases`: Databases to search
  - `inclusion_criteria`: Inclusion criteria list
  - `exclusion_criteria`: Exclusion criteria list

**Example:**
```python
{
    "type": "systematic_search",
    "protocol": {
        "search_strings": [
            "(COVID-19 OR SARS-CoV-2) AND vaccine",
            "coronavirus AND immunization"
        ],
        "databases": ["pubmed", "semantic_scholar"],
        "inclusion_criteria": ["human studies", "published after 2020"],
        "exclusion_criteria": ["animal studies", "preprints"]
    }
}
```

### `find_similar`
Find papers similar to a reference paper.

**Parameters:**
- `reference_paper` (object/string, required): Reference paper or PDF path
- `similarity_threshold` (float): Minimum similarity score (0-1)
- `max_similar` (integer): Maximum similar papers to return

**Example:**
```python
{
    "type": "find_similar",
    "reference_paper": "path/to/paper.pdf",
    "similarity_threshold": 0.7,
    "max_similar": 20
}
```

## Usage Examples

### Basic Literature Search
```
User: "Search for recent papers on CRISPR gene editing in cancer"

Agent Action:
1. Formulates search query: "CRISPR AND (cancer OR oncology OR tumor)"
2. Searches PubMed and arXiv
3. Filters for papers from 2022-2024
4. Returns ranked list of relevant papers
```

### Systematic Review
```
User: "Help me conduct a systematic review on mindfulness for anxiety disorders"

Agent Action:
1. Develops search protocol with PICO framework
2. Creates comprehensive search strings
3. Searches multiple databases systematically
4. Removes duplicates
5. Screens titles and abstracts
6. Generates PRISMA flow diagram
7. Extracts data from included studies
```

### Paper Analysis
```
User: "Analyze this PDF and tell me about the methodology"

Agent Action:
1. Parses PDF structure
2. Identifies methods section
3. Extracts study design details
4. Summarizes sample size and procedures
5. Identifies statistical approaches
6. Notes any limitations mentioned
```

### Citation Network Analysis
```
User: "Show me the most influential papers in this field"

Agent Action:
1. Builds citation network from seed papers
2. Calculates citation metrics
3. Identifies highly cited papers
4. Detects citation clusters
5. Maps research evolution over time
```

## Best Practices

### For Literature Searches
1. **Use precise search terms**: Include synonyms and related terms
2. **Apply appropriate filters**: Balance comprehensiveness with relevance
3. **Search multiple databases**: Different databases have different coverage
4. **Document search strategy**: Keep track of queries and results
5. **Update searches regularly**: New papers are published constantly

### For PDF Processing
1. **Ensure PDF quality**: OCR may be needed for scanned documents
2. **Verify extracted data**: Always check critical information
3. **Handle missing data**: Not all PDFs have complete metadata
4. **Process in batches**: Large sets of PDFs can be processed together

### For Summarization
1. **Specify summary purpose**: Different uses need different summary types
2. **Set appropriate length**: Balance detail with conciseness
3. **Focus on key elements**: Methods, results, and conclusions
4. **Compare multiple papers**: Identify agreements and contradictions

### For Citation Analysis
1. **Start with seminal papers**: Use highly cited works as seeds
2. **Consider publication lag**: Recent papers have fewer citations
3. **Look for citation patterns**: Clusters indicate research themes
4. **Track citation context**: Not all citations are positive

## Output Formats

### Search Results
```json
{
    "papers": [
        {
            "title": "Paper Title",
            "authors": ["Author 1", "Author 2"],
            "year": 2024,
            "journal": "Journal Name",
            "doi": "10.1234/example",
            "abstract": "Abstract text...",
            "citation_count": 42,
            "source_database": "pubmed"
        }
    ],
    "total_found": 156,
    "search_query": "original query",
    "databases_searched": ["pubmed", "arxiv"]
}
```

### Parsed PDF
```json
{
    "title": "Extracted Title",
    "authors": ["List of Authors"],
    "abstract": "Abstract text",
    "sections": {
        "Introduction": "Content...",
        "Methods": "Content...",
        "Results": "Content...",
        "Discussion": "Content..."
    },
    "references": ["List of references"],
    "figures": [{"caption": "...", "page": 1}],
    "tables": [{"caption": "...", "content": "..."}]
}
```

### Citation Analysis
```json
{
    "network_stats": {
        "total_papers": 150,
        "total_citations": 3420,
        "average_citations": 22.8,
        "network_density": 0.34
    },
    "influential_papers": [
        {
            "title": "Highly Cited Paper",
            "citation_count": 523,
            "pagerank_score": 0.89
        }
    ],
    "citation_clusters": [
        {
            "cluster_id": 1,
            "theme": "Machine Learning Applications",
            "size": 45,
            "key_papers": []
        }
    ]
}
```

## Integration Tips

### With Other Agents
- **Pass to Appraisal Agent**: Send found papers for quality assessment
- **Send to Data Analysis Agent**: Extract data for meta-analysis
- **Forward to Writing Agent**: Use summaries for literature review sections
- **Share with Citation Agent**: Format references from search results

### With External Tools
- **Export to Zotero/Mendeley**: Save search results to reference managers
- **Create BibTeX files**: Generate bibliography files for LaTeX
- **Generate citation reports**: Create visualizations of citation networks

## Common Issues and Solutions

### No Search Results
- **Issue**: Query too specific
- **Solution**: Broaden search terms, remove filters, check spelling

### PDF Parsing Errors
- **Issue**: Scanned PDF without text layer
- **Solution**: Use OCR preprocessing or request text-based PDFs

### Incomplete Summaries
- **Issue**: Paper structure not recognized
- **Solution**: Manually specify sections to summarize

### Citation Data Missing
- **Issue**: Recent papers or preprints lack citations
- **Solution**: Use publication date filters or check journal websites

## Advanced Features

### Custom Search Protocols
Create reusable search strategies for specific research topics.

### Automated Alerts
Set up monitoring for new papers matching your criteria.

### Batch Processing
Process hundreds of papers simultaneously for large-scale reviews.

### Machine Learning Integration
Use embeddings to find semantically similar papers beyond keyword matching.
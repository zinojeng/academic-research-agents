# Academic Research Agents

A comprehensive system of AI agents for academic research and paper writing, from literature review to final publication.

## Features

- **Literature Discovery & Review**: Automated search and synthesis of academic papers
- **Critical Appraisal**: Systematic evaluation of research quality and methodology  
- **Data Analysis**: Statistical analysis and visualization capabilities
- **Academic Writing**: Structured paper drafting with proper academic style
- **Citation Management**: Automated citation formatting and bibliography generation
- **Review & Editing**: Grammar checking and style improvements
- **Research Design**: Study protocol development and hypothesis formulation
- **Workflow Coordination**: Orchestrated multi-agent collaboration

## ScholarAI Integration

This package includes integration with ScholarAI for enhanced literature search capabilities. ScholarAI provides:
- Advanced academic paper search
- Full-text access when available
- Citation network analysis
- Author-specific searches
- Related paper discovery

To use ScholarAI features, ensure you have the API key configured (see Installation section).

## Installation

### As a Python Package

```bash
# Clone the repository
git clone https://github.com/yourusername/academic-research-agents.git
cd academic-research-agents

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the package
pip install -e .

# For development
pip install -e ".[dev]"

# For MCP integration
pip install -e ".[mcp]"
```

### As a Claude MCP Tool

1. Copy the provided `claude-desktop-config.json` to your Claude configuration directory:
   ```bash
   cp claude-desktop-config.json ~/.claude/claude_desktop_config.json
   ```

Or manually add to your existing Claude configuration:

```json
{
  "mcpServers": {
    "academic-research-agents": {
      "command": "python",
      "args": ["-m", "academic_research_agents.mcp_server", "--port", "8080"],
      "env": {
        "PYTHONPATH": "/path/to/academic-research-agents"
      }
    },
    "scholarai_api": {
      "command": "npx",
      "args": ["-y", "scholarai-mcp", "--client=claude", "--tools=all"],
      "env": {
        "SCHOLARAI_API_KEY": "your-api-key"
      }
    }
  }
}
```

## Quick Start

### Python Usage

```python
from academic_research_agents import CoordinatorAgent, LiteratureAgent

# Initialize coordinator
coordinator = CoordinatorAgent("main-coordinator")

# Create a research project
project = coordinator.create_project({
    "title": "Impact of AI on Healthcare",
    "type": "systematic_review",
    "keywords": ["artificial intelligence", "healthcare", "clinical outcomes"]
})

# Start the research workflow
results = await coordinator.execute_workflow(project)
```

### Command Line Usage

```bash
# Run a literature review
academic-agents literature-review --query "machine learning healthcare" --output review.pdf

# Analyze research data
academic-agents analyze --data results.csv --method "meta-analysis"

# Generate a paper draft
academic-agents write --outline outline.json --style "ieee" --output draft.docx
```

## Agent Capabilities

### Literature Agent
- PubMed, arXiv, Google Scholar search
- PDF parsing and extraction
- Automatic summarization
- Citation network analysis

### Critical Appraisal Agent
- PRISMA compliance checking
- Risk of bias assessment
- Evidence quality grading (GRADE)
- Methodological evaluation

### Data Analysis Agent
- Descriptive and inferential statistics
- Meta-analysis with forest plots
- Power analysis
- Machine learning capabilities

### Writing Agent
- Multiple paper formats (IMRAD, narrative)
- Journal-specific formatting
- Abstract generation
- Keyword optimization

### Citation Agent
- 50+ citation styles
- Reference deduplication
- DOI/PMID lookup
- BibTeX export

## Configuration

Create `config.yaml`:

```yaml
agents:
  literature:
    max_papers: 100
    databases: ["pubmed", "arxiv", "semantic_scholar"]
  
  analysis:
    confidence_level: 0.95
    effect_size_threshold: 0.3
  
  writing:
    max_words: 8000
    language: "en"
    style: "academic"
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Citation

If you use this tool in your research, please cite:

```bibtex
@software{academic_research_agents,
  title = {Academic Research Agents: AI-Powered Research Assistant},
  year = {2024},
  url = {https://github.com/yourusername/academic-research-agents}
}
```
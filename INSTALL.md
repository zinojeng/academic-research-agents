# Installation Guide for Academic Research Agents

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

## Installation Methods

### Method 1: Install as Python Package

1. **Clone the repository**
   ```bash
   cd /Users/zino/Desktop/OpenAI
   git clone [repository-url] academic-research-agents
   cd academic-research-agents
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install the package**
   ```bash
   # For users
   pip install -e .
   
   # For developers (includes testing tools)
   pip install -e ".[dev]"
   
   # For MCP integration
   pip install -e ".[mcp]"
   ```

### Method 2: Install for Claude MCP Integration

1. **Follow steps 1-3 from Method 1**

2. **Configure Claude to use the MCP servers**
   
   Copy the provided configuration:
   ```bash
   cp claude-desktop-config.json ~/.claude/claude_desktop_config.json
   ```
   
   Or add to your existing Claude configuration file (`~/.claude/claude_desktop_config.json`):
   ```json
   {
     "mcpServers": {
       "academic-research-agents": {
         "command": "python",
         "args": ["-m", "academic_research_agents.mcp_server", "--port", "8080"],
         "env": {
           "PYTHONPATH": "/Users/zino/Desktop/OpenAI/academic-research-agents"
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

3. **Restart Claude** to load the new MCP server

## Usage

### Command Line Interface

```bash
# Activate virtual environment
source /Users/zino/Desktop/OpenAI/academic-research-agents/venv/bin/activate

# Search literature
academic-agents literature-review "machine learning healthcare" --max-results 100

# Conduct systematic review
academic-agents systematic-review "What is the effectiveness of AI in diagnosing cancer?" \
  --search-strings "artificial intelligence cancer diagnosis" "machine learning oncology" \
  --databases pubmed arxiv \
  --output review.json

# Analyze data
academic-agents analyze --data results.csv --method meta-analysis --output analysis.pdf

# Write paper section
academic-agents write --outline outline.json --style ieee --output draft.docx
```

### Python API

```python
from academic_research_agents import LiteratureAgent, CoordinatorAgent

# Initialize agent
agent = LiteratureAgent()
await agent.initialize()

# Search papers
result = await agent.process({
    "type": "search",
    "query": "COVID-19 vaccine effectiveness",
    "databases": ["pubmed"],
    "max_results": 50
})

# Access results
papers = result.data["papers"]
for paper in papers[:5]:
    print(f"- {paper['title']} ({paper['year']})")

# Cleanup
await agent.cleanup()
```

### Using in Claude

Once configured as an MCP server, you can use these commands in Claude:

```
"Search for recent papers on CRISPR gene editing"
"Critically appraise this research paper for bias"
"Perform a meta-analysis of these studies"
"Write an introduction section about climate change impacts"
"Format these references in APA style"
"Design a randomized controlled trial for testing a new drug"
```

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# API Keys (if needed)
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
SCHOLARAI_API_KEY=your_scholarai_key

# Agent Settings
ACADEMIC_AGENTS_MAX_RETRIES=3
ACADEMIC_AGENTS_TIMEOUT=3600
ACADEMIC_AGENTS_CACHE_ENABLED=true
ACADEMIC_AGENTS_LOG_LEVEL=INFO

# Database Access (optional)
PUBMED_API_KEY=your_pubmed_key
SEMANTIC_SCHOLAR_API_KEY=your_ss_key
```

### Configuration File

Create `config.yaml` in the project root:

```yaml
agents:
  literature:
    max_concurrent_searches: 5
    cache_ttl_hours: 24
    
  analysis:
    default_confidence_level: 0.95
    visualization_dpi: 300
    
  writing:
    default_style: "academic"
    max_words: 8000

workflows:
  systematic_review:
    prisma_compliant: true
    auto_deduplication: true
```

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure you've activated the virtual environment
   ```bash
   source /Users/zino/Desktop/OpenAI/academic-research-agents/venv/bin/activate
   ```

2. **MCP Server Not Found**: Check Claude configuration path
   ```bash
   # Verify the command works
   /Users/zino/Desktop/OpenAI/academic-research-agents/venv/bin/academic-agents-mcp --help
   ```

3. **Missing Dependencies**: Reinstall with all extras
   ```bash
   pip install -e ".[dev,mcp]"
   ```

4. **API Rate Limits**: Configure rate limiting in `config.yaml`

### Getting Help

- Check the [README](README.md) for usage examples
- Review the [API documentation](docs/api.md)
- Submit issues on GitHub

## Development

### Running Tests

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=academic_research_agents
```

### Adding New Agents

1. Create new agent class inheriting from `BaseAgent`
2. Add agent type to `config.py`
3. Implement required methods
4. Add to `__init__.py` exports
5. Update MCP tool definitions if needed

## Updates

To update the package:

```bash
cd /Users/zino/Desktop/OpenAI/academic-research-agents
git pull
pip install -e . --upgrade
```

For MCP users, restart Claude after updating.
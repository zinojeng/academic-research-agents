# ScholarAI Integration Guide

## Overview

ScholarAI is integrated with the Academic Research Agents system to provide enhanced literature search capabilities. ScholarAI specializes in searching and analyzing academic papers with advanced AI-powered features.

## Configuration

### MCP Server Setup

The ScholarAI MCP server is configured in `scholarai-mcp-config.json`:

```json
{
  "mcpServers": {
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

### Adding to Claude Configuration

To use ScholarAI with Claude, merge the ScholarAI configuration with your main Claude configuration:

1. Open your Claude configuration file (`~/.claude/claude_desktop_config.json`)
2. Add the ScholarAI server configuration to the existing `mcpServers` section
3. Restart Claude to load the new server

Example merged configuration:
```json
{
  "mcpServers": {
    "academic-research": {
      "command": "/path/to/academic-agents-mcp",
      "args": ["--port", "8080"]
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

## Available ScholarAI Tools

When `--tools=all` is specified, ScholarAI provides access to:

1. **Paper Search** - Advanced academic paper search
2. **Paper Details** - Get detailed information about specific papers
3. **Citation Analysis** - Analyze paper citations and references
4. **Full Text Access** - Retrieve full text when available
5. **Related Papers** - Find similar and related research
6. **Author Search** - Search papers by specific authors
7. **Keyword Extraction** - Extract key concepts from papers

## Usage Examples

### Basic Paper Search
```
"Use ScholarAI to find recent papers on quantum computing applications in drug discovery"
```

### Detailed Paper Analysis
```
"Get the full details of this paper using ScholarAI: [DOI or paper title]"
```

### Citation Network
```
"Use ScholarAI to analyze the citation network for this seminal paper on CRISPR"
```

### Author-Specific Search
```
"Find all papers by Dr. Jennifer Doudna using ScholarAI"
```

## Integration with Academic Research Agents

ScholarAI complements the existing agents:

### With Literature Agent
- ScholarAI provides an additional data source beyond PubMed, arXiv, and Semantic Scholar
- More sophisticated relevance ranking
- Better full-text access
- Enhanced metadata extraction

### With Appraisal Agent
- ScholarAI can provide quality metrics
- Citation-based impact assessment
- Journal quality indicators

### With Data Analysis Agent
- Export citation data for network analysis
- Bibliometric analysis capabilities
- Trend identification

### With Writing Agent
- Find exemplar papers in target journals
- Analyze writing styles of successful papers
- Identify key terminology usage

## Best Practices

1. **Use ScholarAI for**:
   - Hard-to-find papers
   - Cross-disciplinary searches
   - Recent preprints
   - Citation network analysis
   - Full-text retrieval

2. **Combine with Other Agents**:
   - Use Literature Agent for systematic searches
   - Use ScholarAI for targeted deep dives
   - Cross-validate results between sources

3. **API Key Management**:
   - Keep your API key secure
   - Monitor usage limits
   - Use environment variables for production

## Troubleshooting

### ScholarAI Not Responding
1. Check API key is valid
2. Verify internet connection
3. Ensure npx can download packages
4. Check Claude logs for errors

### Rate Limiting
- ScholarAI may have rate limits
- Space out large requests
- Use batch operations when available

### Integration Issues
- Ensure both MCP servers don't conflict
- Check port availability
- Verify environment variables

## Advanced Features

### Custom Queries
ScholarAI supports advanced query syntax:
- Boolean operators: AND, OR, NOT
- Field-specific searches: author:, title:, journal:
- Date ranges: after:2020, before:2023
- Citation filters: citations>100

### Export Options
- BibTeX format
- RIS format
- JSON with full metadata
- CSV for analysis

### Programmatic Access
When using the API directly:
```python
# Example integration with Literature Agent
class EnhancedLiteratureAgent(LiteratureAgent):
    def __init__(self):
        super().__init__()
        self.scholarai = ScholarAIClient(api_key=os.getenv("SCHOLARAI_API_KEY"))
    
    async def search_with_scholarai(self, query, filters=None):
        results = await self.scholarai.search(
            query=query,
            filters=filters,
            limit=100
        )
        return self.process_scholarai_results(results)
```

## Security Notes

- The API key is stored in the configuration file
- For production use, consider using environment variables
- Rotate API keys regularly
- Monitor usage for unusual activity

## Updates and Maintenance

- Check for ScholarAI MCP updates: `npm update scholarai-mcp`
- Monitor API changes in ScholarAI documentation
- Update integration code as needed
- Keep API key current with your ScholarAI account
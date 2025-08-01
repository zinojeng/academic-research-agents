#!/bin/bash

# Setup script for Academic Research Agents with ScholarAI MCP integration

echo "Setting up Academic Research Agents with ScholarAI integration..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install package with MCP support
echo "Installing package with MCP support..."
pip install -e ".[mcp]"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << EOF
# API Keys
SCHOLARAI_API_KEY=yuGFXUfV12soega1O3QGjGur86r2IqgYOmOcj9HfR7Vo1kCnE300z13V7SE6pgSw

# Agent Settings
ACADEMIC_AGENTS_MAX_RETRIES=3
ACADEMIC_AGENTS_TIMEOUT=3600
ACADEMIC_AGENTS_CACHE_ENABLED=true
ACADEMIC_AGENTS_LOG_LEVEL=INFO
EOF
    echo ".env file created with ScholarAI API key"
else
    echo ".env file already exists"
fi

# Check if Claude config directory exists
CLAUDE_CONFIG_DIR="$HOME/.claude"
if [ ! -d "$CLAUDE_CONFIG_DIR" ]; then
    echo "Creating Claude configuration directory..."
    mkdir -p "$CLAUDE_CONFIG_DIR"
fi

# Backup existing Claude config if it exists
if [ -f "$CLAUDE_CONFIG_DIR/claude_desktop_config.json" ]; then
    echo "Backing up existing Claude configuration..."
    cp "$CLAUDE_CONFIG_DIR/claude_desktop_config.json" "$CLAUDE_CONFIG_DIR/claude_desktop_config.json.backup"
fi

# Copy Claude configuration
echo "Installing Claude MCP configuration..."
cp claude-desktop-config.json "$CLAUDE_CONFIG_DIR/claude_desktop_config.json"

# Update paths in the configuration
echo "Updating configuration paths..."
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s|/Users/zino/Desktop/OpenAI/academic-research-agents|$SCRIPT_DIR|g" "$CLAUDE_CONFIG_DIR/claude_desktop_config.json"
else
    # Linux
    sed -i "s|/Users/zino/Desktop/OpenAI/academic-research-agents|$SCRIPT_DIR|g" "$CLAUDE_CONFIG_DIR/claude_desktop_config.json"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Restart Claude Desktop to load the new MCP servers"
echo "2. Test the integration with: 'Search for papers using ScholarAI'"
echo "3. Review the documentation in docs/scholarai-integration.md"
echo ""
echo "Your Academic Research Agents are now integrated with:"
echo "- ScholarAI for enhanced literature search"
echo "- PubMed, arXiv, and Semantic Scholar"
echo "- Full workflow automation capabilities"
echo ""
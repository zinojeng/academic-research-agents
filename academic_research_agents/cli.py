"""
Command-line interface for Academic Research Agents
"""

import argparse
import asyncio
import json
import sys
from pathlib import Path
from typing import Optional, Dict, Any

from .agents import CoordinatorAgent, LiteratureAgent
from .config import WorkflowType, AgentType

async def literature_review_command(args):
    """Execute literature review"""
    agent = LiteratureAgent("cli-literature")
    await agent.initialize()
    
    task = {
        "type": "search",
        "query": args.query,
        "databases": args.databases or ["pubmed", "arxiv"],
        "max_results": args.max_results,
        "filters": {}
    }
    
    if args.year_from:
        task["filters"]["year_from"] = args.year_from
    if args.year_to:
        task["filters"]["year_to"] = args.year_to
    
    result = await agent.process(task)
    
    if result.success:
        papers = result.data.get("papers", [])
        print(f"Found {len(papers)} papers")
        
        if args.output:
            output_path = Path(args.output)
            if output_path.suffix == ".json":
                with open(output_path, "w") as f:
                    json.dump(papers, f, indent=2)
            else:
                # Simple text output
                with open(output_path, "w") as f:
                    for i, paper in enumerate(papers, 1):
                        f.write(f"{i}. {paper.get('title', 'Unknown')}\n")
                        f.write(f"   Authors: {', '.join(paper.get('authors', []))}\n")
                        f.write(f"   Year: {paper.get('year', 'Unknown')}\n")
                        f.write(f"   Source: {paper.get('source_database', 'Unknown')}\n\n")
        else:
            # Print to console
            for i, paper in enumerate(papers[:10], 1):  # Show first 10
                print(f"\n{i}. {paper.get('title', 'Unknown')}")
                print(f"   Authors: {', '.join(paper.get('authors', []))}")
                print(f"   Year: {paper.get('year', 'Unknown')}")
    else:
        print(f"Error: {', '.join(result.errors)}")
    
    await agent.cleanup()

async def systematic_review_command(args):
    """Execute systematic review workflow"""
    # Initialize agents
    agents = {
        AgentType.LITERATURE: LiteratureAgent("cli-literature"),
        AgentType.COORDINATOR: None
    }
    
    coordinator = CoordinatorAgent("cli-coordinator", agents)
    agents[AgentType.COORDINATOR] = coordinator
    
    await coordinator.initialize()
    
    # Build protocol
    protocol = {
        "search_strings": args.search_strings,
        "databases": args.databases or ["pubmed", "arxiv"],
        "inclusion_criteria": args.inclusion or [],
        "exclusion_criteria": args.exclusion or []
    }
    
    task = {
        "type": "workflow",
        "workflow_type": "systematic_review",
        "parameters": {
            "research_question": args.question,
            "protocol": protocol
        }
    }
    
    result = await coordinator.process(task)
    
    if result.success:
        print("Systematic review completed successfully")
        if args.output:
            with open(args.output, "w") as f:
                json.dump(result.data, f, indent=2)
        else:
            print(json.dumps(result.data, indent=2))
    else:
        print(f"Error: {', '.join(result.errors)}")
    
    await coordinator.cleanup()

async def analyze_command(args):
    """Execute data analysis"""
    print("Data analysis functionality not yet implemented")
    # TODO: Implement when DataAnalysisAgent is ready

async def write_command(args):
    """Execute paper writing"""
    print("Paper writing functionality not yet implemented")
    # TODO: Implement when AcademicWritingAgent is ready

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Academic Research Agents - AI-powered research assistant"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Literature review command
    lit_parser = subparsers.add_parser("literature-review", help="Search and review literature")
    lit_parser.add_argument("query", help="Search query")
    lit_parser.add_argument("--databases", nargs="+", help="Databases to search")
    lit_parser.add_argument("--max-results", type=int, default=50, help="Maximum results")
    lit_parser.add_argument("--year-from", type=int, help="Start year filter")
    lit_parser.add_argument("--year-to", type=int, help="End year filter")
    lit_parser.add_argument("--output", help="Output file path")
    
    # Systematic review command
    sys_parser = subparsers.add_parser("systematic-review", help="Conduct systematic review")
    sys_parser.add_argument("question", help="Research question (PICO format)")
    sys_parser.add_argument("--search-strings", nargs="+", required=True, help="Search queries")
    sys_parser.add_argument("--databases", nargs="+", help="Databases to search")
    sys_parser.add_argument("--inclusion", nargs="+", help="Inclusion criteria")
    sys_parser.add_argument("--exclusion", nargs="+", help="Exclusion criteria")
    sys_parser.add_argument("--output", help="Output file path")
    
    # Data analysis command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze research data")
    analyze_parser.add_argument("--data", required=True, help="Data file path")
    analyze_parser.add_argument("--method", required=True, help="Analysis method")
    analyze_parser.add_argument("--output", help="Output file path")
    
    # Paper writing command
    write_parser = subparsers.add_parser("write", help="Generate paper draft")
    write_parser.add_argument("--outline", required=True, help="Paper outline JSON file")
    write_parser.add_argument("--style", default="default", help="Writing style")
    write_parser.add_argument("--output", required=True, help="Output file path")
    
    # Version command
    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Map commands to functions
    command_map = {
        "literature-review": literature_review_command,
        "systematic-review": systematic_review_command,
        "analyze": analyze_command,
        "write": write_command
    }
    
    # Run the appropriate command
    if args.command in command_map:
        asyncio.run(command_map[args.command](args))
    else:
        print(f"Unknown command: {args.command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
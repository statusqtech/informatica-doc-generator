"""
MCP Server for Informatica XML Metadata Extraction.

This tool parses Informatica Mapping/Workflow XML files and returns 
structured JSON metadata. The AI model uses this metadata to generate 
Technical Documentation and Source-to-Target Mapping documents.

Usage:
    As MCP Server: python src/mcp_tool.py
    Standalone:    python src/mcp_tool.py <mapping.xml> <workflow.xml>
"""

import sys
import json
from pathlib import Path

# Import parsers
sys.path.insert(0, str(Path(__file__).parent))
from parser.mapping_parser import parse_mapping_xml
from parser.workflow_parser import parse_workflow_xml

# Try to import MCP SDK
try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, TextContent
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False


def extract_informatica_metadata(mapping_path: str, workflow_path: str) -> dict:
    """
    Extract metadata from Informatica XML files.
    
    Args:
        mapping_path: Path to Mapping XML
        workflow_path: Path to Workflow XML
    
    Returns:
        dict: Structured metadata for AI to generate documentation
    """
    mapping_file = Path(mapping_path)
    workflow_file = Path(workflow_path)
    
    if not mapping_file.exists():
        raise FileNotFoundError(f"Mapping file not found: {mapping_path}")
    if not workflow_file.exists():
        raise FileNotFoundError(f"Workflow file not found: {workflow_path}")
    
    return {
        'mapping': parse_mapping_xml(str(mapping_file)),
        'workflow': parse_workflow_xml(str(workflow_file))
    }


# MCP Server setup
if MCP_AVAILABLE:
    app = Server("informatica-metadata")
    
    @app.list_tools()
    async def list_tools():
        return [
            Tool(
                name="extract_informatica_metadata",
                description="Parse Informatica Mapping and Workflow XML files. Returns structured metadata (sources, targets, transformations, field mappings, sessions, tasks, dependencies) for generating Technical Documentation and Source-to-Target Mapping documents.",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "mapping_path": {
                            "type": "string",
                            "description": "Path to Informatica Mapping XML file"
                        },
                        "workflow_path": {
                            "type": "string",
                            "description": "Path to Informatica Workflow XML file"
                        }
                    },
                    "required": ["mapping_path", "workflow_path"]
                }
            )
        ]
    
    @app.call_tool()
    async def call_tool(name: str, arguments: dict):
        if name == "extract_informatica_metadata":
            result = extract_informatica_metadata(
                arguments["mapping_path"],
                arguments["workflow_path"]
            )
            return [TextContent(type="text", text=json.dumps(result, indent=2))]
        raise ValueError(f"Unknown tool: {name}")
    
    async def main():
        async with stdio_server() as (read_stream, write_stream):
            await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    if MCP_AVAILABLE and len(sys.argv) == 1:
        # Run as MCP server
        import asyncio
        asyncio.run(main())
    elif len(sys.argv) == 3:
        # Standalone usage
        try:
            metadata = extract_informatica_metadata(sys.argv[1], sys.argv[2])
            print(json.dumps(metadata, indent=2))
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Usage:")
        print("  MCP Server:  python src/mcp_tool.py")
        print("  Standalone:  python src/mcp_tool.py <mapping.xml> <workflow.xml>")
        sys.exit(1)

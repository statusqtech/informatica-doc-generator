# Informatica Doc Generator

Parses Informatica XML files and generates technical documentation.

```
Input:                    Output:
├── mapping.xml    →      ├── technical_document.md
└── workflow.xml   →      └── mapping_document.md
```

## Quick Start

```bash
cd informatica-doc-generator
python src/main.py -m samples/sample_mapping.xml -w samples/sample_workflow.xml -o out/
```

**Options:**
| Flag | Required | Description |
|------|----------|-------------|
| `-m, --mapping` | Yes | Informatica Mapping XML file |
| `-w, --workflow` | Yes | Informatica Workflow XML file |
| `-o, --output` | No | Output directory (default: `out/`) |

## Output

**technical_document.md** — Sources, targets, transformations, workflow execution flow

**mapping_document.md** — Field-level source → transformation → target mappings

## Project Structure

```
src/
├── main.py              # CLI entry point
├── doc_generator.py     # Document generation
├── mcp_tool.py          # MCP server (for AI integration)
└── parser/
    ├── mapping_parser.py
    └── workflow_parser.py
```

## MCP Server (Optional)

For AI/LLM integration:

```bash
pip install mcp
python src/mcp_tool.py
```

Returns structured JSON metadata via the `extract_informatica_metadata` tool.

## Requirements

- Python 3.8+
- Optional: `mcp` package for MCP server

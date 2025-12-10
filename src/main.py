"""
Informatica Doc Generator - Main Entry Point

Parses Informatica Mapping and Workflow XML files and generates:
1. Technical Documentation
2. Source-to-Target Mapping Document
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from parser.mapping_parser import parse_mapping_xml
from parser.workflow_parser import parse_workflow_xml
from doc_generator import generate_technical_document, generate_mapping_document


def main():
    parser = argparse.ArgumentParser(
        description='Generate documentation from Informatica XML files'
    )
    parser.add_argument('-m', '--mapping', required=True, help='Mapping XML file')
    parser.add_argument('-w', '--workflow', required=True, help='Workflow XML file')
    parser.add_argument('-o', '--output', default='out', help='Output directory')
    
    args = parser.parse_args()
    
    # Validate inputs
    mapping_path = Path(args.mapping)
    workflow_path = Path(args.workflow)
    
    if not mapping_path.exists():
        print(f"Error: Mapping file not found: {mapping_path}")
        sys.exit(1)
    if not workflow_path.exists():
        print(f"Error: Workflow file not found: {workflow_path}")
        sys.exit(1)
    
    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Parsing: {mapping_path.name}, {workflow_path.name}")
    
    # Parse XML files
    mapping_data = parse_mapping_xml(str(mapping_path))
    workflow_data = parse_workflow_xml(str(workflow_path))
    
    print(f"  Mapping: {mapping_data['mapping_name']}")
    print(f"  Workflow: {workflow_data['workflow_name']}")
    print(f"  Sources: {len(mapping_data['sources'])}, Targets: {len(mapping_data['targets'])}")
    print(f"  Transformations: {len(mapping_data['transformations'])}")
    
    # Generate documents
    tech_doc = generate_technical_document(mapping_data, workflow_data)
    mapping_doc = generate_mapping_document(mapping_data, workflow_data)
    
    # Write output files
    tech_path = output_dir / "technical_document.md"
    mapping_path = output_dir / "mapping_document.md"
    
    tech_path.write_text(tech_doc)
    mapping_path.write_text(mapping_doc)
    
    print(f"\nGenerated:")
    print(f"  {tech_path}")
    print(f"  {mapping_path}")


if __name__ == "__main__":
    main()

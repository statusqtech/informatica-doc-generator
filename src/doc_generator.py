"""
Simple document generator for Informatica metadata.
Generates Technical Document and Source-to-Target Mapping Document.
"""

from datetime import datetime


def generate_technical_document(mapping: dict, workflow: dict) -> str:
    """Generate technical documentation markdown."""
    lines = [
        "# Technical Documentation",
        "",
        f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*",
        "",
        "## Overview",
        "",
        f"**Mapping:** {mapping.get('mapping_name', 'N/A')}",
        f"**Workflow:** {workflow.get('workflow_name', 'N/A')}",
        "",
        "---",
        "",
        "## Sources",
        ""
    ]
    
    for source in mapping.get('sources', []):
        lines.append(f"### {source['name']}")
        lines.append(f"- **Type:** {source['type']}")
        lines.append("")
        if source.get('fields'):
            lines.append("| Field | Data Type | Precision | Scale |")
            lines.append("|-------|-----------|-----------|-------|")
            for f in source['fields']:
                lines.append(f"| {f['name']} | {f['datatype']} | {f['precision']} | {f['scale']} |")
            lines.append("")
    
    lines.extend(["---", "", "## Targets", ""])
    
    for target in mapping.get('targets', []):
        lines.append(f"### {target['name']}")
        lines.append(f"- **Type:** {target['type']}")
        lines.append(f"- **Table:** {target.get('table', 'N/A')}")
        lines.append("")
        if target.get('fields'):
            lines.append("| Field | Data Type | Key Type |")
            lines.append("|-------|-----------|----------|")
            for f in target['fields']:
                lines.append(f"| {f['name']} | {f['datatype']} | {f.get('keytype', '')} |")
            lines.append("")
    
    lines.extend(["---", "", "## Transformations", ""])
    
    for trans in mapping.get('transformations', []):
        lines.append(f"### {trans['name']}")
        lines.append(f"- **Type:** {trans['type']}")
        if trans.get('description'):
            lines.append(f"- **Description:** {trans['description']}")
        if trans.get('expression'):
            lines.append(f"- **Expression:** `{trans['expression']}`")
        lines.append("")
    
    lines.extend(["---", "", "## Workflow Details", ""])
    
    for session in workflow.get('sessions', []):
        lines.append(f"### Session: {session['name']}")
        if session.get('description'):
            lines.append(f"- **Description:** {session['description']}")
        lines.append("")
    
    if workflow.get('dependencies'):
        lines.extend(["### Execution Flow", ""])
        for dep in workflow['dependencies']:
            lines.append(f"- {dep['from_task']} → {dep['to_task']}")
        lines.append("")
    
    return "\n".join(lines)


def generate_mapping_document(mapping: dict, workflow: dict) -> str:
    """Generate source-to-target mapping document."""
    lines = [
        "# Source-to-Target Mapping Document",
        "",
        f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*",
        "",
        f"**Mapping:** {mapping.get('mapping_name', 'N/A')}",
        f"**Workflow:** {workflow.get('workflow_name', 'N/A')}",
        "",
        "---",
        "",
        "## Field Mappings",
        "",
        "| From Instance | From Field | To Instance | To Field |",
        "|---------------|------------|-------------|----------|"
    ]
    
    for fm in mapping.get('field_mappings', []):
        lines.append(f"| {fm['from_instance']} | {fm['from_field']} | {fm['to_instance']} | {fm['to_field']} |")
    
    lines.extend([
        "",
        "---",
        "",
        "## Source-to-Target Summary",
        ""
    ])
    
    # Build simple source-to-target summary
    sources = {s['name'] for s in mapping.get('sources', [])}
    targets = {t['name'] for t in mapping.get('targets', [])}
    
    lines.append("| Source | Target | Transformation |")
    lines.append("|--------|--------|----------------|")
    
    for source in mapping.get('sources', []):
        for target in mapping.get('targets', []):
            trans_names = [t['name'] for t in mapping.get('transformations', [])]
            trans_str = " → ".join(trans_names) if trans_names else "Direct"
            lines.append(f"| {source['name']} | {target['name']} | {trans_str} |")
    
    lines.append("")
    
    return "\n".join(lines)


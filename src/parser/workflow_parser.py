"""
Parser for Informatica Workflow XML files.
Extracts sessions, tasks, connections, and dependencies.
"""

import xml.etree.ElementTree as ET


def parse_workflow_xml(file_path: str) -> dict:
    """
    Parse Informatica Workflow XML and extract metadata.

    Args:
        file_path: Path to the Workflow XML file.

    Returns:
        dict with workflow_name, sessions, tasks, connections, dependencies
    """
    tree = ET.parse(file_path)
    root = tree.getroot()

    result = {
        'workflow_name': None,
        'sessions': [],
        'tasks': [],
        'connections': [],
        'dependencies': []
    }

    # Workflow name
    workflow = root.find(".//WORKFLOW")
    if workflow is not None:
        result['workflow_name'] = workflow.get('NAME', '')

    # Sessions
    for session in root.findall(".//SESSION"):
        result['sessions'].append({
            'name': session.get('NAME', ''),
            'mapping_name': session.get('MAPPINGNAME', ''),
            'description': session.get('DESCRIPTION', '')
        })

    # Tasks
    for task in root.findall(".//TASK"):
        result['tasks'].append({
            'name': task.get('NAME', ''),
            'type': task.get('TYPE', ''),
            'description': task.get('DESCRIPTION', '')
        })

    # Connections
    for conn in root.findall(".//CONNECTION"):
        result['connections'].append({
            'name': conn.get('NAME', ''),
            'type': conn.get('TYPE', ''),
            'database': conn.get('DATABASE', '')
        })

    # Dependencies (from LINK elements)
    for link in root.findall(".//LINK"):
        from_task = link.get('FROMTASK', '')
        to_task = link.get('TOTASK', '')
        if from_task and to_task:
            result['dependencies'].append({
                'from_task': from_task,
                'to_task': to_task
            })

    # Dependencies (from WORKFLOWLINK elements)
    for link in root.findall(".//WORKFLOWLINK"):
        from_task = link.get('FROMTASK', '')
        to_task = link.get('TOTASK', '')
        if from_task and to_task:
            result['dependencies'].append({
                'from_task': from_task,
                'to_task': to_task
            })

    return result

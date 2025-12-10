"""
Parser for Informatica Mapping XML files.
Extracts sources, targets, transformations, and field mappings.
"""

import xml.etree.ElementTree as ET


def parse_mapping_xml(file_path: str) -> dict:
    """
    Parse Informatica Mapping XML and extract metadata.

    Args:
        file_path: Path to the Mapping XML file.

    Returns:
        dict with mapping_name, sources, targets, transformations, field_mappings
    """
    tree = ET.parse(file_path)
    root = tree.getroot()

    result = {
        'mapping_name': None,
        'sources': [],
        'targets': [],
        'transformations': [],
        'field_mappings': []
    }

    # Mapping name
    mapping = root.find(".//MAPPING")
    if mapping is not None:
        result['mapping_name'] = mapping.get('NAME', '')

    # Sources
    for source in root.findall(".//SOURCE"):
        fields = []
        for field in source.findall(".//FIELD"):
            fields.append({
                'name': field.get('NAME', ''),
                'datatype': field.get('DATATYPE', ''),
                'precision': field.get('PRECISION', ''),
                'scale': field.get('SCALE', '')
            })
        result['sources'].append({
            'name': source.get('NAME', ''),
            'type': source.get('TYPE', ''),
            'fields': fields
        })

    # Targets
    for target in root.findall(".//TARGET"):
        fields = []
        for field in target.findall(".//FIELD"):
            fields.append({
                'name': field.get('NAME', ''),
                'datatype': field.get('DATATYPE', ''),
                'precision': field.get('PRECISION', ''),
                'scale': field.get('SCALE', ''),
                'keytype': field.get('KEYTYPE', '')
            })
        result['targets'].append({
            'name': target.get('NAME', ''),
            'type': target.get('TYPE', ''),
            'table': target.get('TABLE', ''),
            'fields': fields
        })

    # Transformations
    for trans in root.findall(".//TRANSFORMATION"):
        expression = None
        expr_elem = trans.find(".//EXPRESSION")
        if expr_elem is not None:
            expression = expr_elem.text

        result['transformations'].append({
            'name': trans.get('NAME', ''),
            'type': trans.get('TYPE', ''),
            'description': trans.get('DESCRIPTION', ''),
            'expression': expression
        })

    # Field mappings (connectors)
    for conn in root.findall(".//CONNECTOR"):
        result['field_mappings'].append({
            'from_instance': conn.get('FROMINSTANCE', ''),
            'from_field': conn.get('FROMFIELD', ''),
            'to_instance': conn.get('TOINSTANCE', ''),
            'to_field': conn.get('TOFIELD', '')
        })

    return result

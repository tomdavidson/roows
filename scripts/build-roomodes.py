#!/usr/bin/env python3
"""
Generate .roomodes YAML from .zflow/modes/*.md files.

Usage:
    python scripts/build-roomodes.py > .roomodes
    # or
    ./scripts/build-roomodes.py > .roomodes
"""

import os
import re
import sys
from pathlib import Path


def parse_mode_file(filepath: Path) -> dict | None:
    """Parse a mode markdown file into a dict."""
    content = filepath.read_text()
    
    mode = {}
    
    # Extract slug from ## Identity section
    slug_match = re.search(r'\*\*slug:\*\*\s*(\S+)', content)
    if slug_match:
        mode['slug'] = slug_match.group(1)
    else:
        # Fallback to filename
        mode['slug'] = filepath.stem
    
    # Extract name
    name_match = re.search(r'\*\*name:\*\*\s*(.+?)\n', content)
    if name_match:
        mode['name'] = name_match.group(1).strip()
    else:
        mode['name'] = mode['slug'].title()
    
    # Extract When To Use
    when_match = re.search(r'## When To Use\n\n(.+?)(?=\n## |$)', content, re.DOTALL)
    if when_match:
        mode['whenToUse'] = ' '.join(when_match.group(1).strip().split())
    
    # Extract Role Definition
    role_match = re.search(r'## Role Definition\n\n(.+?)(?=\n## |$)', content, re.DOTALL)
    if role_match:
        mode['roleDefinition'] = ' '.join(role_match.group(1).strip().split())
    
    # Extract Instructions as customInstructions
    instr_match = re.search(r'## Instructions\n\n(.+?)(?=\n## |$)', content, re.DOTALL)
    if instr_match:
        mode['customInstructions'] = ' '.join(instr_match.group(1).strip().split())
    
    # Extract Permissions as groups
    perm_match = re.search(r'## Permissions\n\n(.+?)(?=\n## |$)', content, re.DOTALL)
    if perm_match:
        perms_text = perm_match.group(1)
        perms = re.findall(r'-\s*(\w+)', perms_text)
        mode['groups'] = perms if perms else ['read']
    else:
        mode['groups'] = ['read']
    
    # Validate required fields
    if 'slug' not in mode or 'roleDefinition' not in mode:
        print(f"Warning: {filepath} missing required fields", file=sys.stderr)
        return None
    
    return mode


def escape_yaml_string(s: str) -> str:
    """Escape a string for YAML multiline."""
    # Replace problematic characters
    s = s.replace('\"', '\\"')
    return s


def mode_to_yaml(mode: dict) -> str:
    """Convert a mode dict to YAML string."""
    lines = []
    lines.append(f"  - slug: {mode['slug']}")
    lines.append(f"    name: {mode['name']}")
    
    if 'whenToUse' in mode:
        lines.append(f"    whenToUse: >-")
        lines.append(f"      {escape_yaml_string(mode['whenToUse'])}")
    
    lines.append(f"    roleDefinition: >-")
    lines.append(f"      {escape_yaml_string(mode['roleDefinition'])}")
    
    if 'customInstructions' in mode:
        lines.append(f"    customInstructions: >-")
        lines.append(f"      {escape_yaml_string(mode['customInstructions'])}")
    
    lines.append(f"    groups:")
    for group in mode['groups']:
        lines.append(f"      - {group}")
    
    return '\n'.join(lines)


def main():
    # Find project root (where .zflow is)
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    modes_dir = project_root / '.zflow' / 'modes'
    
    if not modes_dir.exists():
        print(f"Error: {modes_dir} not found", file=sys.stderr)
        sys.exit(1)
    
    # Parse all mode files
    modes = []
    for md_file in sorted(modes_dir.glob('*.md')):
        mode = parse_mode_file(md_file)
        if mode:
            modes.append(mode)
    
    if not modes:
        print("Error: No valid mode files found", file=sys.stderr)
        sys.exit(1)
    
    # Generate YAML
    print("# yaml-language-server: $schema=https://www.schemastore.org/roomodes.json")
    print("# Generated from .zflow/modes/*.md - do not edit directly")
    print(f"# Run: python scripts/build-roomodes.py > .roomodes")
    print()
    print("customModes:")
    
    for mode in modes:
        print(mode_to_yaml(mode))
        print()
    
    # Add disabled modes to override Roo defaults
    disabled = [
        ('architect', 'architect (disabled)'),
        ('debug', 'debug (disabled)'),
    ]
    for slug, name in disabled:
        print(f"  - slug: {slug}")
        print(f"    name: {name}")
        print(f"    roleDefinition: This mode is not in use. Please use a different mode.")
        print(f"    groups: []")
        print()


if __name__ == '__main__':
    main()

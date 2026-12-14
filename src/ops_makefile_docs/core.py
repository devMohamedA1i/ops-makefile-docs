"""Parse Makefiles, Justfiles, and npm scripts into help tables."""

from __future__ import annotations

import json
import re
from pathlib import Path

MAKE_TARGET = re.compile(r"^([A-Za-z0-9_.-]+)\s*:(?!=)\s*(?:##\s*(.*))?$")
JUST_TARGET = re.compile(r"^([A-Za-z0-9_-]+)(?:\s+[^:=]+)?:\s*(?:#\s*(.*))?$")
PHONY_RE = re.compile(r"^\.PHONY\s*:")


def parse_makefile(text):
    targets = []
    stack = []
    for line in str(text).splitlines():
        if PHONY_RE.match(line):
            continue
        match = MAKE_TARGET.match(line)
        if match and not line.startswith(("\t", " ", "#")):
            name = match.group(1)
            if name in {"ifeq", "ifneq", "else", "endif"}:
                continue
            targets.append(
                {"name": name, "description": (match.group(2) or "").strip(), "source": "Makefile"}
            )
            last = targets[-1]
            stack.append(last)
            continue
        if line.startswith("\t") and stack:
            continue
    return targets


def parse_justfile(text):
    targets = []
    for line in str(text).splitlines():
        if line.startswith(("@", " ", "\t", "#", "[")) or ":=" in line or "=" in line.split(":")[0]:
            continue
        match = JUST_TARGET.match(line)
        if match and not line.rstrip().endswith(":"):
            targets.append(
                {
                    "name": match.group(1),
                    "description": (match.group(2) or "").strip(),
                    "source": "Justfile",
                }
            )
            continue
        if match and line.rstrip().endswith(":"):
            targets.append(
                {
                    "name": match.group(1),
                    "description": (match.group(2) or "").strip(),
                    "source": "Justfile",
                }
            )
    return targets


def parse_npm_scripts(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [
        {"name": name, "description": str(command), "source": "package.json"}
        for name, command in sorted((data.get("scripts") or {}).items())
    ]


def parse_file(path):
    target = Path(path)
    if target.name == "package.json":
        return parse_npm_scripts(target)
    text = target.read_text(encoding="utf-8")
    if target.name in {"Justfile", "justfile"}:
        return parse_justfile(text)
    return parse_makefile(text)


def collect(directory):
    base = Path(directory)
    targets = []
    for candidate in ("Makefile", "makefile", "Justfile", "justfile", "package.json"):
        child = base / candidate
        if child.exists():
            targets.extend(parse_file(child))
    return targets


def render_help(targets):
    lines = ["Usage:", "  make <target>", ""]
    width = max((len(t["name"]) for t in targets), default=0)
    for target in targets:
        description = target.get("description", "").strip() or target.get("command", "")
        lines.append(f"  {target['name']:<{width}}  {description}")
    return "\n".join(lines).rstrip() + "\n"


def render_markdown_table(targets):
    lines = ["| Target | Description | Source |", "|---|---|---|"]
    for target in targets:
        desc = (target.get("description") or "").replace("|", "\\|")
        lines.append(f"| `{target['name']}` | {desc} | {target.get('source', '')} |")
    return "\n".join(lines) + "\n"

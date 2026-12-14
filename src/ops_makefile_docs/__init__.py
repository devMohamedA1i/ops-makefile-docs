"""Build-target documentation generation."""

from .core import (
    collect,
    parse_file,
    parse_justfile,
    parse_makefile,
    parse_npm_scripts,
    render_help,
    render_markdown_table,
)

__version__ = "0.1.0"
__all__ = [
    "collect",
    "parse_file",
    "parse_justfile",
    "parse_makefile",
    "parse_npm_scripts",
    "render_help",
    "render_markdown_table",
]

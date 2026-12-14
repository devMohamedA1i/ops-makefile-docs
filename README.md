# ops-makefile-docs

Parses Makefiles, Justfiles, and npm scripts into clean CLI help menus and README tables.
Built with Python for DevOps, observability, and release operations, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Build targets are tribal knowledge until someone reads the Makefile. This tool extracts every target with its `## description` into help text or a Markdown table.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Print aligned help:

```bash
ops-makefile-docs Makefile
```

3. Generate a README table:

```bash
ops-makefile-docs . --format markdown
```

## Architecture

Make targets parse from `name: ## description` lines (including undocumented targets), Justfile recipes from `name:`/`name args:` lines, and npm scripts from `package.json`. Rendering produces either an aligned help menu or a three-column Markdown table.

## Usage

```python
from ops_makefile_docs import parse_file, render_markdown_table

print(render_markdown_table(parse_file("Makefile")))
```

CLI flags: positional `paths` (files or directories), `--format {help,markdown,json}`, and `--output/-o`.

## License

Apache-2.0. See [LICENSE](LICENSE).

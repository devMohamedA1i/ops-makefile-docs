import json

from ops_makefile_docs import parse_file, parse_makefile, render_markdown_table
from ops_makefile_docs.cli import main

MAKEFILE = """.PHONY: build test
build: ## compile the project
\tcargo build
test: ## run tests
\tcargo test
lint:
\tcargo clippy
"""


def test_parse_makefile():
    targets = parse_makefile(MAKEFILE)
    names = [t["name"] for t in targets]
    assert names == ["build", "test", "lint"]
    assert targets[0]["description"] == "compile the project"
    assert targets[2]["description"] == ""


def test_npm_and_table(tmp_path):
    pkg = tmp_path / "package.json"
    pkg.write_text(json.dumps({"scripts": {"dev": "vite", "build": "tsc"}}))
    targets = parse_file(pkg)
    md = render_markdown_table(targets)
    assert "| `build` | tsc | package.json |" in md


def test_cli_help(tmp_path, capsys):
    makefile = tmp_path / "Makefile"
    makefile.write_text(MAKEFILE)
    assert main([str(makefile)]) == 0
    out = capsys.readouterr().out
    assert "compile the project" in out

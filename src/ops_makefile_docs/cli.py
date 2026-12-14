"""CLI for ops-makefile-docs."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import collect, parse_file, render_help, render_markdown_table


def build_parser():
    p = argparse.ArgumentParser(prog="ops-makefile-docs", description="Document build targets.")
    p.add_argument(
        "paths", nargs="+", type=Path, help="Makefile/Justfile/package.json files or a directory"
    )
    p.add_argument("--format", choices=["help", "markdown", "json"], default="help")
    p.add_argument("--output", "-o", type=Path, help="write output to a file instead of stdout")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        targets = []
        for raw in args.paths:
            if raw.is_dir():
                targets.extend(collect(raw))
            else:
                targets.extend(parse_file(raw))
        if args.format == "json":
            text = json.dumps(targets, indent=2)
        elif args.format == "markdown":
            text = render_markdown_table(targets)
        else:
            text = render_help(targets)
        if args.output:
            args.output.write_text(text, encoding="utf-8")
            print(f"wrote {len(targets)} targets to {args.output}")
        else:
            sys.stdout.write(text if text.endswith("\n") else text + "\n")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

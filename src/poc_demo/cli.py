"""Small CLI wrapper around the sample target."""

from __future__ import annotations

import argparse
import json

from .app import run_target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a deterministic starter query.")
    parser.add_argument("query", help="Query text, for example: status R-1001")
    parser.add_argument("--fault", default=None, help="Optional demo fault name")
    args = parser.parse_args(argv)

    output = run_target(args.query, fault=args.fault)
    print(
        json.dumps(
            {
                "answer": output.answer,
                "tools_called": list(output.tools_called),
                "run_id": output.run_id,
            },
            indent=2,
        )
    )
    return 0

#!/usr/bin/env python3
"""Valegro: public JSON interface to Totilas's exact controller snapshot."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

ENGINE = Path(__file__).with_name("engine")
sys.path.insert(0, str(ENGINE))

from totilas import ride  # noqa: E402


class InputError(ValueError):
    pass


def parse_instance(body: object) -> tuple[int, tuple[tuple[tuple[int, bool], ...], ...]]:
    if not isinstance(body, dict):
        raise InputError("input must be a JSON object")
    if set(body) != {"variables", "clauses"}:
        raise InputError("input keys must be exactly: variables, clauses")
    variables = body["variables"]
    clauses = body["clauses"]
    if not isinstance(variables, int) or isinstance(variables, bool) or variables < 0:
        raise InputError("variables must be a nonnegative integer")
    if not isinstance(clauses, list):
        raise InputError("clauses must be a list")
    parsed = []
    for clause_index, clause in enumerate(clauses):
        if not isinstance(clause, list):
            raise InputError(f"clause {clause_index} must be a list")
        literals = []
        for literal_index, literal in enumerate(clause):
            if not isinstance(literal, list) or len(literal) != 2:
                raise InputError(
                    f"literal {clause_index}:{literal_index} must be [variable, polarity]"
                )
            variable, polarity = literal
            if not isinstance(variable, int) or isinstance(variable, bool):
                raise InputError(f"literal {clause_index}:{literal_index} variable must be integer")
            if not isinstance(polarity, bool):
                raise InputError(f"literal {clause_index}:{literal_index} polarity must be boolean")
            if not 0 <= variable < variables:
                raise InputError(f"literal {clause_index}:{literal_index} variable out of range")
            literals.append((variable, polarity))
        parsed.append(tuple(literals))
    return variables, tuple(parsed)


def run_instance(body: object) -> dict:
    variables, formula = parse_instance(body)
    result = ride(variables, formula)
    return {
        "schema": 1,
        "controller": "Valegro",
        "status": result.status,
        "count": result.count,
        "verdict": result.verdict,
        "trace": [asdict(beat) for beat in result.trace],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("instance", help="JSON file, or - for stdin")
    parser.add_argument("--compact", action="store_true")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.instance == "-" else Path(args.instance).read_text()
        body = json.loads(text)
        output = run_instance(body)
    except (OSError, json.JSONDecodeError, InputError) as error:
        print(json.dumps({"schema": 1, "status": "INPUT_ERROR", "error": str(error)}), file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(output, separators=(",", ":") if args.compact else None, indent=None if args.compact else 2))


if __name__ == "__main__":
    main()

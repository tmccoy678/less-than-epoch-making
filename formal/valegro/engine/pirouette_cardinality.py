#!/usr/bin/env python3
"""Cardinal Pirouette for complete monotone clause families."""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path

from diamond_eyes_n import Clause, Formula
from passage_window import passage_window


def complete_positive_cnf(n: int, width: int) -> Formula:
    return tuple(
        tuple((variable, True) for variable in variables)
        for variables in itertools.combinations(range(n), width)
    )


def recognize_complete_positive(n: int, formula: Formula) -> int | None:
    if not formula:
        return 0
    widths = {len(clause) for clause in formula}
    if len(widths) != 1:
        return None
    width = next(iter(widths))
    if not 1 <= width <= n:
        return None
    observed: set[tuple[int, ...]] = set()
    for clause in formula:
        if len({variable for variable, _ in clause}) != width:
            return None
        if not all(polarity and 0 <= variable < n for variable, polarity in clause):
            return None
        scope = tuple(sorted(variable for variable, _ in clause))
        if scope in observed:
            return None
        observed.add(scope)
    # Every observed scope is a distinct valid width-k subset.  Equality with
    # the number of such subsets proves completeness without generating them.
    return width if len(observed) == math.comb(n, width) else None


def cardinal_count(n: int, formula: Formula) -> tuple[int, dict] | None:
    width = recognize_complete_positive(n, formula)
    if width is None:
        return None
    if width == 0:
        return 1 << n, {"width": 0, "maximum_false": n, "states": n + 1}
    maximum_false = width - 1
    count = sum(math.comb(n, falses) for falses in range(maximum_false + 1))
    return count, {"width": width, "maximum_false": maximum_false, "states": width + 1}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = []
    for n in range(1, args.max_n + 1):
        for width in range(1, n + 1):
            formula = complete_positive_cnf(n, width)
            result = cardinal_count(n, formula)
            assert result is not None
            count, receipt = result
            if n <= 12:
                expected, window = passage_window(n, formula)
                assert count == expected
                window_width = window["maximum_width"]
                window_entries = window["table_entries"]
            else:
                window_width = n - 1 if 1 < width < n else max(0, width - 1)
                window_entries = None
            records.append(
                {"variables": n, "clause_width": width, "clauses": len(formula),
                 "count": count, "cardinal_states": receipt["states"],
                 "window_width": window_width,
                 "window_table_entries": window_entries}
            )
    payload = {"records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print("n,width,clauses,count,cardinal_states,window_width,window_entries")
    for record in records:
        print(*(record[key] for key in ("variables", "clause_width", "clauses", "count",
                                       "cardinal_states", "window_width", "window_table_entries")), sep=",")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Uniform decider for full-width CNF and bounded exhaustive replay."""

from __future__ import annotations

import argparse
from collections.abc import Iterable

# A literal is (variable index, polarity); True denotes x and False denotes not-x.
Literal = tuple[int, bool]
Clause = tuple[Literal, ...]
Formula = tuple[Clause, ...]


def full_width_falsifier(n: int, clause: Clause) -> int | None:
    """Return the unique falsifying assignment, or None outside the promise."""
    if len(clause) != n:
        return None
    by_var: dict[int, bool] = {}
    for variable, polarity in clause:
        if not 0 <= variable < n or variable in by_var:
            return None
        by_var[variable] = polarity
    if len(by_var) != n:
        return None
    mask = 0
    for variable in range(n):
        # x is false at 0; not-x is false at 1.
        if not by_var[variable]:
            mask |= 1 << variable
    return mask


def diamond_eyes_n(n: int, formula: Formula) -> bool | None:
    """Return satisfiability on the full-width promise; None rejects the promise."""
    excluded: set[int] = set()
    for clause in formula:
        mask = full_width_falsifier(n, clause)
        if mask is None:
            return None
        excluded.add(mask)
    return len(excluded) < (1 << n)


def clause_for_falsifier(n: int, mask: int) -> Clause:
    return tuple((variable, not bool(mask & (1 << variable))) for variable in range(n))


def eval_clause(clause: Clause, assignment: int) -> bool:
    return any(bool(assignment & (1 << variable)) == polarity for variable, polarity in clause)


def brute_sat(n: int, formula: Formula) -> bool:
    return any(
        all(eval_clause(clause, assignment) for clause in formula)
        for assignment in range(1 << n)
    )


def formulas(n: int) -> Iterable[Formula]:
    clauses = tuple(clause_for_falsifier(n, mask) for mask in range(1 << n))
    for selected in range(1 << len(clauses)):
        yield tuple(clause for index, clause in enumerate(clauses) if selected & (1 << index))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=4)
    args = parser.parse_args()
    if not 0 <= args.max_n <= 4:
        raise SystemExit("exhaustive replay supports --max-n from 0 through 4")

    print("n,formulas,sat,unsat")
    for n in range(args.max_n + 1):
        total = sat = unsat = 0
        for formula in formulas(n):
            observed = diamond_eyes_n(n, formula)
            expected = brute_sat(n, formula)
            assert observed is expected
            total += 1
            sat += int(expected)
            unsat += int(not expected)
        print(f"{n},{total},{sat},{unsat}")


if __name__ == "__main__":
    main()

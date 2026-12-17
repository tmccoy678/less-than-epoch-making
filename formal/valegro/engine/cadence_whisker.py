#!/usr/bin/env python3
"""Cadence whisker: unit propagation, free shells, and XOR residual recognition."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

from diamond_eyes_n import Clause, Formula
from passage_window import passage_window


def simplify(formula: Formula) -> tuple[bool, dict[int, bool], Formula]:
    clauses = [set(clause) for clause in formula]
    assignment: dict[int, bool] = {}
    changed = True
    while changed:
        changed = False
        residual: list[set[tuple[int, bool]]] = []
        for clause in clauses:
            if any(variable in assignment and assignment[variable] == polarity for variable, polarity in clause):
                continue
            body = {(variable, polarity) for variable, polarity in clause if variable not in assignment}
            if not body:
                return True, assignment, ()
            if any((variable, not polarity) in body for variable, polarity in body):
                continue
            residual.append(body)
        clauses = residual
        for clause in clauses:
            if len(clause) != 1:
                continue
            variable, polarity = next(iter(clause))
            if variable in assignment and assignment[variable] != polarity:
                return True, assignment, ()
            if variable not in assignment:
                assignment[variable] = polarity
                changed = True
    normalized = tuple(tuple(sorted(clause)) for clause in clauses)
    return False, assignment, normalized


def xor_residual(residual: Formula) -> tuple[list[tuple[int, int]], set[int]] | None:
    """Recognize paired binary clauses encoding x xor y = b."""
    clauses = {frozenset(clause) for clause in residual}
    consumed: set[frozenset[tuple[int, bool]]] = set()
    equations: list[tuple[int, int]] = []
    variables: set[int] = set()
    for clause in sorted(clauses, key=lambda item: sorted(item)):
        if clause in consumed:
            continue
        if len(clause) != 2:
            return None
        literals = sorted(clause)
        (left, lp), (right, rp) = literals
        if left == right:
            return None
        if lp == rp:
            partner = frozenset(((left, not lp), (right, not rp)))
            rhs = int(not lp)  # (++/--) encode xor=1; canonical pair starts with ++.
            # Both equal-polarity clauses together encode xor=1 regardless of iteration side.
            rhs = 1
        else:
            partner = frozenset(((left, not lp), (right, not rp)))
            rhs = 0
        if partner not in clauses:
            return None
        consumed.update((clause, partner))
        equations.append(((1 << left) | (1 << right), rhs))
        variables.update((left, right))
    return equations, variables


def gauss_count(variables: set[int], equations: list[tuple[int, int]]) -> tuple[int, bool]:
    ordered = sorted(variables)
    rename = {variable: index for index, variable in enumerate(ordered)}
    rows = []
    for mask, rhs in equations:
        local = sum(1 << rename[variable] for variable in ordered if mask & (1 << variable))
        rows.append([local, rhs])
    rank = 0
    for column in range(len(ordered)):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][0] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for row in range(len(rows)):
            if row != rank and rows[row][0] & (1 << column):
                rows[row][0] ^= rows[rank][0]
                rows[row][1] ^= rows[rank][1]
        rank += 1
    inconsistent = any(mask == 0 and rhs for mask, rhs in rows)
    return (0 if inconsistent else 1 << (len(ordered) - rank)), inconsistent


def whisker_solve(n: int, formula: Formula) -> tuple[int | None, dict]:
    conflict, fixed, residual = simplify(formula)
    if conflict:
        return 0, {"stage": "unit-conflict", "fixed": len(fixed), "residual": 0}
    live_variables = {variable for clause in residual for variable, _ in clause}
    absent = n - len(fixed) - len(live_variables)
    if not residual:
        return 1 << absent, {"stage": "free-shell", "fixed": len(fixed), "free": absent}
    xor = xor_residual(residual)
    if xor is not None:
        equations, variables = xor
        count, inconsistent = gauss_count(variables, equations)
        return count * (1 << absent), {
            "stage": "xor-pirouette", "fixed": len(fixed), "free": absent,
            "equations": len(equations), "inconsistent": inconsistent,
        }
    return None, {"stage": "unresolved", "fixed": len(fixed), "residual": len(residual)}


def old_seed22_body(rng: random.Random, n: int = 8, clauses: int = 16) -> Formula:
    body: list[Clause] = [((variable, True), (variable + 1, True)) for variable in range(n - 1)]
    for _ in range(clauses):
        width = rng.randrange(1, min(3, n) + 1)
        scope = rng.sample(range(n), width)
        body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in scope))
    return tuple(body)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    for _ in range(5):
        rng.getrandbits(1)
    records = []
    for index in range(64):
        formula = old_seed22_body(rng)
        observed, receipt = whisker_solve(8, formula)
        expected, _ = passage_window(8, formula)
        if observed is not None:
            assert observed == expected
        records.append(
            {"index": index, "expected_count": expected, "observed_count": observed, **receipt}
        )
    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    summary: dict[str, int] = {}
    for record in records:
        summary[record["stage"]] = summary.get(record["stage"], 0) + 1
    print(json.dumps(summary, indent=2, sort_keys=True))
    print("resolved", sum(record["observed_count"] is not None for record in records), "of", len(records))


if __name__ == "__main__":
    main()

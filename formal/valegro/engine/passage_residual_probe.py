#!/usr/bin/env python3
"""Exact residual-function widths for Passage variable orders on small CNFs."""

from __future__ import annotations

import argparse
import json
import random
from collections.abc import Iterable
from pathlib import Path

Literal = tuple[int, bool]
Clause = tuple[Literal, ...]
Formula = tuple[Clause, ...]


def eval_formula(formula: Formula, assignment: int) -> bool:
    return all(
        any(bool(assignment & (1 << variable)) == polarity for variable, polarity in clause)
        for clause in formula
    )


def residual_signature(
    formula: Formula, n: int, prefix_order: tuple[int, ...], prefix_bits: int
) -> int:
    remaining = tuple(variable for variable in range(n) if variable not in prefix_order)
    fixed = sum(
        (1 << variable)
        for index, variable in enumerate(prefix_order)
        if prefix_bits & (1 << index)
    )
    signature = 0
    for suffix_bits in range(1 << len(remaining)):
        assignment = fixed
        for index, variable in enumerate(remaining):
            if suffix_bits & (1 << index):
                assignment |= 1 << variable
        if eval_formula(formula, assignment):
            signature |= 1 << suffix_bits
    return signature


def widths(formula: Formula, n: int, order: tuple[int, ...]) -> list[int]:
    assert sorted(order) == list(range(n))
    answer: list[int] = []
    for cut in range(n + 1):
        prefix = order[:cut]
        signatures = {
            residual_signature(formula, n, prefix, assignment)
            for assignment in range(1 << cut)
        }
        answer.append(len(signatures))
    return answer


def equality_formula(pairs: int) -> Formula:
    clauses: list[Clause] = []
    for index in range(pairs):
        left = index
        right = pairs + index
        clauses.extend((((left, False), (right, True)), ((left, True), (right, False))))
    return tuple(clauses)


def full_width_all(n: int) -> Formula:
    return tuple(
        tuple((variable, not bool(mask & (1 << variable))) for variable in range(n))
        for mask in range(1 << n)
    )


def pigeonhole(pigeons: int, holes: int) -> tuple[Formula, int]:
    def variable(pigeon: int, hole: int) -> int:
        return pigeon * holes + hole

    clauses: list[Clause] = []
    for pigeon in range(pigeons):
        clauses.append(tuple((variable(pigeon, hole), True) for hole in range(holes)))
    for pigeon in range(pigeons):
        for h1 in range(holes):
            for h2 in range(h1 + 1, holes):
                clauses.append(((variable(pigeon, h1), False), (variable(pigeon, h2), False)))
    for hole in range(holes):
        for p1 in range(pigeons):
            for p2 in range(p1 + 1, pigeons):
                clauses.append(((variable(p1, hole), False), (variable(p2, hole), False)))
    return tuple(clauses), pigeons * holes


def random_3cnf(rng: random.Random, n: int, clauses: int) -> Formula:
    body: list[Clause] = []
    for _ in range(clauses):
        variables = rng.sample(range(n), min(3, n))
        body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in variables))
    return tuple(body)


def interleaved_equality_order(pairs: int) -> tuple[int, ...]:
    return tuple(value for index in range(pairs) for value in (index, pairs + index))


def greedy_order(formula: Formula, n: int) -> tuple[int, ...]:
    """Choose the next variable minimizing the exact next-cut residual width."""
    prefix: tuple[int, ...] = ()
    while len(prefix) < n:
        candidates = [variable for variable in range(n) if variable not in prefix]
        prefix += (
            min(
                candidates,
                key=lambda variable: len(
                    {
                        residual_signature(formula, n, prefix + (variable,), assignment)
                        for assignment in range(1 << (len(prefix) + 1))
                    }
                ),
            ),
        )
    return prefix


def record(name: str, formula: Formula, n: int, orders: dict[str, tuple[int, ...]]) -> dict:
    reports = {}
    for order_name, order in orders.items():
        body = widths(formula, n, order)
        reports[order_name] = {"order": order, "widths": body, "maximum": max(body)}
    return {"name": name, "variables": n, "clauses": len(formula), "orders": reports}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--seed", type=int, default=22)
    args = parser.parse_args()
    rng = random.Random(args.seed)

    results: list[dict] = []
    for pairs in range(1, 7):
        formula = equality_formula(pairs)
        n = 2 * pairs
        results.append(
            record(
                f"equality-{pairs}",
                formula,
                n,
                {
                    "separated": tuple(range(n)),
                    "interleaved": interleaved_equality_order(pairs),
                    "greedy": greedy_order(formula, n),
                },
            )
        )

    for n in range(1, 5):
        formula = full_width_all(n)
        results.append(record(f"diamond-all-{n}", formula, n, {"natural": tuple(range(n))}))

    for holes in range(1, 4):
        formula, n = pigeonhole(holes + 1, holes)
        results.append(
            record(
                f"pigeonhole-{holes + 1}-{holes}",
                formula,
                n,
                {"natural": tuple(range(n)), "greedy": greedy_order(formula, n)},
            )
        )

    for index in range(8):
        n = 8
        formula = random_3cnf(rng, n, 24)
        results.append(
            record(
                f"random-3cnf-{index}",
                formula,
                n,
                {"natural": tuple(range(n)), "greedy": greedy_order(formula, n)},
            )
        )

    payload = {"seed": args.seed, "results": results}
    encoded = json.dumps(payload, indent=2)
    if args.output:
        args.output.write_text(encoded + "\n")
    print("name,order,max,widths")
    for result in results:
        for name, report in result["orders"].items():
            print(f'{result["name"]},{name},{report["maximum"]},{report["widths"]}')


if __name__ == "__main__":
    main()

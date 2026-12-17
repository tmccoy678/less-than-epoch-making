#!/usr/bin/env python3
"""Structured width gates for Passage Window."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from diamond_eyes_n import Clause, Formula
from passage_residual_probe import equality_formula, interleaved_equality_order
from passage_window import passage_window


def parity_cnf(variables: tuple[int, ...], parity: bool) -> Formula:
    """CNF forbidding exactly the assignments of the opposite parity."""
    clauses: list[Clause] = []
    for local in range(1 << len(variables)):
        if bool(local.bit_count() & 1) == parity:
            continue
        clauses.append(
            tuple(
                (variable, not bool(local & (1 << index)))
                for index, variable in enumerate(variables)
            )
        )
    return tuple(clauses)


def cycle_tseitin(vertices: int, odd_charge: bool) -> tuple[int, Formula]:
    """Degree-two Tseitin body on a cycle; odd total charge is UNSAT."""
    clauses: list[Clause] = []
    for vertex in range(vertices):
        incident = ((vertex - 1) % vertices, vertex)
        charge = bool(vertex == 0 and odd_charge)
        clauses.extend(parity_cnf(incident, charge))
    return vertices, tuple(clauses)


def complete_graph_tseitin(vertices: int, odd_charge: bool) -> tuple[int, Formula]:
    edges: list[tuple[int, int]] = []
    for left in range(vertices):
        for right in range(left + 1, vertices):
            edges.append((left, right))
    by_vertex = {vertex: [] for vertex in range(vertices)}
    for index, (left, right) in enumerate(edges):
        by_vertex[left].append(index)
        by_vertex[right].append(index)
    clauses: list[Clause] = []
    for vertex in range(vertices):
        charge = bool(vertex == 0 and odd_charge)
        clauses.extend(parity_cnf(tuple(by_vertex[vertex]), charge))
    return len(edges), tuple(clauses)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = []

    for pairs in range(1, 9):
        formula = equality_formula(pairs)
        n = 2 * pairs
        for name, order in (
            ("separated", tuple(range(n))),
            ("interleaved", interleaved_equality_order(pairs)),
            ("min-fill", None),
        ):
            count, receipt = passage_window(n, formula, order)
            assert count == 1 << pairs
            records.append({"family": f"equality-{pairs}", "order_kind": name, **receipt})

    for vertices in range(3, 13):
        for odd in (False, True):
            n, formula = cycle_tseitin(vertices, odd)
            count, receipt = passage_window(n, formula)
            assert (count == 0) is odd
            records.append(
                {"family": f"cycle-tseitin-{vertices}-{'odd' if odd else 'even'}", "order_kind": "min-fill", **receipt}
            )

    for vertices in range(3, 8):
        for odd in (False, True):
            n, formula = complete_graph_tseitin(vertices, odd)
            count, receipt = passage_window(n, formula)
            assert (count == 0) is odd
            records.append(
                {"family": f"complete-tseitin-{vertices}-{'odd' if odd else 'even'}", "order_kind": "min-fill", **receipt}
            )

    payload = {"records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print("family,order_kind,maximum_width,table_entries")
    for record in records:
        print(record["family"], record["order_kind"], record["maximum_width"], record["table_entries"], sep=",")


if __name__ == "__main__":
    main()

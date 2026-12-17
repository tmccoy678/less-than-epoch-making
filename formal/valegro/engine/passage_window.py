#!/usr/bin/env python3
"""Passage Window: exact CNF model counting by dynamic factor contraction."""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import dataclass
from pathlib import Path

from diamond_eyes_n import Clause, Formula, brute_sat, eval_clause


@dataclass(frozen=True)
class Factor:
    scope: tuple[int, ...]
    table: tuple[int, ...]

    def value(self, assignment: int) -> int:
        index = 0
        for position, variable in enumerate(self.scope):
            if assignment & (1 << variable):
                index |= 1 << position
        return self.table[index]


def clause_factor(clause: Clause) -> Factor:
    scope = tuple(sorted({variable for variable, _ in clause}))
    table = []
    for local in range(1 << len(scope)):
        assignment = sum(
            (1 << variable)
            for position, variable in enumerate(scope)
            if local & (1 << position)
        )
        table.append(int(eval_clause(clause, assignment)))
    return Factor(scope, tuple(table))


def multiply(factors: list[Factor]) -> Factor:
    if not factors:
        return Factor((), (1,))
    scope = tuple(sorted({variable for factor in factors for variable in factor.scope}))
    table = []
    for local in range(1 << len(scope)):
        assignment = sum(
            (1 << variable)
            for position, variable in enumerate(scope)
            if local & (1 << position)
        )
        value = 1
        for factor in factors:
            value *= factor.value(assignment)
        table.append(value)
    return Factor(scope, tuple(table))


def sum_out(factor: Factor, variable: int) -> Factor:
    assert variable in factor.scope
    scope = tuple(item for item in factor.scope if item != variable)
    table = []
    for local in range(1 << len(scope)):
        base = sum(
            (1 << item)
            for position, item in enumerate(scope)
            if local & (1 << position)
        )
        table.append(factor.value(base) + factor.value(base | (1 << variable)))
    return Factor(scope, tuple(table))


def interaction_graph(factors: list[Factor], remaining: set[int]) -> dict[int, set[int]]:
    graph = {variable: set() for variable in remaining}
    for factor in factors:
        live = [variable for variable in factor.scope if variable in remaining]
        for left in live:
            graph[left].update(right for right in live if right != left)
    return graph


def min_fill_variable(factors: list[Factor], remaining: set[int]) -> int:
    graph = interaction_graph(factors, remaining)

    def key(variable: int) -> tuple[int, int, int]:
        neighbors = sorted(graph[variable])
        missing = sum(
            right not in graph[left]
            for index, left in enumerate(neighbors)
            for right in neighbors[index + 1 :]
        )
        return missing, len(neighbors), variable

    return min(remaining, key=key)


def passage_window(
    n: int, formula: Formula, forced_order: tuple[int, ...] | None = None
) -> tuple[int, dict]:
    factors = [clause_factor(clause) for clause in formula]
    # Explicitly retain variables absent from every clause: they contribute a factor two.
    remaining = set(range(n))
    order: list[int] = []
    widths: list[int] = []
    table_entries = sum(len(factor.table) for factor in factors)

    forced = list(forced_order) if forced_order is not None else []
    if forced_order is not None and sorted(forced_order) != list(range(n)):
        raise ValueError("forced_order must be a permutation of range(n)")

    while remaining:
        variable = forced[len(order)] if forced_order is not None else min_fill_variable(factors, remaining)
        order.append(variable)
        chosen = [factor for factor in factors if variable in factor.scope]
        factors = [factor for factor in factors if variable not in factor.scope]
        if chosen:
            joined = multiply(chosen)
            widths.append(len(joined.scope) - 1)
            reduced = sum_out(joined, variable)
            table_entries += len(joined.table) + len(reduced.table)
            factors.append(reduced)
        else:
            widths.append(0)
            factors.append(Factor((), (2,)))
        remaining.remove(variable)

    final = multiply(factors)
    assert final.scope == ()
    return final.table[0], {
        "order": order,
        "widths": widths,
        "maximum_width": max(widths, default=0),
        "table_entries": table_entries + len(final.table),
    }


def random_formula(rng: random.Random, n: int, clauses: int) -> Formula:
    body: list[Clause] = []
    for _ in range(clauses):
        width = rng.randrange(0, min(3, n) + 1)
        variables = rng.sample(range(n), width)
        body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in variables))
    return tuple(body)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--trials", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    records = []
    for n in range(args.max_n + 1):
        maximum_width = maximum_entries = 0
        for _ in range(args.trials):
            formula = random_formula(rng, n, rng.randrange(0, 3 * n + 4))
            count, receipt = passage_window(n, formula)
            expected = sum(
                all(eval_clause(clause, assignment) for clause in formula)
                for assignment in range(1 << n)
            )
            assert count == expected
            assert (count != 0) is brute_sat(n, formula)
            maximum_width = max(maximum_width, receipt["maximum_width"])
            maximum_entries = max(maximum_entries, receipt["table_entries"])
        records.append(
            {
                "variables": n,
                "trials": args.trials,
                "maximum_width": maximum_width,
                "maximum_table_entries": maximum_entries,
            }
        )
    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    for record in records:
        print(
            record["variables"],
            record["trials"],
            record["maximum_width"],
            record["maximum_table_entries"],
        )


if __name__ == "__main__":
    main()

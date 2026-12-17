#!/usr/bin/env python3
"""Cadence Helix Tree: exact residual counting under a polynomial state budget."""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path

from cadence_whisker import simplify
from diamond_eyes_n import Clause, Formula, eval_clause
from passage_dispatch import variable_components


class StateBudgetExceeded(Exception):
    pass


def encoded_size(n: int, formula: Formula) -> int:
    return 1 + n + len(formula) + sum(1 + len(clause) for clause in formula)


@dataclass
class TreeReceipt:
    state_budget: int
    distinct_states: int = 0
    cache_hits: int = 0
    branches: int = 0
    component_splits: int = 0
    maximum_depth: int = 0


def normalize_live(formula: Formula) -> tuple[int, Formula]:
    """Express one residual relative to its sorted live-variable frame."""
    live = sorted({variable for clause in formula for variable, _ in clause})
    rename = {variable: index for index, variable in enumerate(live)}
    body = tuple(
        sorted(
            tuple(sorted((rename[variable], polarity) for variable, polarity in clause))
            for clause in formula
        )
    )
    return len(live), body


def component_bodies(n: int, formula: Formula) -> list[tuple[int, Formula]]:
    components, constants = variable_components(n, formula)
    assert not constants
    owner = {
        variable: index
        for index, component in enumerate(components)
        for variable in component
    }
    clauses: list[list[Clause]] = [[] for _ in components]
    for clause in formula:
        indexes = {owner[variable] for variable, _ in clause}
        assert len(indexes) == 1
        clauses[next(iter(indexes))].append(clause)
    result = []
    for index, component in enumerate(components):
        if not clauses[index]:
            continue
        rename = {variable: local for local, variable in enumerate(component)}
        local = tuple(
            tuple((rename[variable], polarity) for variable, polarity in clause)
            for clause in clauses[index]
        )
        result.append(normalize_live(local))
    return result


def helix_tree_count(
    n: int, formula: Formula, state_budget: int | None = None
) -> tuple[int | None, TreeReceipt]:
    """Return an exact count inside the state budget, or None for OPEN."""
    budget = encoded_size(n, formula) ** 2 if state_budget is None else state_budget
    receipt = TreeReceipt(state_budget=budget)
    memo: dict[tuple[int, Formula], int] = {}

    def enter(current_n: int, current: Formula, depth: int) -> int:
        conflict, fixed, residual = simplify(current)
        if conflict:
            return 0
        live_n, body = normalize_live(residual)
        absent = current_n - len(fixed) - live_n
        assert absent >= 0
        return (1 << absent) * solve(live_n, body, depth)

    def solve(current_n: int, body: Formula, depth: int) -> int:
        receipt.maximum_depth = max(receipt.maximum_depth, depth)
        if not body:
            return 1 << current_n
        key = (current_n, body)
        if key in memo:
            receipt.cache_hits += 1
            return memo[key]
        if receipt.distinct_states >= receipt.state_budget:
            raise StateBudgetExceeded
        receipt.distinct_states += 1

        components = component_bodies(current_n, body)
        if len(components) > 1:
            receipt.component_splits += 1
            value = 1
            for component_n, component in components:
                value *= solve(component_n, component, depth + 1)
            memo[key] = value
            return value

        occurrences = {variable: 0 for variable in range(current_n)}
        for clause in body:
            for variable, _ in clause:
                occurrences[variable] += 1
        root = min(occurrences, key=lambda variable: (-occurrences[variable], variable))
        receipt.branches += 1
        false_child = body + (((root, False),),)
        true_child = body + (((root, True),),)
        value = enter(current_n, false_child, depth + 1) + enter(
            current_n, true_child, depth + 1
        )
        memo[key] = value
        return value

    try:
        return enter(n, formula, 0), receipt
    except StateBudgetExceeded:
        return None, receipt


def random_formula(rng: random.Random, n: int, clauses: int) -> Formula:
    body: list[Clause] = []
    for _ in range(clauses):
        width = rng.randrange(0, min(3, n) + 1)
        scope = rng.sample(range(n), width)
        body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in scope))
    return tuple(body)


def brute_count(n: int, formula: Formula) -> int:
    return sum(
        all(eval_clause(clause, assignment) for clause in formula)
        for assignment in range(1 << n)
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--trials", type=int, default=250)
    parser.add_argument("--seed", type=int, default=31018)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    records = []
    for n in range(args.max_n + 1):
        for trial in range(args.trials):
            formula = random_formula(rng, n, rng.randrange(0, 3 * n + 4))
            observed, receipt = helix_tree_count(n, formula)
            expected = brute_count(n, formula)
            assert observed == expected
            records.append(
                {"n": n, "trial": trial, "clauses": len(formula), "count": observed,
                 **asdict(receipt)}
            )
    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "checked": len(records),
        "open": sum(record["count"] is None for record in records),
        "maximum_distinct_states": max(record["distinct_states"] for record in records),
        "maximum_depth": max(record["maximum_depth"] for record in records),
    }, indent=2))


if __name__ == "__main__":
    main()

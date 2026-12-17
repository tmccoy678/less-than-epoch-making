#!/usr/bin/env python3
"""Passage dispatcher for exact frame selection on disjoint CNF components."""

from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict, deque
from pathlib import Path

from diamond_eyes_n import Clause, Formula
from passage_window import passage_window
from pirouette_cardinality import cardinal_count, complete_positive_cnf
from pirouette_window import extract_parity_blocks, pirouette_window
from passage_width_families import parity_cnf


def variable_components(n: int, formula: Formula) -> tuple[list[tuple[int, ...]], list[Clause]]:
    graph = {variable: set() for variable in range(n)}
    constant_clauses: list[Clause] = []
    for clause in formula:
        scope = sorted({variable for variable, _ in clause})
        if not scope:
            constant_clauses.append(clause)
            continue
        for left in scope:
            graph[left].update(right for right in scope if right != left)
    components: list[tuple[int, ...]] = []
    unseen = set(range(n))
    while unseen:
        root = min(unseen)
        queue = deque([root])
        unseen.remove(root)
        body = []
        while queue:
            current = queue.popleft()
            body.append(current)
            for neighbor in sorted(graph[current]):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
        components.append(tuple(sorted(body)))
    return components, constant_clauses


def remap_component(component: tuple[int, ...], clauses: list[Clause]) -> Formula:
    rename = {variable: index for index, variable in enumerate(component)}
    return tuple(
        tuple((rename[variable], polarity) for variable, polarity in clause)
        for clause in clauses
    )


def dispatch_component(n: int, formula: Formula) -> tuple[int, dict]:
    # The dispatcher is admitted by the sum of its component Window costs.
    # Execute exactly that declared frame; other Pirouettes remain top-level
    # candidates with their own independently checked cost envelopes.
    count, receipt = passage_window(n, formula)
    return count, {"frame": "window", **receipt}


def passage_dispatch(n: int, formula: Formula) -> tuple[int, dict]:
    components, constants = variable_components(n, formula)
    # An empty clause is false; a tautological or duplicate literal-free clause
    # does not arise in the generator below, so every empty clause kills the body.
    if constants:
        return 0, {"components": [], "constant_false_clauses": len(constants)}

    clauses_by_component: dict[int, list[Clause]] = defaultdict(list)
    owner = {
        variable: index
        for index, component in enumerate(components)
        for variable in component
    }
    for clause in formula:
        scopes = {owner[variable] for variable, _ in clause}
        assert len(scopes) == 1
        clauses_by_component[next(iter(scopes))].append(clause)

    total = 1
    receipts = []
    for index, component in enumerate(components):
        local = remap_component(component, clauses_by_component[index])
        count, receipt = dispatch_component(len(component), local)
        total *= count
        receipts.append(
            {"variables": component, "clauses": len(local), "count": count, **receipt}
        )
    return total, {"components": receipts, "constant_false_clauses": 0}


def offset_formula(formula: Formula, offset: int) -> Formula:
    return tuple(
        tuple((variable + offset, polarity) for variable, polarity in clause)
        for clause in formula
    )


def random_component_formula(rng: random.Random, n: int, kind: str) -> Formula:
    if n == 0:
        return ()
    if kind == "cardinal":
        return complete_positive_cnf(n, rng.randrange(1, n + 1))
    if kind == "parity":
        width = rng.randrange(1, min(5, n) + 1)
        scope = tuple(sorted(rng.sample(range(n), width)))
        body = list(parity_cnf(scope, bool(rng.getrandbits(1))))
        # Keep the component connected by adding ordinary clauses touching all variables.
        for variable in range(n):
            body.append(((variable, bool(rng.getrandbits(1))), (scope[0], True)))
        return tuple(body)
    body: list[Clause] = []
    for _ in range(rng.randrange(1, 2 * n + 3)):
        width = rng.randrange(1, min(3, n) + 1)
        variables = rng.sample(range(n), width)
        body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in variables))
    # One spanning chain guarantees a single component.
    for variable in range(n - 1):
        body.append(((variable, True), (variable + 1, True)))
    return tuple(body)


def random_disjoint_formula(rng: random.Random, n: int) -> Formula:
    if n == 0:
        return ()
    cuts = sorted(rng.sample(range(1, n), rng.randrange(0, min(4, n - 1) + 1)))
    bounds = [0, *cuts, n]
    formula: list[Clause] = []
    for left, right in zip(bounds, bounds[1:]):
        kind = rng.choice(("cardinal", "parity", "window"))
        local = random_component_formula(rng, right - left, kind)
        formula.extend(offset_formula(local, left))
    rng.shuffle(formula)
    return tuple(formula)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=14)
    parser.add_argument("--trials", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    records = []
    frame_totals: dict[str, int] = defaultdict(int)
    for n in range(args.max_n + 1):
        maximum_components = 0
        for _ in range(args.trials):
            formula = random_disjoint_formula(rng, n)
            count, receipt = passage_dispatch(n, formula)
            expected, _ = passage_window(n, formula)
            assert count == expected
            maximum_components = max(maximum_components, len(receipt["components"]))
            for component in receipt["components"]:
                frame_totals[component["frame"]] += 1
        records.append(
            {"variables": n, "trials": args.trials, "maximum_components": maximum_components}
        )
    payload = {"seed": args.seed, "records": records, "frame_totals": frame_totals}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

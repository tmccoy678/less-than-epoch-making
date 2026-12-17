#!/usr/bin/env python3
"""Standalone exact replay of Totilas's twelve Helix-tree holdouts."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path

Literal = tuple[int, bool]
Clause = tuple[Literal, ...]
Formula = tuple[Clause, ...]


class StateBudgetExceeded(Exception):
    pass


@dataclass
class Receipt:
    budget: int
    states: int = 0
    cache_hits: int = 0
    branches: int = 0
    component_splits: int = 0
    depth: int = 0


def encoded_size(n: int, formula: Formula) -> int:
    return 1 + n + len(formula) + sum(1 + len(clause) for clause in formula)


def simplify(formula: Formula) -> tuple[bool, dict[int, bool], Formula]:
    clauses = [set(clause) for clause in formula]
    assignment: dict[int, bool] = {}
    changed = True
    while changed:
        changed = False
        residual: list[set[Literal]] = []
        for clause in clauses:
            if any(assignment.get(variable) == polarity for variable, polarity in clause):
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
    return False, assignment, tuple(tuple(sorted(clause)) for clause in clauses)


def normalize(formula: Formula) -> tuple[int, Formula]:
    live = sorted({variable for clause in formula for variable, _ in clause})
    rename = {variable: index for index, variable in enumerate(live)}
    body = tuple(sorted(
        tuple(sorted((rename[variable], polarity) for variable, polarity in clause))
        for clause in formula
    ))
    return len(live), body


def components(n: int, formula: Formula) -> list[tuple[int, Formula]]:
    graph = {variable: set() for variable in range(n)}
    for clause in formula:
        scope = {variable for variable, _ in clause}
        for left in scope:
            graph[left].update(scope - {left})
    bodies: list[tuple[int, ...]] = []
    unseen = set(range(n))
    while unseen:
        stack = [min(unseen)]
        unseen.remove(stack[0])
        body: list[int] = []
        while stack:
            current = stack.pop()
            body.append(current)
            for neighbor in sorted(graph[current]):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        bodies.append(tuple(sorted(body)))
    owner = {variable: index for index, body in enumerate(bodies) for variable in body}
    clauses: list[list[Clause]] = [[] for _ in bodies]
    for clause in formula:
        indexes = {owner[variable] for variable, _ in clause}
        assert len(indexes) == 1
        clauses[next(iter(indexes))].append(clause)
    result = []
    for index, body in enumerate(bodies):
        if not clauses[index]:
            continue
        rename = {variable: local for local, variable in enumerate(body)}
        local = tuple(
            tuple((rename[variable], polarity) for variable, polarity in clause)
            for clause in clauses[index]
        )
        result.append(normalize(local))
    return result


def structural_width(n: int, formula: Formula) -> int:
    scopes = [{variable for variable, _ in clause} for clause in formula]
    remaining = set(range(n))
    widths = []
    while remaining:
        graph = {variable: set() for variable in remaining}
        for scope in scopes:
            live = scope & remaining
            for left in live:
                graph[left].update(live - {left})
        def key(variable: int) -> tuple[int, int, int]:
            neighbors = sorted(graph[variable])
            missing = sum(
                right not in graph[left]
                for index, left in enumerate(neighbors)
                for right in neighbors[index + 1 :]
            )
            return missing, len(neighbors), variable
        variable = min(remaining, key=key)
        joined = set().union(*(scope for scope in scopes if variable in scope))
        widths.append(max(0, len(joined) - 1))
        scopes = [scope for scope in scopes if variable not in scope]
        if joined:
            scopes.append(joined - {variable})
        remaining.remove(variable)
    return max(widths, default=0)


def count_tree(n: int, formula: Formula) -> tuple[int | None, Receipt]:
    receipt = Receipt(encoded_size(n, formula) ** 2)
    memo: dict[tuple[int, Formula], int] = {}

    def enter(current_n: int, current: Formula, depth: int) -> int:
        conflict, fixed, residual = simplify(current)
        if conflict:
            return 0
        live_n, body = normalize(residual)
        absent = current_n - len(fixed) - live_n
        assert absent >= 0
        return (1 << absent) * solve(live_n, body, depth)

    def solve(current_n: int, body: Formula, depth: int) -> int:
        receipt.depth = max(receipt.depth, depth)
        if not body:
            return 1 << current_n
        key = current_n, body
        if key in memo:
            receipt.cache_hits += 1
            return memo[key]
        if receipt.states >= receipt.budget:
            raise StateBudgetExceeded
        receipt.states += 1
        pieces = components(current_n, body)
        if len(pieces) > 1:
            receipt.component_splits += 1
            value = 1
            for piece_n, piece in pieces:
                value *= solve(piece_n, piece, depth + 1)
            memo[key] = value
            return value
        occurrences = {variable: 0 for variable in range(current_n)}
        for clause in body:
            for variable, _ in clause:
                occurrences[variable] += 1
        root = min(occurrences, key=lambda variable: (-occurrences[variable], variable))
        receipt.branches += 1
        value = enter(current_n, body + (((root, False),),), depth + 1)
        value += enter(current_n, body + (((root, True),),), depth + 1)
        memo[key] = value
        return value

    try:
        return enter(n, formula, 0), receipt
    except StateBudgetExceeded:
        return None, receipt


def variable_mask(n: int, variable: int) -> int:
    total = 1 << n
    half = 1 << variable
    period = half << 1
    base = ((1 << half) - 1) << half
    repeats = total // period
    return base * (((1 << (repeats * period)) - 1) // ((1 << period) - 1))


def whole_cube_count(n: int, formula: Formula) -> int:
    bits = 1 << n
    full = (1 << bits) - 1
    masks = [variable_mask(n, variable) for variable in range(n)]
    surviving = full
    for clause in formula:
        clause_mask = 0
        for variable, polarity in clause:
            mask = masks[variable]
            clause_mask |= mask if polarity else full ^ mask
        surviving &= clause_mask
    return surviving.bit_count()


def digest(formula: Formula) -> str:
    encoded = json.dumps(formula, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def frozen_holdouts() -> list[tuple[str, int, Formula]]:
    rng = random.Random(22 ^ 0x22)
    bodies = []
    while len(bodies) < 12:
        n = rng.randrange(18, 25)
        planted = rng.randrange(1 << n)
        body: list[Clause] = []
        for variable in range(n - 1):
            clause = [(variable, bool(rng.getrandbits(1))),
                      (variable + 1, bool(rng.getrandbits(1)))]
            if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
                item, _ = clause[0]
                clause[0] = item, bool(planted & (1 << item))
            body.append(tuple(clause))
        for _ in range(4 * n):
            scope = rng.sample(range(n), 3)
            clause = [(variable, bool(rng.getrandbits(1))) for variable in scope]
            if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
                item, _ = clause[0]
                clause[0] = item, bool(planted & (1 << item))
            body.append(tuple(clause))
        formula = tuple(body)
        conflict, fixed, residual = simplify(formula)
        live_n, live = normalize(residual)
        if conflict or fixed or live_n != n:
            continue
        admission = max(0, encoded_size(live_n, live).bit_length() - 1)
        if structural_width(live_n, live) <= admission:
            continue
        bodies.append((f"helix-holdout-{len(bodies)}", n, formula))
    return bodies


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--write-result",
        action="store_true",
        help="write the frozen result beside this script instead of comparing it",
    )
    args = parser.parse_args()
    records = []
    for name, n, formula in frozen_holdouts():
        count, receipt = count_tree(n, formula)
        judge = whole_cube_count(n, formula)
        assert count == judge
        records.append({
            "name": name,
            "variables": n,
            "clauses": len(formula),
            "formula_sha256": digest(formula),
            "count": count,
            "independent_count": judge,
            **asdict(receipt),
        })
    payload = {
        "schema": 2,
        "seed": "22 xor 0x22",
        "state_budget": "encoded_size(formula)^2",
        "records": records,
    }
    expected_path = Path(__file__).with_name("result.json")
    if args.write_result:
        expected_path.write_text(json.dumps(payload, indent=2) + "\n")
    else:
        expected = json.loads(expected_path.read_text())
        assert payload == expected
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

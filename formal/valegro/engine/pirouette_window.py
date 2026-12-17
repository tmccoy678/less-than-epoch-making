#!/usr/bin/env python3
"""Pirouette Window: exact parity-frame extraction followed by factor contraction."""

from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

from diamond_eyes_n import Clause, Formula, eval_clause
from passage_window import Factor, multiply, passage_window
from passage_width_families import parity_cnf


def falsifying_local_mask(clause: Clause, scope: tuple[int, ...]) -> int | None:
    if len(clause) != len(scope) or len({variable for variable, _ in clause}) != len(scope):
        return None
    positions = {variable: index for index, variable in enumerate(scope)}
    if set(positions) != {variable for variable, _ in clause}:
        return None
    mask = 0
    for variable, polarity in clause:
        if not polarity:
            mask |= 1 << positions[variable]
    return mask


def extract_parity_blocks(formula: Formula) -> tuple[list[tuple[int, int]], Formula, list[dict]]:
    """Extract exact full parity CNF blocks; return equations, residual clauses, receipts."""
    groups: dict[tuple[int, ...], list[tuple[int, Clause]]] = defaultdict(list)
    for index, clause in enumerate(formula):
        scope = tuple(sorted({variable for variable, _ in clause}))
        mask = falsifying_local_mask(clause, scope)
        if mask is not None:
            groups[scope].append((index, clause))

    consumed: set[int] = set()
    equations: list[tuple[int, int]] = []
    receipts: list[dict] = []
    for scope, indexed in groups.items():
        if not scope:
            continue
        by_mask: dict[int, int] = {}
        for index, clause in indexed:
            mask = falsifying_local_mask(clause, scope)
            assert mask is not None
            by_mask.setdefault(mask, index)
        expected_count = 1 << (len(scope) - 1)
        for forbidden_parity in (0, 1):
            selected = {
                index
                for mask, index in by_mask.items()
                if (mask.bit_count() & 1) == forbidden_parity
            }
            # The distinct observed masks are all width-|scope| masks.  Having
            # exactly half the Boolean cube at one parity proves the full block
            # without generating the missing parity universe.
            if len(selected) != expected_count:
                continue
            if selected & consumed:
                continue
            consumed.update(selected)
            variable_mask = sum(1 << variable for variable in scope)
            # The clauses forbid assignments of `forbidden_parity`, hence require its opposite.
            rhs = 1 - forbidden_parity
            equations.append((variable_mask, rhs))
            receipts.append(
                {
                    "scope": scope,
                    "forbidden_parity": forbidden_parity,
                    "required_parity": rhs,
                    "clauses": len(selected),
                }
            )

    residual = tuple(clause for index, clause in enumerate(formula) if index not in consumed)
    return equations, residual, receipts


def rref(variables: int, equations: list[tuple[int, int]]) -> tuple[dict[int, tuple[int, int]], bool]:
    rows = [[mask, rhs & 1] for mask, rhs in equations]
    pivot_columns: list[int] = []
    rank = 0
    for column in range(variables):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][0] & (1 << column)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for row in range(len(rows)):
            if row != rank and rows[row][0] & (1 << column):
                rows[row][0] ^= rows[rank][0]
                rows[row][1] ^= rows[rank][1]
        pivot_columns.append(column)
        rank += 1
    inconsistent = any(mask == 0 and rhs for mask, rhs in rows)
    # Read pivot expressions only after every pivot has been eliminated from
    # every other row.  Each remaining mask then mentions free variables only.
    pivots = {
        column: (rows[row][0] ^ (1 << column), rows[row][1])
        for row, column in enumerate(pivot_columns)
    }
    return pivots, inconsistent


def reconstruct_assignment(
    variables: int, free: tuple[int, ...], free_assignment: int, pivots: dict[int, tuple[int, int]]
) -> int:
    assignment = sum(
        1 << variable for index, variable in enumerate(free) if free_assignment & (1 << index)
    )
    # RREF expresses every pivot directly in the free coordinates.
    for pivot, (mask, rhs) in pivots.items():
        bit = rhs ^ ((assignment & mask).bit_count() & 1)
        if bit:
            assignment |= 1 << pivot
    return assignment


def residual_factor(
    variables: int,
    free: tuple[int, ...],
    pivots: dict[int, tuple[int, int]],
    clause: Clause,
) -> Factor:
    dependencies: set[int] = set()
    free_positions = {variable: index for index, variable in enumerate(free)}
    for variable, _ in clause:
        if variable in free_positions:
            dependencies.add(variable)
        elif variable in pivots:
            mask, _ = pivots[variable]
            dependencies.update(item for item in free if mask & (1 << item))
    scope_original = tuple(sorted(dependencies))
    scope = tuple(free_positions[variable] for variable in scope_original)
    table = []
    for local in range(1 << len(scope_original)):
        free_assignment = sum(
            1 << free_positions[variable]
            for index, variable in enumerate(scope_original)
            if local & (1 << index)
        )
        assignment = reconstruct_assignment(variables, free, free_assignment, pivots)
        table.append(int(eval_clause(clause, assignment)))
    return Factor(scope, tuple(table))


def residual_dependency_scope(
    free: tuple[int, ...], pivots: dict[int, tuple[int, int]], clause: Clause
) -> frozenset[int]:
    """Return the free-coordinate scope without constructing its value table."""
    free_positions = {variable: index for index, variable in enumerate(free)}
    dependencies: set[int] = set()
    for variable, _ in clause:
        if variable in free_positions:
            dependencies.add(free_positions[variable])
        elif variable in pivots:
            mask, _ = pivots[variable]
            dependencies.update(
                free_positions[item] for item in free if mask & (1 << item)
            )
    return frozenset(dependencies)


def symbolic_factor_entries(variables: int, scopes: list[frozenset[int]]) -> int:
    """Count the tables the actual min-fill contraction would construct."""
    remaining = set(range(variables))
    live_scopes = list(scopes)
    entries = sum(1 << len(scope) for scope in live_scopes)
    while remaining:
        graph = {variable: set() for variable in remaining}
        for scope in live_scopes:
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
        chosen = [scope for scope in live_scopes if variable in scope]
        live_scopes = [scope for scope in live_scopes if variable not in scope]
        if chosen:
            joined = frozenset().union(*chosen)
            entries += (1 << len(joined)) + (1 << (len(joined) - 1))
            live_scopes.append(joined - {variable})
        else:
            live_scopes.append(frozenset())
            entries += 1
        remaining.remove(variable)
    final_scope = frozenset().union(*live_scopes) if live_scopes else frozenset()
    return entries + (1 << len(final_scope))


def pirouette_symbolic_work(
    variables: int,
    formula: Formula,
    equations: list[tuple[int, int]],
    residual: Formula,
) -> int:
    """Conservative literal-input work bound before any factor table exists."""
    size = 1 + variables + len(formula) + sum(1 + len(clause) for clause in formula)
    pivots, inconsistent = rref(variables, equations)
    if inconsistent:
        return size * max(1, variables) ** 3
    free = tuple(variable for variable in range(variables) if variable not in pivots)
    scopes = [residual_dependency_scope(free, pivots, clause) for clause in residual]
    table_entries = symbolic_factor_entries(len(free), scopes)
    return max(1, variables) ** 3 + size * table_entries


def contract_factors(variables: int, factors: list[Factor]) -> tuple[int, dict]:
    """Reuse Passage Window on arbitrary exact factors by local elimination."""
    # Convert factors to one synthetic CNF is not possible; perform the same contraction directly.
    from passage_window import min_fill_variable, sum_out

    remaining = set(range(variables))
    order: list[int] = []
    widths: list[int] = []
    entries = sum(len(factor.table) for factor in factors)
    while remaining:
        variable = min_fill_variable(factors, remaining)
        order.append(variable)
        chosen = [factor for factor in factors if variable in factor.scope]
        factors = [factor for factor in factors if variable not in factor.scope]
        if chosen:
            joined = multiply(chosen)
            widths.append(len(joined.scope) - 1)
            reduced = sum_out(joined, variable)
            entries += len(joined.table) + len(reduced.table)
            factors.append(reduced)
        else:
            widths.append(0)
            factors.append(Factor((), (2,)))
        remaining.remove(variable)
    final = multiply(factors)
    return final.table[0], {
        "order": order,
        "widths": widths,
        "maximum_width": max(widths, default=0),
        "table_entries": entries + len(final.table),
    }


def pirouette_window(variables: int, formula: Formula) -> tuple[int, dict]:
    equations, residual, blocks = extract_parity_blocks(formula)
    pivots, inconsistent = rref(variables, equations)
    if inconsistent:
        return 0, {"parity_blocks": blocks, "rank": len(pivots), "inconsistent": True,
                   "free_variables": variables - len(pivots), "window": None}
    free = tuple(variable for variable in range(variables) if variable not in pivots)
    factors = [residual_factor(variables, free, pivots, clause) for clause in residual]
    count, window = contract_factors(len(free), factors)
    return count, {"parity_blocks": blocks, "rank": len(pivots), "inconsistent": False,
                   "free_variables": len(free), "window": window}


def random_mixed(rng: random.Random, variables: int) -> Formula:
    formula: list[Clause] = []
    for _ in range(rng.randrange(0, variables + 1)):
        width = rng.randrange(1, min(5, variables) + 1) if variables else 0
        scope = tuple(sorted(rng.sample(range(variables), width)))
        formula.extend(parity_cnf(scope, bool(rng.getrandbits(1))))
    for _ in range(rng.randrange(0, 2 * variables + 3)):
        width = rng.randrange(0, min(3, variables) + 1)
        scope = rng.sample(range(variables), width)
        formula.append(tuple((variable, bool(rng.getrandbits(1))) for variable in scope))
    rng.shuffle(formula)
    return tuple(formula)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--trials", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    records = []
    for variables in range(args.max_n + 1):
        maximum_width = maximum_free = blocks = 0
        for _ in range(args.trials):
            formula = random_mixed(rng, variables)
            count, receipt = pirouette_window(variables, formula)
            expected, _ = passage_window(variables, formula)
            assert count == expected
            blocks += len(receipt["parity_blocks"])
            maximum_free = max(maximum_free, receipt["free_variables"])
            if receipt["window"] is not None:
                maximum_width = max(maximum_width, receipt["window"]["maximum_width"])
        records.append({"variables": variables, "trials": args.trials,
                        "parity_blocks": blocks, "maximum_free": maximum_free,
                        "maximum_residual_width": maximum_width})
    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    for record in records:
        print(record)


if __name__ == "__main__":
    main()

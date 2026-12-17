#!/usr/bin/env python3
"""Exact SAT decider parameterized by maximum clause omission radius."""

from __future__ import annotations

import argparse
import random

from diamond_eyes_n import Clause, Formula, brute_sat, eval_clause


def falsifying_subcube(n: int, clause: Clause) -> tuple[int, tuple[int, ...]] | None:
    """Return fixed falsifying bits and free variables; None denotes tautology/invalid."""
    fixed: dict[int, bool] = {}
    for variable, polarity in clause:
        if not 0 <= variable < n:
            return None
        falsifying_bit = not polarity
        if variable in fixed and fixed[variable] != falsifying_bit:
            # Both x and not-x occur: the clause is tautological and excludes nothing.
            return (0, ())
        fixed[variable] = falsifying_bit
    mask = sum((1 << variable) for variable, bit in fixed.items() if bit)
    free = tuple(variable for variable in range(n) if variable not in fixed)
    return mask, free


def radius_subcubes(
    n: int, formula: Formula, max_radius: int
) -> tuple[list[tuple[int, tuple[int, ...]]], int] | None:
    """Parse the promised body once and return its falsifying subcubes and size sum."""
    subcubes: list[tuple[int, tuple[int, ...]]] = []
    upper = 0
    for clause in formula:
        parsed = falsifying_subcube(n, clause)
        if parsed is None:
            return None
        fixed, free = parsed
        # Empty free with zero fixed is ambiguous only for a tautological clause. Detect it.
        polarities: dict[int, set[bool]] = {}
        for variable, polarity in clause:
            polarities.setdefault(variable, set()).add(polarity)
        if any(len(values) == 2 for values in polarities.values()):
            continue
        if len(free) > max_radius:
            return None
        subcubes.append((fixed, free))
        upper += 1 << len(free)

    return subcubes, upper


def excluded_union_size(
    subcubes: list[tuple[int, tuple[int, ...]]], cube_size: int
) -> int:
    """Return the cardinality of the union already represented by the subcubes."""
    excluded: set[int] = set()
    for fixed, free in subcubes:
        for choices in range(1 << len(free)):
            assignment = fixed
            for index, variable in enumerate(free):
                if choices & (1 << index):
                    assignment |= 1 << variable
            excluded.add(assignment)
            if len(excluded) == cube_size:
                return cube_size
    return len(excluded)


def diamond_eyes_radius_count(n: int, formula: Formula, max_radius: int) -> int | None:
    """Return the exact model count inside the radius promise; None rejects the promise."""
    parsed = radius_subcubes(n, formula, max_radius)
    if parsed is None:
        return None
    subcubes, _ = parsed
    cube_size = 1 << n
    return cube_size - excluded_union_size(subcubes, cube_size)


def diamond_eyes_radius(n: int, formula: Formula, max_radius: int) -> bool | None:
    """Return SAT inside the radius promise; None rejects malformed/out-of-promise input."""
    parsed = radius_subcubes(n, formula, max_radius)
    if parsed is None:
        return None
    subcubes, upper = parsed

    cube_size = 1 << n
    if upper < cube_size:
        return True
    return excluded_union_size(subcubes, cube_size) < cube_size


def random_formula(rng: random.Random, n: int, radius: int, clauses: int) -> Formula:
    body: list[Clause] = []
    for _ in range(clauses):
        omitted = set(rng.sample(range(n), rng.randrange(min(radius, n) + 1)))
        clause = tuple((v, bool(rng.getrandbits(1))) for v in range(n) if v not in omitted)
        body.append(clause)
    return tuple(body)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument("--trials", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=22)
    args = parser.parse_args()
    rng = random.Random(args.seed)

    checked = 0
    for n in range(args.max_n + 1):
        for radius in range(n + 1):
            for _ in range(args.trials):
                formula = random_formula(rng, n, radius, rng.randrange(0, 2 * n + 4))
                observed = diamond_eyes_radius(n, formula, radius)
                expected = brute_sat(n, formula)
                assert observed is expected
                observed_count = diamond_eyes_radius_count(n, formula, radius)
                expected_count = sum(
                    all(eval_clause(clause, assignment) for clause in formula)
                    for assignment in range(1 << n)
                )
                assert observed_count == expected_count
                checked += 1
    print(f"checked={checked} seed={args.seed} max_n={args.max_n} trials={args.trials}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Prospective Bobble Load probes for hidden affine dimensions five and eight."""

from __future__ import annotations

import json
import random
from pathlib import Path

from cadence_whisker import simplify
from passage_width_families import parity_cnf
from passage_window import passage_window
from pirouette_window import extract_parity_blocks, rref


def coupled_system(total: int, dimension: int, seed: int) -> tuple[list[tuple[int, int]], int]:
    """Return a consistent rank-(total-dimension) system with coupled rows."""
    rng = random.Random(seed)
    planted = rng.randrange(1 << total)
    rank = total - dimension
    # Start from independent pivots and attach every free coordinate to at
    # least one row.  Pivot uniqueness preserves rank while the free-coordinate
    # shear makes every residual variable participate in the coupled body.
    rows = [1 << index for index in range(rank)]
    for offset, free in enumerate(range(rank, total)):
        rows[offset % rank] ^= 1 << free
        if rank > 1 and rng.getrandbits(1):
            rows[(offset + 1) % rank] ^= 1 << free
    permutation = list(range(total))
    rng.shuffle(permutation)
    permuted = []
    for row in rows:
        mask = 0
        for old in range(total):
            if row & (1 << old):
                mask |= 1 << permutation[old]
        permuted.append(mask)
    equations = [(mask, (planted & mask).bit_count() & 1) for mask in permuted]
    return equations, planted


def encode_equations(equations: list[tuple[int, int]]) -> tuple[tuple[tuple[int, bool], ...], ...]:
    formula = []
    for mask, rhs in equations:
        scope = tuple(index for index in range(mask.bit_length()) if mask & (1 << index))
        formula.extend(parity_cnf(scope, bool(rhs)))
    return tuple(formula)


def entry_layer(offset: int) -> tuple[tuple[tuple[int, bool], ...], ...]:
    """Dense fixed variables plus redundant implications consumed by propagation."""
    units = [((index, bool(index & 1)),) for index in range(offset)]
    redundant = []
    for left in range(offset):
        for right in range(left + 1, offset):
            redundant.append(((left, bool(left & 1)), (right, bool(right & 1))))
    return tuple(units + redundant)


def shift_formula(formula, offset):
    return tuple(tuple((variable + offset, polarity) for variable, polarity in clause) for clause in formula)


def analyze(dimension: int, seed: int) -> dict:
    fixed = 6
    residual_variables = dimension + 4
    equations, _ = coupled_system(residual_variables, dimension, seed)
    residual = shift_formula(encode_equations(equations), fixed)
    formula = entry_layer(fixed) + residual
    conflict, assignment, simplified = simplify(formula)
    assert not conflict
    shifted_equations, leftover, blocks = extract_parity_blocks(simplified)
    assert not leftover
    pivots, inconsistent = rref(fixed + residual_variables, shifted_equations)
    assert not inconsistent
    live_variables = {variable for clause in simplified for variable, _ in clause}
    recovered_dimension = len(live_variables) - len(pivots)
    gaussian_count = 1 << recovered_dimension
    window_count, window_receipt = passage_window(fixed + residual_variables, formula)
    return {
        "dimension_target": dimension,
        "variables": fixed + residual_variables,
        "fixed_by_entry": len(assignment),
        "residual_variables": len(live_variables),
        "parity_blocks": len(blocks),
        "recovered_rank": len(pivots),
        "recovered_dimension": recovered_dimension,
        "gaussian_count": gaussian_count,
        "window_count": window_count,
        "window_width": window_receipt["maximum_width"],
        "pass": recovered_dimension == dimension and gaussian_count == window_count == (1 << dimension),
    }


def main() -> None:
    output = Path(__file__).with_name("bobble-load-result.json")
    records = [analyze(5, 2205), analyze(8, 2208)]
    assert all(record["pass"] for record in records)
    output.write_text(json.dumps({"records": records}, indent=2) + "\n")
    print(json.dumps({"records": records}, indent=2))


if __name__ == "__main__":
    main()

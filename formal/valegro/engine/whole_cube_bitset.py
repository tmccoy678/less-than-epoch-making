#!/usr/bin/env python3
"""Independent literal whole-cube model counter for bounded validation."""

from __future__ import annotations

from diamond_eyes_n import Formula


def variable_mask(n: int, variable: int) -> int:
    total = 1 << n
    half = 1 << variable
    period = half << 1
    base = ((1 << half) - 1) << half
    repeats = total // period
    return base * (((1 << (repeats * period)) - 1) // ((1 << period) - 1))


def whole_cube_count(n: int, formula: Formula) -> int:
    """Count models by explicit simultaneous truth masks over all assignments."""
    bits = 1 << n
    full = (1 << bits) - 1
    variables = [variable_mask(n, variable) for variable in range(n)]
    surviving = full
    for clause in formula:
        clause_mask = 0
        for variable, polarity in clause:
            mask = variables[variable]
            clause_mask |= mask if polarity else full ^ mask
        surviving &= clause_mask
        if not surviving:
            break
    return surviving.bit_count()

#!/usr/bin/env python3
"""Totilas v1: Passage's executable gait controller on admitted exact frames."""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path

from bobble_load_probe import encode_equations, entry_layer, shift_formula, coupled_system
from cadence_constructor import candidates, encoded_size, planted_connected
from cadence_whisker import simplify, whisker_solve
from diamond_eyes_n import Clause, Formula
from passage_dispatch import passage_dispatch, random_disjoint_formula
from passage_residual_probe import equality_formula
from passage_width_families import parity_cnf
from passage_window import passage_window
from pirouette_cardinality import cardinal_count, complete_positive_cnf
from pirouette_window import pirouette_window
from whole_cube_bitset import whole_cube_count


@dataclass(frozen=True)
class Hoofbeat:
    movement: str
    organ: str
    before: tuple[int, int, int, int]
    after: tuple[int, int, int, int]
    paid: int
    detail: dict


@dataclass(frozen=True)
class Ride:
    status: str
    count: int | None
    verdict: bool | None
    trace: tuple[Hoofbeat, ...]


def variables_of(formula: Formula) -> set[int]:
    return {variable for clause in formula for variable, _ in clause}


def potential(n: int, formula: Formula, paid: int) -> tuple[int, int, int, int]:
    return (len(formula), len(variables_of(formula)), sum(len(clause) for clause in formula), paid)


def remap_after_fixed(n: int, residual: Formula, fixed: dict[int, bool]) -> tuple[int, Formula, int]:
    live = sorted(variables_of(residual))
    rename = {variable: index for index, variable in enumerate(live)}
    remapped = tuple(
        tuple((rename[variable], polarity) for variable, polarity in clause)
        for clause in residual
    )
    absent = n - len(fixed) - len(live)
    return len(live), remapped, absent


def strictly_descends(before: tuple[int, ...], after: tuple[int, ...]) -> bool:
    return after < before


def well_formed(n: int, formula: Formula) -> bool:
    return n >= 0 and all(
        isinstance(variable, int)
        and isinstance(polarity, bool)
        and 0 <= variable < n
        for clause in formula
        for variable, polarity in clause
    )


def ride(n: int, formula: Formula) -> Ride:
    if not well_formed(n, formula):
        raise ValueError("Totilas expects a well-formed finite CNF over range(n)")
    trace: list[Hoofbeat] = []
    original_size = encoded_size(formula, n)

    # Piaffe: literal collection by unit propagation.
    conflict, fixed, residual = simplify(formula)
    before = potential(n, formula, original_size)
    if conflict:
        after = (0, 0, 0, 0)
        trace.append(Hoofbeat("Piaffe", "unit-conflict", before, after, len(formula), {"fixed": len(fixed)}))
        trace.append(Hoofbeat("Halt", "zero", after, after, 0, {}))
        return Ride("HALT", 0, False, tuple(trace))

    live_n, live_formula, absent = remap_after_fixed(n, residual, fixed)
    live_plans = candidates(live_n, live_formula) if live_formula else []
    live_window = next((plan for plan in live_plans if plan.frame == "window"), None)
    current_paid = live_window.estimated_work if live_window is not None else 0
    after = potential(live_n, live_formula, current_paid)
    if fixed or len(live_formula) < len(formula):
        assert strictly_descends(before, after)
        trace.append(
            Hoofbeat(
                "Piaffe", "unit-collection", before, after, len(formula),
                {"fixed": len(fixed), "absent_free": absent},
            )
        )

    if not live_formula:
        count = 1 << absent
        trace.append(Hoofbeat("Halt", "free-shell", after, after, 0, {"free": absent}))
        return Ride("HALT", count, count != 0, tuple(trace))

    # Pirouette candidates are recognized structurally on the residual body.
    plans = live_plans
    plan = min(plans, key=lambda item: (item.estimated_work, item.frame))
    if plan.frame != "window" and plan.estimated_work < current_paid:
        before_turn = after
        after_turn = (*after[:3], plan.estimated_work)
        assert strictly_descends(before_turn, after_turn)
        trace.append(
            Hoofbeat("Pirouette", plan.frame, before_turn, after_turn, plan.estimated_work, plan.detail)
        )
        if plan.frame == "cardinal":
            result = cardinal_count(live_n, live_formula)
            assert result is not None
            live_count = result[0]
        elif plan.frame == "pirouette-window":
            live_count = pirouette_window(live_n, live_formula)[0]
        elif plan.frame == "component-dispatch":
            live_count = passage_dispatch(live_n, live_formula)[0]
        elif plan.frame == "diamond-radius":
            from diamond_eyes_radius import diamond_eyes_radius_count
            live_count = diamond_eyes_radius_count(live_n, live_formula, plan.detail["radius"])
            assert live_count is not None
        else:  # helix-tree; Cadence carries the completed scalar in the receipt.
            live_count = plan.detail["count"]
        count = live_count * (1 << absent)
        trace.append(Hoofbeat("Halt", "paired-scalar", after_turn, after_turn, 0, {}))
        return Ride("HALT", count, count != 0, tuple(trace))

    # Passage admission: Window is a movement only when its paid width is logarithmic in encoded size.
    window = next(plan for plan in plans if plan.frame == "window")
    admission = max(0, encoded_size(live_formula, live_n).bit_length() - 1)
    if window.hoofbeat <= admission:
        before_passage = after
        after_passage = (0, 0, 0, 0)
        assert strictly_descends(before_passage, after_passage)
        trace.append(
            Hoofbeat("Passage", "window", before_passage, after_passage,
                     window.estimated_work, {"width": window.hoofbeat, "admission": admission})
        )
        live_count = passage_window(live_n, live_formula)[0]
        count = live_count * (1 << absent)
        trace.append(Hoofbeat("Halt", "paired-scalar", after_passage, after_passage, 0, {}))
        return Ride("HALT", count, count != 0, tuple(trace))

    trace.append(
        Hoofbeat("OPEN", "no-admitted-movement", after, after, 0,
                 {"window_width": window.hoofbeat, "admission": admission})
    )
    return Ride("OPEN", None, None, tuple(trace))


def bobble_formula(dimension: int, seed: int) -> tuple[int, Formula]:
    fixed = 6
    residual_variables = dimension + 4
    equations, _ = coupled_system(residual_variables, dimension, seed)
    residual = shift_formula(encode_equations(equations), fixed)
    return fixed + residual_variables, entry_layer(fixed) + residual


def old_seed22_bodies() -> list[tuple[str, int, Formula]]:
    rng = random.Random(22)
    for _ in range(5):
        rng.getrandbits(1)
    bodies = []
    for index in range(64):
        formula: list[Clause] = [((variable, True), (variable + 1, True)) for variable in range(7)]
        for _ in range(16):
            width = rng.randrange(1, 4)
            scope = rng.sample(range(8), width)
            formula.append(tuple((variable, bool(rng.getrandbits(1))) for variable in scope))
        bodies.append((f"path22-{index}", 8, tuple(formula)))
    return bodies


def frozen_suite(seed: int) -> list[tuple[str, int, Formula]]:
    rng = random.Random(seed)
    bodies = old_seed22_bodies()
    bodies.extend((f"bobble-{d}", *bobble_formula(d, 2200 + d)) for d in (5, 8))
    bodies.extend((f"equality-{pairs}", 2 * pairs, equality_formula(pairs)) for pairs in range(1, 7))
    bodies.extend(
        (f"parity-{n}", n, parity_cnf(tuple(range(n)), bool(rng.getrandbits(1))))
        for n in range(1, 9)
    )
    bodies.extend(
        (f"cardinal-{n}", n, complete_positive_cnf(n, rng.randrange(1, n + 1)))
        for n in range(1, 9)
    )
    bodies.extend((f"disjoint-{n}", n, random_disjoint_formula(rng, n)) for n in range(4, 13))
    bodies.extend((f"planted-{n}", n, planted_connected(rng, n, 12)) for n in range(4, 13))
    return bodies


def helix_tree_holdouts(seed: int, wanted: int = 12) -> list[tuple[str, int, Formula]]:
    """Reproduce the twelve frozen pre-Helix holdouts without exposing witnesses."""
    rng = random.Random(seed ^ 0x22)
    bodies = []
    attempts = 0
    while len(bodies) < wanted and attempts < 10000:
        attempts += 1
        n = rng.randrange(18, 25)
        planted = rng.randrange(1 << n)
        body: list[Clause] = []
        # A planted width-two chain makes the interaction graph connected and
        # creates no unit clause.  Width-three clauses add global coupling.
        for variable in range(n - 1):
            clause = [(variable, bool(rng.getrandbits(1))),
                      (variable + 1, bool(rng.getrandbits(1)))]
            if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
                item, _ = clause[0]
                clause[0] = (item, bool(planted & (1 << item)))
            body.append(tuple(clause))
        for _ in range(4 * n):
            scope = rng.sample(range(n), 3)
            clause = [(variable, bool(rng.getrandbits(1))) for variable in scope]
            if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
                item, _ = clause[0]
                clause[0] = (item, bool(planted & (1 << item)))
            body.append(tuple(clause))
        formula = tuple(body)

        conflict, fixed, residual = simplify(formula)
        if conflict or fixed:
            continue
        live_n, live_formula, absent = remap_after_fixed(n, residual, fixed)
        if absent != 0:
            continue
        # Preserve the pre-Helix selector that froze this historical cohort.
        plans = candidates(live_n, live_formula, include_helix_tree=False)
        window = next(plan for plan in plans if plan.frame == "window")
        admission = max(0, encoded_size(live_formula, live_n).bit_length() - 1)
        cheaper = [plan for plan in plans if plan.frame != "window" and plan.estimated_work < window.estimated_work]
        if window.hoofbeat > admission and not cheaper:
            bodies.append((f"helix-holdout-{len(bodies)}", n, formula))
    return bodies


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = []
    suite = frozen_suite(args.seed)
    holdouts = helix_tree_holdouts(args.seed)
    assert holdouts, "frozen Helix-tree holdout generator returned no specimen"
    for name, n, formula in [*suite, *holdouts]:
        result = ride(n, formula)
        if result.status == "OPEN":
            judge_count = None
            comparator = "none"
        elif name.startswith("helix-holdout-"):
            judge_count = whole_cube_count(n, formula)
            comparator = "whole-cube-bitset"
        else:
            judge_count = passage_window(n, formula)[0]
            comparator = "window"
        for beat in result.trace:
            if beat.movement not in ("Halt", "OPEN"):
                assert strictly_descends(beat.before, beat.after)
        if result.status == "HALT":
            assert judge_count is not None
            assert result.count == judge_count
            assert result.verdict is (judge_count != 0)
        records.append(
            {"name": name, "variables": n, "clauses": len(formula),
             "judge_count": judge_count, "status": result.status,
             "count": result.count, "verdict": result.verdict, "comparator": comparator,
             "trace": [asdict(beat) for beat in result.trace]}
        )
    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    summary: dict[str, int] = {}
    movements: dict[str, int] = {}
    for record in records:
        summary[record["status"]] = summary.get(record["status"], 0) + 1
        for beat in record["trace"]:
            movements[beat["movement"]] = movements.get(beat["movement"], 0) + 1
    print(json.dumps({"status": summary, "movements": movements}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

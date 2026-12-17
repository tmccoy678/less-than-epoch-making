#!/usr/bin/env python3
"""Cadence Constructor v1: choose the cheapest admitted exact SAT frame."""

from __future__ import annotations

import argparse
import json
import math
import random
from dataclasses import asdict, dataclass
from pathlib import Path

from diamond_eyes_n import Clause, Formula, eval_clause
from diamond_eyes_radius import diamond_eyes_radius
from passage_dispatch import passage_dispatch, random_disjoint_formula, variable_components
from passage_residual_probe import equality_formula
from passage_width_families import parity_cnf
from passage_window import interaction_graph, min_fill_variable, passage_window
from pirouette_cardinality import cardinal_count, complete_positive_cnf, recognize_complete_positive
from pirouette_window import extract_parity_blocks, pirouette_symbolic_work, pirouette_window


@dataclass(frozen=True)
class Candidate:
    frame: str
    hoofbeat: int
    estimated_work: int
    detail: dict


def encoded_size(formula: Formula, variables: int | None = None) -> int:
    if variables is None:
        variables = 1 + max(
            (variable for clause in formula for variable, _ in clause), default=-1
        )
    return 1 + variables + len(formula) + sum(1 + len(clause) for clause in formula)


def structural_window_width(n: int, formula: Formula) -> int:
    scopes = [{variable for variable, _ in clause} for clause in formula]
    remaining = set(range(n))
    widths: list[int] = []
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


def max_omission_radius(n: int, formula: Formula) -> int | None:
    radii = []
    for clause in formula:
        variables = {variable for variable, _ in clause}
        if len(variables) != len(clause) or any(not 0 <= variable < n for variable in variables):
            return None
        radii.append(n - len(variables))
    return max(radii, default=0)


def candidates(n: int, formula: Formula, *, include_helix_tree: bool = True) -> list[Candidate]:
    size = encoded_size(formula, n)
    polynomial_envelope = size**4
    body: list[Candidate] = []

    window_width = structural_window_width(n, formula)
    body.append(Candidate("window", window_width, size * (1 << window_width), {"width": window_width}))

    cardinal_width = recognize_complete_positive(n, formula)
    if cardinal_width is not None:
        states = n + 1 if cardinal_width == 0 else cardinal_width + 1
        body.append(
            Candidate(
                "cardinal",
                states,
                size * states,
                {"width": cardinal_width, "states": states},
            )
        )

    equations, residual, blocks = extract_parity_blocks(formula)
    if blocks:
        residual_width = structural_window_width(n, residual)
        estimate = pirouette_symbolic_work(n, formula, equations, residual)
        if estimate <= polynomial_envelope:
            body.append(Candidate(
                "pirouette-window",
                residual_width,
                estimate,
                {"parity_blocks": len(blocks), "residual_width": residual_width},
            ))

    components, constants = variable_components(n, formula)
    if not constants and len(components) > 1:
        # Recognition and routing are linear in the explicit incidence body;
        # component costs are conservatively estimated by their own Window widths.
        owner = {variable: index for index, component in enumerate(components) for variable in component}
        component_formulas: list[list[Clause]] = [[] for _ in components]
        for clause in formula:
            indexes = {owner[variable] for variable, _ in clause}
            if len(indexes) == 1:
                component_formulas[next(iter(indexes))].append(clause)
        estimate = size
        maximum = 0
        for index, component in enumerate(components):
            rename = {variable: local for local, variable in enumerate(component)}
            local = tuple(
                tuple((rename[variable], polarity) for variable, polarity in clause)
                for clause in component_formulas[index]
            )
            width = structural_window_width(len(component), local)
            maximum = max(maximum, width)
            estimate += encoded_size(local, len(component)) * (1 << width)
        if estimate <= polynomial_envelope:
            body.append(Candidate("component-dispatch", maximum, estimate, {"components": len(components)}))

    radius = max_omission_radius(n, formula)
    if radius is not None:
        radius_work = size * (1 << radius)
        # Admit the explicit expansion only while its own measured work is polynomial-sized.
        if radius_work <= size**3:
            body.append(Candidate("diamond-radius", radius, radius_work, {"radius": radius}))

    # Cadence's formula-relative Helix tree is attempted only when even its
    # first conservatively charged residual could beat the current best frame.
    # The completed bounded run carries its scalar in the candidate receipt so
    # Totilas never repeats the tree walk.
    if include_helix_tree:
        per_state_work = size**2
        best_existing_work = min(candidate.estimated_work for candidate in body)
        affordable_states = min(size**2, (best_existing_work - 1) // per_state_work)
        if affordable_states >= 1:
            from cadence_helix_tree import helix_tree_count

            count, receipt = helix_tree_count(n, formula, state_budget=affordable_states)
            if count is not None:
                estimated_work = per_state_work * max(1, receipt.distinct_states)
                assert estimated_work < best_existing_work
                body.append(
                    Candidate(
                        "helix-tree",
                        receipt.maximum_depth,
                        estimated_work,
                        {
                            "count": count,
                            "receipt": asdict(receipt),
                            "full_state_budget": size**2,
                            "competitive_state_budget": affordable_states,
                        },
                    )
                )

    return body


def construct(n: int, formula: Formula) -> Candidate:
    return min(candidates(n, formula), key=lambda item: (item.estimated_work, item.frame))


def solve(n: int, formula: Formula, candidate: Candidate) -> bool:
    if candidate.frame == "cardinal":
        result = cardinal_count(n, formula)
        assert result is not None
        return result[0] != 0
    if candidate.frame == "pirouette-window":
        return pirouette_window(n, formula)[0] != 0
    if candidate.frame == "component-dispatch":
        return passage_dispatch(n, formula)[0] != 0
    if candidate.frame == "diamond-radius":
        radius = candidate.detail["radius"]
        result = diamond_eyes_radius(n, formula, radius)
        assert result is not None
        return result
    if candidate.frame == "helix-tree":
        return candidate.detail["count"] != 0
    return passage_window(n, formula)[0] != 0


def planted_connected(rng: random.Random, n: int, clauses: int) -> Formula:
    planted = rng.randrange(1 << n)
    body: list[Clause] = []
    for variable in range(n - 1):
        clause = [(variable, bool(rng.getrandbits(1))), (variable + 1, bool(rng.getrandbits(1)))]
        if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
            item, _ = clause[0]
            clause[0] = (item, bool(planted & (1 << item)))
        body.append(tuple(clause))
    for _ in range(clauses):
        width = rng.randrange(1, min(3, n) + 1)
        scope = rng.sample(range(n), width)
        clause = [(variable, bool(rng.getrandbits(1))) for variable in scope]
        if not any(bool(planted & (1 << item)) == polarity for item, polarity in clause):
            item, _ = clause[0]
            clause[0] = (item, bool(planted & (1 << item)))
        body.append(tuple(clause))
    return tuple(body)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    specimens: list[tuple[str, int, Formula]] = []

    for pairs in range(1, 7):
        specimens.append(("equality", 2 * pairs, equality_formula(pairs)))
    for n in range(1, 9):
        specimens.append(("parity", n, parity_cnf(tuple(range(n)), bool(rng.getrandbits(1)))))
        specimens.append(("cardinal", n, complete_positive_cnf(n, rng.randrange(1, n + 1))))
    for n in range(4, 13):
        specimens.append(("disjoint", n, random_disjoint_formula(rng, n)))
        specimens.append(("planted", n, planted_connected(rng, n, 12)))

    records = []
    for family, n, formula in specimens:
        plan = construct(n, formula)
        verdict = solve(n, formula, plan)
        expected = passage_window(n, formula)[0] != 0
        assert verdict == expected
        records.append(
            {"family": family, "variables": n, "clauses": len(formula),
             "frame": plan.frame, "hoofbeat": plan.hoofbeat,
             "estimated_work": plan.estimated_work, "verdict": verdict,
             "candidates": [candidate.__dict__ for candidate in candidates(n, formula)]}
        )

    payload = {"seed": args.seed, "records": records}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    summary: dict[str, dict[str, int]] = {}
    for record in records:
        row = summary.setdefault(record["family"], {})
        row[record["frame"]] = row.get(record["frame"], 0) + 1
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

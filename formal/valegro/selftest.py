#!/usr/bin/env python3
"""Bounded integrity and exactness checks for the public Valegro package."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE / "engine"
sys.path.insert(0, str(ENGINE))

from diamond_eyes_n import eval_clause  # noqa: E402
from totilas import ride  # noqa: E402

from valegro import InputError, parse_instance, run_instance  # noqa: E402


def brute_count(n: int, formula) -> int:
    return sum(
        all(eval_clause(clause, assignment) for clause in formula)
        for assignment in range(1 << n)
    )


def check_source_map() -> int:
    rows = (HERE / "SOURCE-MAP.sha256").read_text().splitlines()[1:]
    checked = 0
    for row in rows:
        authoritative, public, name = row.split("  ")
        observed = hashlib.sha256((ENGINE / name).read_bytes()).hexdigest()
        assert authoritative == public == observed
        checked += 1
    return checked


def check_controller() -> tuple[int, int]:
    rng = random.Random(56022)
    checked = opens = 0
    for n in range(9):
        for _ in range(120):
            body = []
            for _ in range(rng.randrange(0, 3 * n + 4)):
                width = rng.randrange(0, min(3, n) + 1)
                scope = rng.sample(range(n), width)
                body.append(tuple((variable, bool(rng.getrandbits(1))) for variable in scope))
            formula = tuple(body)
            result = ride(n, formula)
            if result.status == "HALT":
                expected = brute_count(n, formula)
                assert result.count == expected
                assert result.verdict is (expected != 0)
            else:
                assert result.status == "OPEN"
                assert result.count is None and result.verdict is None
                opens += 1
            checked += 1
    return checked, opens


def check_json() -> None:
    body = json.loads((HERE / "example.json").read_text())
    first = run_instance(body)
    second = run_instance(body)
    assert first == second
    n, formula = parse_instance(body)
    assert first["count"] == brute_count(n, formula)
    malformed = [
        {},
        {"variables": -1, "clauses": []},
        {"variables": 1, "clauses": [[[1, True]]]},
        {"variables": 1, "clauses": [[[0, 1]]]},
    ]
    for specimen in malformed:
        try:
            parse_instance(specimen)
        except InputError:
            pass
        else:
            raise AssertionError(specimen)
    process = subprocess.run(
        [sys.executable, str(HERE / "valegro.py"), "-", "--compact"],
        input=json.dumps(body),
        text=True,
        capture_output=True,
        check=True,
    )
    assert json.loads(process.stdout) == json.loads(json.dumps(first))


def check_helix_replay() -> int:
    replay_path = HERE.parent / "totilas" / "replay.py"
    spec = importlib.util.spec_from_file_location("totilas_public_replay", replay_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    expected = json.loads((HERE.parent / "totilas" / "result.json").read_text())
    records = []
    for name, n, formula in module.frozen_holdouts():
        result = ride(n, formula)
        assert result.status == "HALT"
        judge = module.whole_cube_count(n, formula)
        assert result.count == judge
        records.append((name, result.count))
    assert [count for _, count in records] == [row["count"] for row in expected["records"]]
    return len(records)


def main() -> None:
    source_files = check_source_map()
    controller_bodies, opens = check_controller()
    check_json()
    helix_bodies = check_helix_replay()
    print(
        json.dumps(
            {
                "source_files": source_files,
                "controller_bodies": controller_bodies,
                "controller_open": opens,
                "helix_bodies": helix_bodies,
                "json_interface": "green",
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

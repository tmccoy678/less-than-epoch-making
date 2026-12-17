# Valegro: Totilas's public controller body

Valegro is the distributable public body of Totilas's exact gait.  It is not a
second algorithm.  The fourteen files in `valegro/engine/` are byte-identical
snapshots of Totilas's current authoritative controller and imported organs.
`valegro.py` adds only a JSON interface.

## Interface

Input is one JSON object:

```json
{
  "variables": 3,
  "clauses": [
    [[0, true], [1, false]],
    [[2, true]]
  ]
}
```

Variables are integers in `0 .. variables-1`; literal polarities are JSON
booleans.  Output is one JSON object containing:

- `HALT`, exact model count, SAT/UNSAT verdict and full movement trace; or
- `OPEN`, null count and verdict, and the exact residual trace.

Malformed input returns a structured `INPUT_ERROR` on stderr with exit code 2.

```bash
python3 formal/valegro/valegro.py instance.json
cat instance.json | python3 formal/valegro/valegro.py -
```

## Exact gait

```text
Piaffe     exact unit collection
Pirouette  strictly cheaper exact frame
Passage    admitted logarithmic-width Window
Halt       exact scalar and zero/nonzero verdict
OPEN       no admitted movement; no verdict
```

Cadence recognizes and prices Cardinal, mixed-parity, component, Diamond
Radius, Helix-tree and Window frames from literal input.  Each executed frame
has an explicit polynomial admission envelope.  Completed scalars travel with
the selected candidate and are not recomputed by another organ.

## Source identity

`SOURCE-MAP.sha256` records, for every engine file:

1. the SHA-256 of the private authoritative Totilas source at extraction; and
2. the SHA-256 of the public Valegro snapshot.

The two columns are identical for every engine file.  The wrapper and package
documents have their own repository manifest entries.

## Reproduction

```bash
python3 formal/valegro/selftest.py
```

The self-test checks:

- direct exact counts against exhaustive assignment evaluation on bounded
  deterministic CNFs;
- malformed-input rejection;
- deterministic JSON output;
- source-map integrity; and
- the frozen twelve-body Helix replay.

The public controller is a total analyzer on well-formed finite CNFs: it
returns an exact count/verdict or `OPEN`.  Universal non-`OPEN` under one
uniform polynomial bound is the quantified successor theorem.


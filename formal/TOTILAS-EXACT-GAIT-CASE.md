# Totilas: exact gait without redundant walks

Totilas is a total terminating analyzer for well-formed finite CNF syntax.  She
does not identify one representation as universally best.  On every input she
returns either a certified exact model count and verdict or `OPEN`, while
preserving one immediate contract across changes of frame:

```text
input:    one encoded CNF
output:   an exact model count and its zero/nonzero SAT verdict, or OPEN
law:      every admitted movement preserves the exact count relation
progress: every nonterminal movement strictly lowers its declared paid body
```

Her movement vocabulary is:

```text
Piaffe     collect exact forced consequences
Pirouette  change to a strictly cheaper exact frame
Passage    contract an admitted economical Window
Halt       return the exact scalar and verdict
OPEN       preserve the formula when no admitted movement closes it
```

`OPEN` is an analyzer outcome, not an instance verdict.

## Cadence Helix tree

The public replay isolates the movement that closed Totilas's last twelve
frozen holdouts.  The formula-only tree:

1. applies exact unit closure;
2. reads each clause relative to the current partial assignment as satisfied,
   still open, or falsified;
3. removes absent free variables with their exact power-of-two multiplicity;
4. separates independent live-variable roots;
5. normalizes and memoizes each live residual relative to its current reader;
6. branches at one shared-variable root and adds the exact child scalars.

The admission budget is fixed before replay:

```text
distinct normalized residuals <= encoded_size(formula)^2.
```

Crossing that budget returns `OPEN`; the budget is never raised after seeing a
result.  This gives every admitted run a polynomial state envelope.

Inside the full controller, Cadence may lower this cap before execution to the
largest state count whose conservative charge still beats the cheapest known
exact frame.  Crossing that competitive cap returns no scalar; the cheaper
frame proceeds.  A completed Helix scalar is therefore never discarded or
recomputed by another organ.

## Literal-input cost gate

Let `S` include the declared variable count, clauses, and literals. Cadence
inspects only the explicit input and polynomial-size integers:

- Cardinal recognition scans distinct positive scopes and compares their
  count with `C(n,k)` rather than generating all scopes;
- parity recognition groups observed masks and checks parity plus the required
  half-cube cardinality rather than generating the mask universe;
- a symbolic dependency-scope pass counts the exact mixed-parity factor-table
  shapes before any table is constructed;
- component dispatch charges the sum of component Window estimates;
- Diamond Radius is admitted within `S^3` explicit subcube work;
- mixed parity and component dispatch are admitted within `S^4`; and
- Helix tree uses its full and competitive polynomial state caps.

Window executes only at logarithmic structural width. Thus candidate selection
and every admitted movement have explicit polynomial envelopes in `S`.

## Frozen replay

Seed `22 xor 0x22` deterministically constructs twelve connected CNFs with:

- 18--24 variables;
- one spanning width-two chain and `4n` width-three clauses;
- no unit-fixed variable after exact simplification;
- every variable live; and
- structural Window width above the logarithmic Window admission threshold.

The planted assignments used to construct satisfiable controls are discarded.
The counter receives only each resulting formula.  Each CNF is bound by a
canonical SHA-256 digest in the result file.

The Helix tree returns exact counts

```text
10, 4, 1, 4, 2, 5, 4, 1, 2, 4, 3, 1
```

using at most six distinct residual states and depth five.  An independent
literal whole-cube bitset intersection agrees on every count.  The independent
comparator is intentionally exponential and serves only as a bounded judge; it
is not part of the admitted Helix-tree cost.

## Exact boundary

The broader local integration receipts report `118/118` and `257/257` exact
HALTs with no `OPEN`.  Their full laboratory generators are not part of this
public replay; the reproducible public claim here is the twelve-body Helix-tree
result above.  All are cohort results, not a universal closure theorem.  The
unrestricted target remains:

> Every CNF admits a constructible sequence of exact frames whose total
> description and contraction cost has one uniform polynomial bound.

Totilas supplies a universal *gait*: for every finite CNF she terminates after
moving through admitted exact organs or returns `OPEN` without inventing a
verdict.  Her current admitted polynomial movements close every declared
cohort tested here.  The remaining theorem is universal non-`OPEN` with one
uniform polynomial bound on the entire selection-and-movement sequence.

## Reproduction

```bash
python3 formal/totilas/replay.py
```

The script uses only Python's standard library.  It regenerates the twelve
CNFs, checks their canonical hashes, runs the bounded Helix tree, independently
counts the whole Boolean cube, and compares the compact result with
[`result.json`](totilas/result.json).


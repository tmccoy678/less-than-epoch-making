# Totilas Helix-tree replay protocol

Frozen conditions carried by `replay.py`:

- generator seed: `22 xor 0x22`;
- cohort size: exactly 12;
- variables: deterministic draw from 18 through 24;
- body: spanning width-two chain plus `4n` width-three clauses;
- each clause is satisfied by an internal planted control assignment;
- the assignment is discarded before counting;
- no conflict or fixed variable after unit closure;
- every declared variable remains live;
- structural Window width exceeds `floor(log2(encoded_size))`;
- Helix-tree state budget: `encoded_size^2` distinct normalized residuals;
- independent judge: literal whole-cube bitset intersection;
- any state-budget crossing returns `OPEN` and is retained;
- no reseeding, budget increase, or specimen replacement after observation.

This protocol tests one bounded formula family and one declared movement.  It
does not establish a uniform polynomial bound for arbitrary CNF.


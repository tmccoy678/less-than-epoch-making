# Helix: an exact-grammar case study

Helix is one finite example of the repository's central rule:

```text
model -> quantifiers -> relation -> evidence -> result -> residual
```

## Checked relation

One fixed three-coordinate recognizer acts on eight symbols. For each target in
`Fin 3`, Lean checks every valid word of length at most three with at most one
blank:

- 501 valid words;
- 142 matching words with nonzero score;
- 359 nonmatching words with zero score.

This is a complete finite recognizer theorem. It is not yet a realization by
the particular pair of rank-one-update readers required by the originating
OpenGoat task.

## Representation boundary

The 501 words factor through five semantic states:

```text
ALL, C0, C1, C2, ZERO.
```

This quotient ends row search. The remaining question is projective
factorization through two reciprocal width-three readers.

A coordinate-free exhaustive audit rules out every declared nondegenerate
projective adapter over GF(3), GF(5), and GF(7). These are pinned exhaustive
finite-field solver verdicts, not Lean proof declarations. Characteristic-zero
realization remains `OPEN`; no divisibility consequence is inferred without a
separate reduction-preservation theorem.

## Public source

- [Lean theorem and reproducibility packet](https://github.com/tmccoy678/pequalnp-proofs/tree/d434006ee1/lean/PEqualNP/InterfaceAudit/Experiments)
- [Exact theorem record](https://github.com/tmccoy678/pequalnp-proofs/blob/d434006ee1/notes/HELIX-FINITE-RECOGNIZER-2026-12-16.md)
- [Projective obstruction verifier](https://github.com/tmccoy678/pequalnp-proofs/blob/d434006ee1/tools/verify-helix-projective.py)

Helix demonstrates why a proved finite relation, a failed representation, and
an open characteristic-zero question must keep different result words.

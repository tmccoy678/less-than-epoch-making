# Formal supplement: finite path-revision schedules preserve the natural join

This supplement records a checked theorem adjacent to the reviewed literature.
It is formal evidence, not a scholarly source.

## Model

A complete ordered binary network over variables `ι` and values `α` assigns a
relation to every ordered pair of variables:

```lean
Network ι α := ι -> ι -> α -> α -> Prop
```

A total assignment satisfies the network when every ordered pair of assigned
values belongs to its relation. The natural join is the set of all satisfying
total assignments.

One revision of relation `(i,j)` through `k` retains an existing pair `(p,q)`
only when some value `r` supports `(p,r)` in `(i,k)` and `(r,q)` in `(k,j)`.

## Checked result

Lean proves:

- one revision preserves satisfaction of every total assignment in both
  directions;
- every finite revision schedule preserves satisfaction;
- every finite revision schedule preserves the natural join exactly; and
- every finite repetition of one fixed finite pass remains lossless.

The theorem is generic in variable type, value type, network, schedule, and
number of repetitions.

## Exact boundary

The theorem does not assert fixed-point termination, fairness, pair minimality,
local detection of an empty join, polynomial-time materialization of the join,
or applicability to an implementation whose transition relation has not been
connected to the formal revision.

## Public source identity

- Repository: `tmccoy678/pequalnp-proofs`
- Branch: `audit/theorem-ledger-20261215-pequalnp-proofs`
- Branch head: `438754c752c03597429beed3f7f7ae30e03d4302`
- File: `lean/PEqualNP/InterfaceAudit/Experiments/BinaryPathConsistency.lean`
- SHA-256: `d67ee83a19e72fc1483e680a70e4f18e6655e3f460f9ceed8338fed954e5e455`
- [Public source](https://github.com/tmccoy678/pequalnp-proofs/blob/audit/theorem-ledger-20261215-pequalnp-proofs/lean/PEqualNP/InterfaceAudit/Experiments/BinaryPathConsistency.lean)

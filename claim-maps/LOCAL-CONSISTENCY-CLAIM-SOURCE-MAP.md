# Claim–Source Map: Local Consistency and Natural Joins

| ID | Claim | Main source(s) | Source role | Exact boundary |
|---|---|---|---|---|
| LC01 | A finite CSP is a family of relations over variable scopes; its solutions are their natural join. | Dechter (2003); Vardi (2000); Kolaitis & Vardi (2000) | Synthesis / primary bridge | Set semantics and finite relational structures. |
| LC02 | Arc consistency requires every value on an oriented binary constraint to have a support at the other endpoint. | Mackworth (1977) | Primary | Binary CSP; named variants may differ. |
| LC03 | Classical path revision replaces \(R_{ij}\) by \(R_{ij}\cap(R_{ik}\circ R_{kj})\). | Montanari (1974); Mackworth (1977) | Primary | One intermediate variable at a time. |
| LC04 | A supported revision preserves every global solution, and monotone deletion creates no new solution. | Mackworth (1977); Apt (2003); Dechter (2003) | Primary / synthesis | Soundness, not completeness. |
| LC05 | Induction lifts one-step solution preservation through finite schedules. | Standard consequence of LC04; checked formal supplement | Derived / checked formal | The checked theorem covers arbitrary finite lists explicitly. |
| LC06 | \(k\)-consistency extends any consistent assignment on \(k-1\) variables to an additional variable; strong \(k\)-consistency includes all lower levels. | Freuder (1978) | Primary | Requires stated convention for “consistent assignment.” |
| LC07 | A minimal binary network has each pair relation equal to the pair projection of the global solution relation. | Montanari (1974); Gottlob (2012) | Primary | Pair-level exactness, not an efficient solution-construction guarantee. |
| LC08 | Path consistency need not imply minimality. | Montanari (1974); Gottlob (2012); Dechter (2003) | Primary / synthesis | Separate third-variable supports need not assemble into one solution. |
| LC09 | Computing a solution remains NP-hard under a promise of a minimal binary network. | Gottlob (2012) | Primary | Shows pair-minimal compilation does not settle all global queries efficiently. |
| LC10 | Global consistency requires locally consistent partial assignments to extend to full solutions. | Dechter (1992); Freuder (1978) | Primary | Stronger than network satisfiability and minimality. |
| LC11 | \(K_4\) three-colouring is path-consistent over three colours but unsatisfiable. | Direct standard construction; Mackworth/Dechter framework | Derived example | Classical binary disequality network. |
| LC12 | An \(n\)-ary relation is 2-decomposable when it equals the join of all binary projections. | Dechter (1990); Jeavons et al. (1998) | Primary | Exact relation equality; all pair projections alone always overapproximate. |
| LC13 | Lossless join means that joining projections reconstructs the target relation without spurious tuples. | Maier et al. (1979); Beeri et al. (1983) | Primary | Must identify the target relation and projection scheme. |
| LC14 | Ternary parity is not 2-decomposable although all binary projections are full. | Standard finite counterexample | Derived | Boolean even-parity relation. |
| LC15 | An \(\alpha\)-acyclic hypergraph admits a join tree; equivalent characterizations include conformality plus chordal primal graph. | Beeri et al. (1983) | Primary | Chordality alone is insufficient. |
| LC16 | Yannakakis's semijoin passes decide and construct acyclic joins using a join tree. | Yannakakis (1981) | Primary | Acyclic database schemes / conjunctive queries. |
| LC17 | Tree clustering forms clique relations in an acyclic cluster tree for exact propagation. | Dechter & Pearl (1989) | Primary | Costs depend exponentially on cluster width. |
| LC18 | Width-\(w\) structure plus sufficient strong consistency permits backtrack-free ordered search. | Freuder (1982) | Primary | Structural/order-relative sufficient condition. |
| LC19 | CSPs on fixed bounded treewidth have polynomial algorithms with exponential dependence on width/domain. | Freuder (1990) | Primary | Fixed width; primal-graph structure. |
| LC20 | Fixed bounded hypertree-width queries are recognizable/evaluable in polynomial time. | Gottlob et al. (2002) | Primary | Hypergraph structural parameter, not algebraic bounded width. |
| LC21 | Hidden-variable encoding adds tuple variables linked to original variables and preserves solutions. | Bacchus & van Beek (1998); Bacchus et al. (2002) | Primary | Extensional finite constraints. |
| LC22 | Dual encoding makes constraints into tuple variables linked by agreement on shared variables. | Bacchus & van Beek (1998); Stergiou & Walsh (1999) | Primary | Different topology and propagation strength from hidden encoding. |
| LC23 | Arc consistency on dual encoding can be stronger than on hidden encoding; hidden AC corresponds to generalized AC on the original. | Stergiou & Walsh (1999) | Primary | Their precise finite encoding definitions. |
| LC24 | Bounded width means a fixed local-consistency level decides every instance over a fixed finite template. | Larose & Zádori (2007); Barto & Kozik (2014) | Primary | Nonuniform CSP template; fixed level independent of instance size. |
| LC25 | Barto–Kozik characterize bounded width algebraically and establish the canonical low-level consistency decision result after standard reductions. | Barto & Kozik (2009, 2014) | Primary | Finite templates; core/idempotent formulation matters. |
| LC26 | Bounded strict width provides stronger extension behavior and is associated with near-unanimity polymorphisms. | Jeavons et al. (1998); Larose & Zádori (2007) | Primary | Stronger than ordinary bounded width. |
| LC27 | Majority/near-unanimity polymorphisms imply corresponding decomposability properties. | Jeavons et al. (1998) | Primary | Language/closure hypotheses matter; individual relation converse need not hold. |
| LC28 | Polynomial CSP algorithms extend beyond bounded-width methods; Mal'tsev constraints are one example. | Bulatov & Dalmau (2006) | Primary | Tractability does not imply local-consistency decidability. |
| LC29 | Public `BinaryPathConsistency.lean` proves any finite revision schedule preserves the natural join exactly. | Public branch head `438754c752…`; source SHA-256 in the formal supplement | Checked formal artifact | Generic types/network; no finiteness, termination, minimality, or complexity claim. |

## Strongest synthesis

The standard and checked formal results form a strict implication boundary:

```text
sound revision
  ⇒ global solution set preserved
  ⇏ local nonemptiness decides satisfiability
  ⇏ every retained pair extends globally (minimality)
  ⇏ every partial solution extends (global/strict consistency)
```

Completeness arises only after adding a proved structural condition (join-tree acyclicity, bounded treewidth/hypertree width) or a proved language condition (bounded width or strict width). The checked supplement proves the first implication for its declared revision. Standard counterexamples and the cited literature separate the later converses.

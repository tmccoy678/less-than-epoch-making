# Local Consistency, Natural Joins, and Binary Projection Exactness

## Abstract

Local-consistency algorithms delete values or tuples that lack specified local support while preserving every global solution. Their usefulness and their limits depend on three independent layers: the semantics of the revision rule, the relational structure of the instance, and the constraint language from which relations are drawn. This review connects binary constraint satisfaction to natural joins; distinguishes arc, path, and higher-order consistency; separates solution preservation from minimality and global consistency; and surveys the structural and algebraic conditions under which local consistency decides satisfiability. It also relates binary projection exactness to 2-decomposability and lossless joins, explains join trees and acyclic database schemes, and situates treewidth and hypertree width as structural parameters. Hidden-variable and dual encodings show how nonbinary SAT/CSP relations can be represented as binary networks without making all local-consistency levels equivalent. Algebraic bounded-width theory characterizes finite templates for which a fixed local-consistency method decides every instance, whereas strict width supplies stronger partial-solution extension guarantees. A segregated formal supplement records a checked generic theorem: each scheduled binary path revision, every finite schedule, and every finite repetition preserve the network's natural join exactly. The theorem is presented as adjacent formal evidence rather than as a literature source, and its boundary—no fixed-point termination, minimality, nonemptiness, or complexity conclusion—is kept explicit.

**Keywords:** constraint satisfaction; path consistency; natural join; minimal network; global consistency; 2-decomposability; acyclic joins; treewidth; bounded width; polymorphism; SAT encoding

[References](../references/LOCAL-CONSISTENCY-REFERENCES.md) ·
[Claim–source map](../claim-maps/LOCAL-CONSISTENCY-CLAIM-SOURCE-MAP.md) ·
[Theorem matrix](../claim-maps/LOCAL-CONSISTENCY-THEOREM-MATRIX.md) ·
[Formal supplement](../formal/BINARY-PATH-CONSISTENCY-SUPPLEMENT.md)

## 1. Relational semantics of finite CSPs

A finite constraint satisfaction problem (CSP) consists of variables \(V=\{x_1,\ldots,x_n\}\), finite domains \(D_i\), and constraints. A constraint with scope \(S=(x_{i_1},\ldots,x_{i_r})\) is a relation \(R_S\subseteq D_{i_1}\times\cdots\times D_{i_r}\). A total assignment \(a\) is a solution when every projection \(a[S]\) belongs to its constraint relation (Dechter, 2003; Rossi et al., 2006).

The same semantics is a natural join. Regard each constraint as a database relation whose attributes are its variables. The natural join

\[
\Join_{S\in\mathcal S} R_S
\]

contains exactly the global assignments whose projections occur in every constraint. CSP satisfiability is therefore join nonemptiness. This is not only an analogy: conjunctive queries, relational homomorphisms, and CSP instances admit direct formal translations (Kolaitis & Vardi, 2000; Vardi, 2000).

For a binary CSP, every constraint has scope \((x_i,x_j)\) and relation \(R_{ij}\subseteq D_i\times D_j\). A *complete* binary network assigns a relation to every ordered or unordered variable pair, using a universal relation when no explicit restriction is present. Its solution relation is

\[
\operatorname{Sol}(R)=\{a:V\to D\mid \forall i,j,\ (a_i,a_j)\in R_{ij}\}.
\]

This is precisely the natural join of the binary relations. The binary-network view and join view therefore share one extensional object: a set of total assignments.

Two cautions follow. First, computing a join may produce exponentially many tuples even when each input relation is small. Second, pairwise nonempty relations do not imply a nonempty global join. Local support and global witness existence are distinct predicates.

## 2. Arc, path, and higher-order consistency

### 2.1 Node and arc consistency

Node consistency removes a domain value that violates a unary constraint. In a binary network, an oriented arc \((i,j)\) is arc-consistent when every \(p\in D_i\) has a support \(q\in D_j\) with \((p,q)\in R_{ij}\). Enforcing arc consistency repeatedly deletes unsupported values until a fixed point. Mackworth (1977) organized node, arc, and path consistency in one network framework and supplied canonical algorithms.

Arc revision is sound because a deleted value cannot occur in a solution: any solution assigning \(p\) to \(x_i\) supplies its value at \(x_j\) as a support. Soundness is one-sided. A nonempty arc-consistent network can still have an empty global join.

### 2.2 Path consistency

A binary relation pair \((p,q)\in R_{ij}\) is supported through variable \(k\) when some \(r\in D_k\) satisfies

\[
(p,r)\in R_{ik}\quad\text{and}\quad(r,q)\in R_{kj}.
\]

A path-consistency revision replaces \(R_{ij}\) by

\[
R_{ij}\cap(R_{ik}\circ R_{kj}),
\]

where relational composition existentially quantifies the intermediate value. Repeating revisions over triples to a fixed point enforces the standard path-support condition (Mackworth, 1977; Montanari, 1974).

Every global solution again supplies its own intermediate value. Consequently, each deletion is solution-preserving. The revision can remove a pair that is compatible with each endpoint domain but cannot pass through a selected third variable. It does not establish that every surviving pair extends to a full solution.

The term *path consistency* has variants in the literature, including directional, restricted, singleton, and inverse consistency notions. This review uses the classical binary triple-support operation above. Algorithmic comparisons must retain the exact variant and whether node/arc consistency is included.

### 2.3 \(k\)-consistency and strong consistency

An instance is \(k\)-consistent when every consistent assignment to any \(k-1\) variables can be extended to any additional \(k\)-th variable while preserving the relevant constraints. It is *strongly \(k\)-consistent* when it is \(j\)-consistent for every \(j\le k\). Arc consistency corresponds to the two-variable extension level; path consistency corresponds, under standard binary-network conventions, to the three-variable level (Freuder, 1978).

Higher consistency trades larger local tables and more computation for stronger extension guarantees. Enforcing full \(n\)-consistency can expose the complete global relation, but that observation does not give a polynomial method when \(n\) grows with the input. The central tractability question is whether one *fixed* level suffices for an entire instance class or fixed constraint language.

## 3. Why revision preserves the solution set

Constraint propagation is normally presented operationally, but its semantic invariant is simple. Let \(R'\) be produced from \(R\) by deleting a tuple only when it has no required support. Then:

1. \(R'\subseteq R\), so every solution of \(R'\) is a solution of \(R\).
2. Every solution of \(R\) provides the support demanded by the revision rule, so no tuple used by that solution is deleted.
3. Hence \(\operatorname{Sol}(R')=\operatorname{Sol}(R)\).

Induction lifts this equality through any finite schedule of sound revisions. If a monotone finite-domain algorithm iterates to a fixed point, the closure is equivalent to the initial network with respect to global solutions. This is the standard meaning of a *solution-preserving* or *equivalence-preserving* consistency operation (Apt, 2003; Dechter, 2003).

Preservation alone proves neither efficient join evaluation nor completeness of the filter. A closure may retain many tuples not used by any solution. It may also retain nonempty unary and binary relations even when the join is empty. Sound deletion and decisive local reasoning are different theorem shapes.

## 4. Minimal networks and global consistency

### 4.1 Minimal binary networks

For a binary CSP with solution relation \(S\), the minimal equivalent network has pair relation

\[
M_{ij}=\pi_{ij}(S),
\]

the projection of all global solutions onto variables \(i,j\). Every surviving pair in a minimal network extends to at least one full solution. Montanari (1974) introduced this compiled form; Gottlob (2012) later resolved complexity questions about recognizing and using minimal networks.

Minimality is strictly stronger than path consistency. Path consistency asks each pair to have support through every third variable one at a time. Minimality asks the pair to occur in one assignment satisfying *all* variables and constraints simultaneously. Different local supports may be mutually incompatible, so path closure can retain pairs outside \(\pi_{ij}(S)\).

A minimal network is exact at the pair level, but that does not make every query or solution-construction task polynomial. Gottlob (2012) proves that computing a solution remains NP-hard under the promise that a binary network is minimal, and analyzes recognition and decomposability boundaries. Pair projections can therefore be informationally exact without providing a low-cost global assembly rule.

### 4.2 Global consistency

A network is globally consistent when every locally consistent partial assignment extends to a total solution. The exact convention varies with whether “locally consistent” quantifies over all constraints contained in the partial scope or over a normalized network, but the defining feature is universal extendability of partial solutions (Dechter, 1992; Freuder, 1978).

Global consistency yields backtrack-free construction along any compatible order. Strong local consistency can imply global consistency under additional structural or language conditions. Without such conditions, no fixed low level has that consequence for arbitrary finite CSPs.

### 4.3 A standard counterexample

Three-colouring \(K_4\) gives a compact boundary. Each edge carries disequality over three colours. Every permitted pair of different colours on two vertices can be extended through any third vertex by using the remaining colour, so the network is path-consistent. Yet four pairwise adjacent vertices cannot receive three distinct colours. The global join is empty. This demonstrates, without appeal to implementation behavior, that binary path consistency is not a complete satisfiability test for arbitrary binary CSPs.

## 5. Binary projections, 2-decomposability, and lossless joins

### 5.1 Projection reconstruction

Let \(T\subseteq D_1\times\cdots\times D_n\) be an \(n\)-ary relation. Its pair projections are \(\pi_{ij}(T)\). The relation is *2-decomposable* when

\[
T=\Join_{i<j}\pi_{ij}(T).
\]

The inclusion \(T\subseteq\Join_{i<j}\pi_{ij}(T)\) always holds. The reverse inclusion is substantive: it says that pairwise compatible projections generate no spurious total tuple. In database terms, the binary projection scheme is a lossless-join decomposition of \(T\). In CSP terms, \(T\) is represented exactly by binary constraints on its original variables (Dechter, 1990; Jeavons et al., 1998).

The even-parity ternary relation illustrates nondecomposability. For

\[
T=\{000,011,101,110\},
\]

every binary projection is the full Boolean pair relation. Their join is all eight Boolean triples, not \(T\). Pair projections have lost the ternary parity dependency.

### 5.2 Binary CSP solution relations

The solution relation of a binary CSP is necessarily 2-decomposable with respect to the network's constraint scopes, because it is defined as their join. A minimal equivalent network replaces each constraint by the pair projection of that same solution relation. Since these projections are contained in the original pair constraints, their join cannot add an assignment that violates the original network; hence it reconstructs the original solution relation.

This explains the distinction between two local questions:

- Is the current network equivalent to its own join? Yes, extensionally, by the definition of network satisfaction.
- Are its current pair relations exactly the pair projections of that join? Only when the network is minimal.

The first is global-solution semantics. The second is pair-level exactness.

### 5.3 Join dependencies

Relational database theory writes a join dependency to state that a relation equals the natural join of specified projections. The chase can test implications among functional, multivalued, and join dependencies under stated schemas (Maier et al., 1979). A lossless join is therefore a semantic equality, not merely the absence of an empty intermediate table.

For a binary projection family, 2-decomposability is the corresponding lossless equality. For a CSP network formed from constraints rather than projections of one pre-existing relation, the natural join *defines* the global solution relation; calling that factorization lossless is appropriate only relative to a target relation already specified independently.

## 6. Acyclic joins, join trees, and chordal structure

### 6.1 Hypergraphs of scopes

A general CSP or conjunctive query has a hypergraph whose vertices are variables and whose hyperedges are constraint scopes. An \(\alpha\)-acyclic hypergraph admits a join tree: a tree over hyperedges such that, for each variable, the hyperedges containing it form a connected subtree. Equivalent characterizations include conformality plus chordality of the primal graph, and reducibility by the standard GYO elimination process (Beeri et al., 1983).

It is therefore more precise to say that an \(\alpha\)-acyclic hypergraph has a *chordal primal graph and is conformal* than to treat chordality alone as hypergraph acyclicity. A chordal primal graph may still fail conformality.

### 6.2 Semijoin reduction and Yannakakis's algorithm

Yannakakis (1981) evaluates acyclic database schemes through bottom-up and top-down semijoin passes along a join tree, followed by join construction. Semijoins remove tuples that have no compatible tuple in an adjacent relation. On an acyclic scheme, the reduced relations support a globally consistent assembly: join nonemptiness and output construction can be decided with costs polynomial in input and output size.

This resembles arc consistency, but the nodes of the join tree are relations or constraint scopes rather than individual variables. The acyclic running-intersection property is what lets adjacent support compose globally. Without that property, pairwise or adjacent join consistency may leave a cyclic obstruction.

Beeri et al. (1983) connect acyclicity to a family of desirable database properties. Dechter and Pearl's (1989) tree clustering imports the same principle into CSP processing: triangulate or cluster variables, build a clique/join tree, and perform propagation between cluster relations. The clusters may be exponentially large in their width, but the tree topology supports exact propagation.

## 7. Treewidth and hypertree width

### 7.1 Primal-graph treewidth

The primal constraint graph connects variables that appear together in a constraint. A tree decomposition covers graph edges with bags and requires each variable's bags to form a connected subtree. Width is maximum bag size minus one. Dynamic programming over a width-\(w\) decomposition stores assignments to bags, giving a cost polynomial in the number of variables and exponential in \(w\) and domain size (Freuder, 1990).

Freuder's earlier width theorem gives a complementary local-consistency view: relative to a variable ordering of width \(w\), sufficiently strong \((w+1)\)-consistency supports backtrack-free assignment along that order (Freuder, 1982). This is a structural condition on the instance graph plus an enforced consistency level. It is not a claim that path consistency decides arbitrary cyclic instances.

### 7.2 Hypergraph width

Primal treewidth can overstate cost for large-arity constraints because it replaces every scope by a clique. Hypertree decompositions cover variable bags using bounded numbers of hyperedges and generalize join trees. For every fixed \(k\), bounded hypertree width can be recognized and Boolean conjunctive queries of width \(k\) evaluated in polynomial time (Gottlob et al., 2002).

Treewidth and hypertree width are thus *structural* tractability parameters: the constraint relations may be arbitrary, while the arrangement of scopes is restricted. Algebraic bounded width, discussed below, is a different notion: the instance structure may be arbitrary, while the allowed relation language has operations that make fixed-level local consistency complete.

## 8. Binary encodings of SAT and nonbinary CSPs

### 8.1 Native nonbinary representation

A CNF formula is naturally a CSP with one Boolean variable per propositional variable and one relation per clause. A 3-clause is a ternary relation containing seven of the eight Boolean triples. Treating it only through its three binary projections loses the excluded triple because each pair projection is full. Thus direct projection is not an exact binary encoding of a clause.

### 8.2 Hidden-variable encoding

The hidden-variable encoding introduces one tuple variable for each nonbinary constraint. Its domain is the allowed tuples of that constraint. Binary compatibility constraints link the tuple variable to each original variable, requiring agreement on the corresponding coordinate. The encoding is solution-equivalent: each original solution chooses its constraint tuples, and each encoded solution projects to an original assignment (Bacchus & van Beek, 1998; Bacchus et al., 2002).

For SAT, a clause variable ranges over satisfying local truth tuples and links to the Boolean variables in the clause. Generalized arc consistency on the original nonbinary relation corresponds closely to arc consistency on the hidden encoding under the standard definitions (Stergiou & Walsh, 1999).

### 8.3 Dual encoding

The dual encoding also makes each original constraint a variable whose domain is its satisfying tuples, but links two constraint variables when their scopes overlap. A binary relation permits two tuple values exactly when they agree on every shared original variable. The original variables need not appear as variables in the pure dual encoding.

Arc consistency on the dual encoding can be stronger than on the hidden encoding because it reasons directly between whole satisfying tuples of overlapping constraints (Stergiou & Walsh, 1999). Representation therefore changes which deductions a named consistency algorithm performs, even when the encodings preserve the same solution set. Binary conversion is not semantically neutral at every intermediate propagation level.

## 9. Width, strict width, and algebraic characterizations

### 9.1 Bounded width

Fix a finite constraint language or relational template \(\Gamma\). The nonuniform problem \(\operatorname{CSP}(\Gamma)\) allows arbitrary finite instances built from relations in \(\Gamma\). It has *bounded width* when some fixed local-consistency level decides every such instance: after enforcing the prescribed consistency, rejection occurs exactly for unsatisfiable instances (Larose & Zádori, 2007).

Atserias et al. (2007) connect \(k\)-consistency to finite-model and obstruction characterizations. Barto and Kozik (2009, 2014) give the full algebraic characterization and establish the bounded-width conjecture: after the standard core/idempotent reductions, bounded width is characterized by appropriate weak near-unanimity polymorphisms (equivalently, omission of the unary and affine tame-congruence types), and bounded-width templates are decided by the standard low-level \((2,3)\)-consistency procedure.

The quantifiers are important. The level is fixed as a property of \(\Gamma\), not selected separately with unbounded growth for each input instance. The theorem does not say that one path-consistency implementation decides every finite CSP language.

### 9.2 Strict width

Strict width strengthens satisfiability detection with extension behavior. Informally, after local consistency has been enforced, compatible partial solutions extend without backtracking. For finite templates, bounded strict width is characterized by near-unanimity polymorphisms of a fixed arity under the standard formulation (Jeavons et al., 1998; Larose & Zádori, 2007).

Near-unanimity is stronger than the weak near-unanimity conditions used in general bounded-width theory. Consequently, a template may have bounded width without the stronger strict-width extension guarantee. “Local consistency decides emptiness” and “every locally compatible partial assignment extends” are different conclusions.

### 9.3 Polymorphisms and decomposability

A polymorphism is an operation on the domain that preserves every relation in \(\Gamma\) coordinatewise. Algebraic closure conditions explain why some relation languages compose from local information. Jeavons et al. (1998) characterize classes for which strong \(k\)-consistency ensures global consistency. Near-unanimity operations imply bounded-arity decomposability properties through Baker–Pixley-style results; majority polymorphisms, a ternary near-unanimity case, imply 2-decomposability for the relevant invariant relations.

The converse statements require care. An individual relation can be 2-decomposable without a shared majority polymorphism for an entire pp-closed language. Tractability can also arise from algebraic mechanisms not captured by ordinary local consistency, such as Mal'tsev-based algorithms (Bulatov & Dalmau, 2006). “Polynomial-time CSP” is therefore broader than “bounded-width CSP.”

## 10. Conditions under which local consistency decides satisfiability

Several precise sufficient conditions now line up:

1. **Tree-structured binary CSP:** arc consistency plus a root-to-leaf assignment order decides satisfiability and constructs a solution.
2. **Ordered graph width \(w\):** strong \((w+1)\)-consistency yields backtrack-free search along the order (Freuder, 1982).
3. **Acyclic hypergraph/join tree:** semijoin consistency along the join tree makes global join construction exact (Yannakakis, 1981; Beeri et al., 1983).
4. **Bounded treewidth or hypertree width:** dynamic programming on a supplied or computable bounded-width decomposition decides the instance in polynomial time for fixed width (Freuder, 1990; Gottlob et al., 2002).
5. **Bounded-width finite template:** a fixed local-consistency method, in the characterized setting the canonical \((2,3)\) procedure after standard reductions, decides every instance over the template (Barto & Kozik, 2014).
6. **Bounded strict-width template:** local consistency also supports the stated partial-assignment extension property, governed by near-unanimity polymorphisms (Jeavons et al., 1998).

These routes are not interchangeable. Acyclicity and treewidth restrict instance structure. Bounded width restricts the relation language. Hidden or dual encodings change the structure and relations simultaneously. A preservation theorem for a revision operator supplies soundness, which is a prerequisite for all routes but not by itself a completeness condition.

## 11. Known limits and counterexamples

### 11.1 Locally supported but globally empty

The \(K_4\) three-colouring network remains path-consistent while its join is empty. More generally, cyclic CSPs can assemble mutually incompatible local supports. An empty relation after consistency closure is a sound unsatisfiability certificate; nonempty closure is not a general satisfiability certificate.

### 11.2 Pair projections can add tuples

Parity relations show that all pair projections may be universal while the original relation excludes half the tuples. Lossless binary decomposition must be proved; it does not follow from the existence of projections.

### 11.3 Path consistency need not produce a minimal network

Minimality requires every surviving pair to occur in a full solution. Path consistency tests each intermediate variable separately. The same pair may have distinct supports for each third variable without one simultaneous completion. Gottlob's (2012) results further show that even the promise of minimality does not collapse all global work.

### 11.4 Polynomial tractability need not be local-consistency tractability

Mal'tsev constraints admit polynomial algorithms based on compact representations and algebraic operations, but are not thereby bounded-width templates (Bulatov & Dalmau, 2006). Conversely, bounded width is a complete classification of applicability of the specified local-consistency method, not of all polynomial CSP algorithms.

### 11.5 Encoding changes propagation strength

Native, hidden-variable, dual, and double encodings preserve solutions under their correctness theorems, yet arc or path consistency on them can remove different amounts of data (Bacchus et al., 2002; Stergiou & Walsh, 1999). Any claim about “path consistency of SAT” must specify the encoding and the relations subjected to revision.

## 12. Checked formal supplement: finite-schedule preservation

A public Lean module defines a complete ordered binary network

```lean
Network ι α := ι → ι → α → α → Prop
```

and global satisfaction as membership in every ordered pair relation. Revising
`(i,j)` through `k` retains an existing pair `(p,q)` only when some `r`
supports `(p,r)` and `(r,q)`. The module proves that one revision preserves
satisfaction in both directions, induction lifts this equivalence through any
finite schedule, and every finite repetition of a fixed finite pass preserves
the natural join exactly.

The theorem is generic in variable type, value type, network, schedule, and
number of repetitions. It does not assume finite domains, SAT provenance,
termination at a fixed point, pair minimality, join nonemptiness, or a
polynomial-time join algorithm. Its exact public source identity and hash are
recorded in the companion formal supplement.

This checked statement instantiates the standard soundness argument developed
in Sections 3 and 4. It adds a mechanically checked quantifier surface for one
precise revision definition without converting the formal artifact into a
scholarly citation.

## 13. Conclusion

Local consistency is best understood as solution-preserving relational revision. Arc consistency checks value support, path consistency checks pair support through one additional variable, and higher \(k\)-consistency checks extension of larger partial assignments. Each sound revision can delete locally unsupported data without deleting a global solution. Finite schedules therefore preserve the natural join.

The next properties require separate theorems. A minimal network has no pair tuple outside the projection of global solutions. A globally consistent network extends partial solutions. A 2-decomposable relation is exactly reconstructed from its pair projections. An acyclic scope hypergraph has a join tree on which semijoin propagation composes globally. Bounded treewidth and hypertree width control structural decomposition cost. Bounded-width and strict-width templates are algebraic classes for which fixed local-consistency procedures have completeness or extension guarantees.

The checked supplement fits this hierarchy at its exact first implication: finite schedules of the declared path revision preserve the natural join. The remaining properties—local detection of an empty join, pair minimality, global or strict consistency, and efficient decision—require separate structural, algebraic, or algorithmic theorems.

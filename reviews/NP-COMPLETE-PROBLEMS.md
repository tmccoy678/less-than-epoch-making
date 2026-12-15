# Canonical NP-Complete Problems: SAT, 3SAT, 3-Colourability, Hamiltonian Cycle, and Exact Cover

## Abstract

NP-completeness classifies finite decision problems by polynomial-time verification and reduction. It does not assert undecidability. This companion review defines P, NP, coNP, polynomial-time many-one reduction, NP-hardness, and NP-completeness; then examines Boolean satisfiability (SAT and 3SAT), graph 3-colourability, Hamiltonian Cycle, Exact Cover, and Exact Cover by 3-Sets (X3C). Each language is decidable by finite exhaustive search, while its NP-completeness states that every language in NP maps to it through a polynomial-time transformation. The problems differ in witness geometry: a Boolean assignment, a three-colouring, a vertex cycle, or a disjoint subfamily of sets. Their standard reductions preserve existence of those witnesses. SAT and UNSAT are treated separately: SAT is NP-complete; UNSAT is coNP-complete; a satisfying assignment is a direct polynomially checkable witness; and a polynomially bounded, polynomially checkable proof system for every unsatisfiable formula exists exactly if NP = coNP. The review closes by separating this finite complexity theory from the undecidable languages studied in the accompanying halting review.

**Keywords:** NP-completeness; SAT; 3SAT; coNP; UNSAT; graph colouring; Hamiltonian Cycle; Exact Cover; X3C; polynomial-time reduction

[References](../references/NP-COMPLETE-REFERENCES.md) ·
[Claim–source map](../claim-maps/NP-COMPLETE-CLAIM-SOURCE-MAP.md)

## 1. Formal framework

### 1.1 Languages and finite decision

A decision problem is represented as a language \(L\subseteq\{0,1\}^*\). An input string is a *yes-instance* exactly when it belongs to \(L\). All five central problems in this review have finite encodings and are decidable. A Boolean formula has finitely many assignments; a finite graph has finitely many colourings and vertex permutations; a finite set system has finitely many subfamilies. Exhaustive enumeration therefore yields a terminating exact algorithm for each problem.

Decidability does not determine resource use. If a formula has \(n\) variables, direct assignment enumeration may inspect \(2^n\) cases. A graph with \(n\) vertices has \(3^n\) possible labelled three-colourings and \(n!\) vertex orderings before standard symmetries are removed. A family of \(m\) subsets has \(2^m\) subfamilies. These finite bounds distinguish the problems from the halting problem, while leaving open whether substantially different algorithms decide all instances in polynomial time.

### 1.2 P, NP, and witnesses

\(\mathbf P\) is the class of languages decidable by a deterministic Turing machine in time polynomial in the encoded input length. \(\mathbf{NP}\) is the class of languages with polynomial-length yes-witnesses checkable by a deterministic polynomial-time verifier. Formally, \(L\in\mathbf{NP}\) when there are a polynomial \(p\) and polynomial-time predicate \(V\) such that

\[
x\in L \iff \exists w\;[|w|\le p(|x|)\land V(x,w)=1].
\]

This definition is equivalent to polynomial-time nondeterministic decision. “NP” does not mean “not polynomial.” Every language in P is in NP because its decider can serve as a verifier with an empty witness (Arora & Barak, 2009; Cook, 1971).

The witness structures in this review are concrete:

- SAT/3SAT: a truth value for every variable;
- 3-Colourability: one of three colour labels for every vertex;
- Hamiltonian Cycle: an ordering of the vertices whose consecutive pairs, including the last-to-first pair, are edges;
- Exact Cover/X3C: a listed subfamily whose members are pairwise disjoint and whose union is the universe.

Each verifier reads an input and proposed witness in polynomial time.

### 1.3 Polynomial-time many-one reductions

For languages \(A\) and \(B\), a polynomial-time many-one reduction \(A\le_m^p B\) is a polynomial-time computable function \(f\) satisfying

\[
x\in A \iff f(x)\in B.
\]

One call to the target decider on \(f(x)\), followed by returning that same yes/no result, decides \(A\). The direction is consequential: \(A\le_m^p B\) shows that a polynomial-time decider for \(B\) would give one for \(A\). A language is NP-hard if every language in NP reduces to it, and NP-complete if it is both NP-hard and a member of NP (Karp, 1972).

A reduction theorem has at least three obligations: the map is total on encoded instances, it runs in polynomial time, and it preserves yes/no membership in both directions. A construction that preserves only sampled instances, or whose reverse implication is unproved, is not yet a polynomial-time many-one reduction.

### 1.4 coNP, SAT, and UNSAT

\(\mathbf{coNP}=\{L:\overline L\in\mathbf{NP}\}\). For well-formed Boolean formulas, UNSAT is the complement of SAT. Since SAT is NP-complete, UNSAT is coNP-complete. Both languages are decidable by the same finite exhaustive evaluation: accept SAT if at least one assignment satisfies the formula; accept UNSAT if every assignment fails.

The certificate structures are asymmetric. One satisfying assignment certifies SAT and is checked by evaluating the formula. UNSAT can be certified relative to a refutation system such as resolution, cutting planes, or another Cook–Reckhow proof system. A proposed derivation is checkable according to that system, but different formulas may require different proof lengths. There exists a polynomially bounded propositional proof system covering every unsatisfiable formula exactly if \(\mathbf{NP}=\mathbf{coNP}\) (Cook & Reckhow, 1979). Thus a uniform polynomial certificate characterization for UNSAT is an open complexity question, not a computability question.

## 2. SAT and 3SAT

### 2.1 Definitions and decidability

SAT asks whether a finite propositional formula has a satisfying Boolean assignment. CNF-SAT restricts the formula to a conjunction of clauses, each clause a disjunction of literals. 3SAT restricts each clause to at most three literals; conventions using exactly three can be made polynomially equivalent by padding or small gadgets.

For a formula over \(n\) variables, enumeration of all \(2^n\) assignments decides SAT and UNSAT. The assignment itself is a witness of length \(n\), and direct formula evaluation is polynomial in the formula size. SAT is therefore in NP.

Cook (1971) proved that every polynomial-time nondeterministic computation can be represented by a polynomial-size Boolean formula whose satisfying assignments encode accepting computation tableaux. Levin (1973) independently developed universal search problems under a compatible polynomial reduction framework. The Cook–Levin result establishes SAT as NP-complete. Cook's construction and the standard clause-splitting transformation also establish 3SAT as NP-complete (Cook, 1971; Karp, 1972).

### 2.2 The SAT-to-3SAT transformation

A long CNF clause can be replaced with a chain of clauses of size at most three using fresh variables. For example, a clause \((\ell_1\lor\ell_2\lor\ell_3\lor\ell_4\lor\ell_5)\) is represented by

\[
(\ell_1\lor\ell_2\lor y_1)\land
(\neg y_1\lor\ell_3\lor y_2)\land
(\neg y_2\lor\ell_4\lor\ell_5).
\]

Any satisfying assignment of the original literals extends to the fresh variables, and any satisfying assignment of the chain makes at least one original literal true. The transformation grows linearly with the total clause length. It is therefore an equisatisfiable polynomial-time reduction, not an assertion that the transformed formula has exactly the same assignments on the expanded variable set.

### 2.3 Structural restrictions and exact algorithms

NP-completeness is a worst-case language classification and does not make every syntactic fragment equivalent. 2SAT is decidable in linear time using implication graphs and strongly connected components (Aspvall et al., 1979). Schaefer's (1978) dichotomy classifies broad fixed Boolean constraint languages into polynomial-time cases and NP-complete cases. Parameters such as treewidth, clause width, incidence structure, or number of variables support algorithms whose cost is exponential only in the selected parameter (Cygan et al., 2015).

Complete SAT solvers implement finite search with deductions, learned constraints, restarts, and proof logging. DPLL is a foundational complete backtracking procedure (Davis et al., 1962). Its termination on a finite formula and its exactness are compatible with NP-completeness; the classification concerns the existence of a polynomial worst-case bound across all encoded instances.

## 3. Graph 3-colourability

### 3.1 Language and witness

For a finite undirected graph \(G=(V,E)\), 3-Colourability asks whether there is a map \(c:V\to\{1,2,3\}\) such that \(c(u)\ne c(v)\) for every edge \(\{u,v\}\in E\). A colour assignment has linear length in \(|V|\), and checking every edge is polynomial. The language is in NP.

Enumerating the \(3^{|V|}\) labelled assignments decides the problem. Simple preprocessing can decompose connected components or handle vertices of restricted degree; structural graph classes admit further specialized algorithms. These facts do not alter the general language's NP-completeness.

### 3.2 Reduction role

Standard reductions encode Boolean consistency through graph-colouring gadgets. A fixed triangle establishes three distinguished colours, while variable and clause gadgets constrain vertex colours so that the whole graph is 3-colourable exactly when the source formula is satisfiable. The mathematical obligation is the two-way correspondence between source assignments and target colourings, together with polynomial output size.

Karp's reduction network included Chromatic Number and Exact Cover among its complete problems. Garey, Johnson, and Stockmeyer (1976) established NP-completeness for graph 3-colourability under restricted maximum-degree conditions and analyzed closely related graph restrictions. The unrestricted decision language is consequently a canonical NP-complete problem.

### 3.3 Structure-sensitive algorithms

For a graph of treewidth \(t\), dynamic programming over a tree decomposition can retain the colours on a bag boundary and combine compatible subsolutions; the exponential dependence is placed in \(t\), while the remaining factor is polynomial in graph size. Parameterized-algorithm texts treat this as a general pattern for colouring and other graph problems (Cygan et al., 2015). Bipartite graphs require only two colours and can be recognized by graph traversal. Restriction can therefore change the complexity class without changing the definition of a proper colouring.

## 4. Hamiltonian Cycle

### 4.1 Language and witness

Hamiltonian Cycle asks whether a finite graph contains a simple cycle visiting every vertex exactly once. A witness is an ordering \((v_1,\ldots,v_n)\) containing every vertex once, with edges \(\{v_i,v_{i+1}\}\) for \(1\le i<n\) and \(\{v_n,v_1\}\). Uniqueness and adjacency are checkable in polynomial time, so the language is in NP.

Enumeration of vertex permutations decides the problem. Fixing a start vertex and identifying reverse cycles removes redundant cases but does not produce a polynomial bound. Dynamic programming over subsets yields exact exponential-time algorithms; the related Held–Karp sequencing method is a standard subset-DP source (Held & Karp, 1962).

### 4.2 Directed and undirected completeness

Karp (1972) records reductions from Exact Cover and Node Cover to Directed Hamiltonian Circuit and a transformation from Directed to Undirected Hamiltonian Circuit. A typical construction replaces each source object by a graph gadget with traversal choices. The target has a Hamiltonian cycle exactly when compatible gadget choices encode a source witness. Membership in NP plus these reductions gives NP-completeness.

Garey et al. (1976) further established NP-completeness for restricted graph families, including bounded-degree forms of Undirected Hamiltonian Circuit. Such results state exactly which structural restrictions preserve completeness; they do not imply that every graph class has the same complexity.

### 4.3 Structural and parameterized routes

Subset dynamic programming, inclusion–exclusion, branch-and-bound, and tree-decomposition methods provide exact finite algorithms with different resource profiles. For bounded treewidth, storing partial path connectivity across a bag leads to fixed-parameter algorithms (Cygan et al., 2015). Necessary conditions—connectedness, minimum degree at least two, absence of certain cut structures—can reject instances but do not form a complete criterion for arbitrary graphs.

## 5. Exact Cover and X3C

### 5.1 Exact Cover

An Exact Cover instance consists of a finite universe \(X\) and a finite family \(\mathcal S\subseteq 2^X\). It asks whether some \(\mathcal S'\subseteq\mathcal S\) covers every element of \(X\) exactly once. Equivalently, the chosen sets are pairwise disjoint and their union is \(X\). A selected subfamily is a polynomial-length witness, and element-count checking is polynomial. Enumeration of all \(2^{|\mathcal S|}\) subfamilies decides the language.

Karp (1972) included Exact Cover in the early polynomial-reduction network, linking it to graph and optimization languages. Exact Cover also has a direct sparse-matrix representation: columns are universe elements, rows are candidate sets, and a solution chooses rows so that each column contains exactly one chosen 1.

Knuth's (2000) Algorithm X with dancing links is a complete search organization for this matrix representation. It supports efficient deletion and restoration during backtracking. It remains an exact finite search procedure; its practical pruning behavior is separate from a polynomial worst-case guarantee.

### 5.2 Exact Cover by 3-Sets

X3C restricts \(|X|=3q\) and requires every member of \(\mathcal S\) to contain exactly three elements. A yes-witness necessarily selects \(q\) sets. Verification remains polynomial, and exhaustive subfamily search remains finite. X3C is NP-complete (Garey & Johnson, 1979).

The restriction makes X3C particularly useful as a reduction source: each selected object contributes a fixed cardinality, while exactness enforces both coverage and nonoverlap. Garey and Johnson use X3C as a source for several local-replacement reductions, including Partition into Triangles. When importing an X3C reduction, the instance conditions \(|X|=3q\) and \(|S_i|=3\) are part of the theorem interface.

### 5.3 Pairing and forced selection

Exact-cover solvers commonly propagate forced rows: if an uncovered element belongs to only one remaining candidate set, that set must be selected; selecting it deletes intersecting candidates. This can reach a solution, a contradiction, or a residual with several candidates. A nonempty residual is not itself a no-certificate. It identifies the boundary of that propagation rule and leaves subsequent branching or a stronger invariant to resolve the instance.

Pair structures can simplify an instance when proved. If candidate sets occur in a genuine involutive organization with controlled intersections, one may quotient or branch over pairs. The required theorem must state that the pairing is total on the intended family, involutive, and solution-preserving. A visual or empirical pairing alone does not license an exact-cover reduction.

## 6. SAT versus UNSAT and analyzer outcomes

SAT and UNSAT are complementary semantic verdicts for a finite formula. `SAT` means that an explicit assignment exists; `UNSAT` means that no assignment exists. A complete solver may establish either verdict by exhaustive search. A proof-producing solver can emit the assignment for SAT or a refutation in a stated proof system for UNSAT.

`UNRESOLVED` is not a third semantic truth value. It is a result of an analyzer contract. If a propagation engine permits only singleton implications and reaches a fixed point with several values still available, the engine has exhausted that rule. The formula may be satisfiable or unsatisfiable. A later complete search, stronger inference rule, or independent certificate is needed for a semantic verdict.

This distinction is central to reproducible reporting:

| Output | Established proposition |
|---|---|
| `SAT` with checked assignment | The assignment satisfies every constraint. |
| `UNSAT` with checked complete refutation | The refutation derives contradiction under the stated sound proof system. |
| `UNRESOLVED` at fixed point | No transition licensed by the declared analyzer remains; no SAT/UNSAT conclusion follows. |
| `NOT FOUND WITHIN BOUND` | The bounded search found no witness; no unbounded semantic conclusion follows unless the bound is complete. |

## 7. Compact comparison

| Language | Finite witness for yes-instance | Direct verifier | General decision status | Completeness status | Exact finite fallback |
|---|---|---|---|---|---|
| SAT | Boolean assignment | Evaluate formula | Decidable | NP-complete | Enumerate assignments |
| UNSAT | Refutation relative to a proof system; no known uniform polynomial bound for all instances | Check each proof step | Decidable | coNP-complete | Enumerate assignments and reject each |
| 3SAT | Boolean assignment | Evaluate 3-CNF | Decidable | NP-complete | Enumerate assignments |
| 3-Colourability | Vertex-to-colour map | Check every edge | Decidable | NP-complete | Enumerate \(3^{|V|}\) colour maps |
| Hamiltonian Cycle | Cyclic vertex ordering | Check uniqueness and edges | Decidable | NP-complete | Enumerate vertex orderings / subset DP |
| Exact Cover | Selected subfamily | Check exact element counts | Decidable | NP-complete | Enumerate subfamilies |
| X3C | \(q\) selected 3-sets | Check disjoint union equals \(X\) | Decidable | NP-complete | Enumerate \(q\)-subfamilies |

The table's “fallback” column establishes computability, not an optimal bound. NP-completeness states that a polynomial-time decider for any listed NP-complete language would place every NP language in P. It does not state that finite exact methods are unavailable.

## 8. Computability–complexity boundary

The accompanying halting review studies languages outside the standard decidable complexity classes. Ordinary halting is c.e. but undecidable. PCP is also undecidable: its finite input asks whether there exists a nonempty matching index sequence of unbounded finite length. TOT, the set of program indices computing total functions, is \(\Pi^0_2\)-complete and is neither c.e. nor co-c.e. These languages are not NP-complete under the standard definitions because membership in NP entails decidability by finite witness enumeration followed by a polynomial-time verifier.

Reductions can cross this vocabulary only when the reduction type is stated. Computability theory commonly uses computable many-one or Turing reductions without a polynomial resource requirement. NP-completeness uses polynomial-time reductions among decidable finite languages. Calling an undecidable language “NP-complete” would conflate the two frameworks.

SAT, 3SAT, 3-Colourability, Hamiltonian Cycle, Exact Cover, and X3C are all decidable. Their unresolved general question is whether they have deterministic polynomial-time decision algorithms. For SAT and every NP-complete language, such an algorithm exists exactly if \(\mathbf P=\mathbf{NP}\). For uniform polynomially bounded certificates of UNSAT, the corresponding equality is \(\mathbf{NP}=\mathbf{coNP}\).

## 9. Conclusion

The canonical NP-complete problems share a formal structure without sharing one surface representation. Their instances are finite, yes-witnesses are polynomially checkable, and complete exhaustive algorithms terminate. Polynomial-time many-one reductions translate witness existence among Boolean formulas, graph labellings, cycles, and set partitions. SAT supplies the foundational computation-tableau language; 3SAT provides bounded-width clauses; 3-Colourability encodes consistency through adjacent labels; Hamiltonian Cycle encodes a spanning cyclic ordering; Exact Cover and X3C encode disjoint complete selection.

The strongest practical synthesis is to keep semantic verdicts, analyzer outcomes, and complexity classifications separate. NP-completeness is not undecidability. `UNRESOLVED` is not UNSAT. A checked satisfying extension is a SAT certificate even when the propagation process that exposed its residual did not find it. A reduction transfers a decision problem only after totality, polynomial cost, and both directions of membership preservation are established.

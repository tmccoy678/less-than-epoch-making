# Theorem and Terminology Matrix

## 1. Vocabulary correspondence

| Formal vocabulary | Standard term | Formal content | Does not by itself establish |
|---|---|---|---|
| `Network ι α` | Complete ordered binary constraint network | A binary relation \(R_{ij}\) for every ordered variable pair | Finite domains, symmetry, or canonical normalization |
| `Satisfies R a` | Global solution / join tuple | \((a_i,a_j)\in R_{ij}\) for all ordered pairs | Efficient discovery of \(a\) |
| `join R` | Natural join / solution relation | Set of all total assignments satisfying all binary relations | Polynomial-size materialization |
| `revise R i j k` | Path-consistency relation revision | \(R_{ij}\gets R_{ij}\cap(R_{ik}\circ R_{kj})\) | Fixed-point termination, minimality, or satisfiability decision |
| `Revision ι` | Scheduled triple | One ordered \((i,j,k)\) revision request | Fairness or coverage of all triples |
| `run schedule R` | Finite propagation schedule | Sequential application of listed revisions | Closure under every revision |
| `rounds pass n R` | Finite repeated propagation pass | Repeat one finite schedule \(n\) times | Convergence at a fixed point |
| “lossless closure” | Solution-equivalent propagation | Initial and revised networks have equal natural joins | Lossless binary projection decomposition of an independently given relation |
| “closed network” | Path-consistency fixed point | No scheduled/full-pass revision deletes another tuple | Global consistency or pair minimality |
| “locally nonempty” | Nonempty domains/constraint relations | No checked local relation is empty | Nonempty natural join |
| “minimal binary network” | Minimal equivalent constraint network | \(R_{ij}=\pi_{ij}(\operatorname{Sol}(R))\) for every pair | Polynomial-time solution construction |
| “exact witness-relation factorization” | Join equality with target relation | Natural join equals independently defined valid-witness relation | Pair minimality unless every factor is a target projection |
| “binary projection exactness” | 2-decomposability / lossless binary join | \(T=\Join_{i<j}\pi_{ij}(T)\) | Acyclicity or low join cost |
| “join tree” | \(\alpha\)-acyclic hypergraph decomposition | Running-intersection tree over constraint scopes | Bounded domain/tuple sizes |
| “structural bounded width” | Treewidth / hypertree width bound | Small bags or bounded hyperedge covers in a decomposition | Algebraic bounded width of a language |
| “bounded width” | Fixed-template local-consistency solvability | Some fixed local-consistency level decides every \(\operatorname{CSP}(\Gamma)\) instance | Strict-width partial-solution extension |
| “strict width” | Local consistency plus extension property | Locally compatible partial maps extend after enforcement | Unrestricted CSP tractability outside the template |

## 2. Checked Lean theorem matrix

| Checked theorem | Standard mathematical reading | Quantifiers present | Quantifiers absent |
|---|---|---|---|
| `revise_le` | Revision is contracting | All networks, variables, values | No finite-domain or complexity premise |
| `satisfies_revise` | Every old solution survives one revision | All assignments satisfying the old network | No claim that every surviving tuple extends globally |
| `satisfies_of_revise` | Every revised solution was already an old solution | All revised solutions | No claim that revision reaches closure |
| `satisfies_revise_iff` | One revision preserves the solution relation | All assignments | No minimality or decision claim |
| `satisfies_run_iff` | Any listed finite schedule preserves solutions | Every finite schedule and assignment | No fairness or all-triples coverage |
| `join_run_eq` | Natural join is invariant under a finite schedule | Every finite schedule and network | No polynomial-time join evaluation |
| `join_iterate_run_eq` | Finite repetition of a finite pass remains solution-equivalent | Every natural \(n\), pass, network | No theorem about the limit of an infinite iteration |

## 3. Standard completeness matrix

| Condition | Method sufficient | Result obtained | Primary source line |
|---|---|---|---|
| Tree-structured binary network | Arc consistency + ordered assignment | Satisfiability and solution construction without backtracking | Freuder (1982); Dechter (2003) |
| Ordered graph width \(w\) | Strong \((w+1)\)-consistency | Backtrack-free search along the order | Freuder (1982) |
| \(\alpha\)-acyclic scope hypergraph | Semijoin passes on join tree | Exact acyclic join evaluation | Yannakakis (1981); Beeri et al. (1983) |
| Fixed bounded primal treewidth | Bag dynamic programming | Polynomial time for fixed width/domain | Freuder (1990) |
| Fixed bounded hypertree width | Hypertree-decomposition evaluation | Polynomial combined evaluation for fixed width | Gottlob et al. (2002) |
| Finite template of bounded width | Canonical fixed local-consistency procedure | Decides all instances over template | Barto & Kozik (2014) |
| Finite template of bounded strict width | Sufficient local consistency | Partial-solution extension / backtrack-free behavior | Jeavons et al. (1998); Larose & Zádori (2007) |
| Mal'tsev-invariant constraints | Specialized algebraic algorithm | Polynomial-time decision | Bulatov & Dalmau (2006); not a bounded-width implication |

## 4. Falsification tests for future claims

| Proposed claim | Cheapest decisive check |
|---|---|
| “Path consistency decides the represented family.” | Find one closed locally nonempty body with empty natural join; the standard three-colouring network of `K₄` is a compact general counterexample. |
| “Path closure computes the minimal network.” | Compare each closed pair relation with the corresponding pair projection of the global join and retain any surviving tuple absent from every solution. |
| “The target witness relation is 2-decomposable.” | Compute all binary projections and test whether their natural join equals the target relation. |
| “The scopes are acyclic.” | Exhibit a join tree or pass a verified \(\alpha\)-acyclicity/GYO test. |
| “The family has bounded treewidth.” | Supply a uniform decomposition construction and a width bound independent of instance size. |
| “The relation language has bounded width.” | Identify the fixed finite template/pp-closure and prove the required algebraic polymorphism condition. |
| “The family has strict width.” | Prove the stronger near-unanimity/partial-extension condition, not only nonempty-join detection. |
| “The generic Lean theorem proves polynomial time.” | Add finite representations, a concrete algorithm, termination measure, and encoded cost bounds; none are in the current theorem. |

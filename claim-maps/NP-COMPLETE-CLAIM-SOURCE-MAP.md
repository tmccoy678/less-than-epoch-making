# Claim–Source Map: NP-Complete Problems Companion

| ID | Major claim | Main source(s) | Source role | Scope / boundary |
|---|---|---|---|---|
| NP01 | P contains languages decidable in deterministic polynomial time; NP contains languages with polynomial-length, polynomial-time-checkable yes-witnesses. | Cook (1971); Arora & Barak (2009) | Primary / synthesis | Standard finite binary encodings and deterministic polynomial-time verification. |
| NP02 | Polynomial-time many-one reduction \(A\le_m^p B\) is a polynomial map preserving membership in both directions. | Karp (1972); Arora & Barak (2009) | Primary / synthesis | One target instance; reduction direction is source to target. |
| NP03 | NP-hard means every NP language reduces to the target; NP-complete adds target membership in NP. | Karp (1972); Arora & Barak (2009) | Primary / synthesis | Completeness is relative to the stated reduction and encoding conventions. |
| NP04 | Every central language in this companion is decidable by finite exhaustive search. | Direct finite enumeration; Garey & Johnson (1979) | Derived / synthesis | Establishes computability, not a polynomial runtime bound. |
| NP05 | SAT is NP-complete. | Cook (1971); Levin (1973) | Primary | Finite propositional encodings; Cook and Levin use historically distinct but compatible frameworks. |
| NP06 | 3SAT is NP-complete through a polynomial equisatisfiable clause-width reduction. | Cook (1971); Karp (1972) | Primary | “At most three” and “exactly three” conventions are polynomially intertranslatable. |
| NP07 | A satisfying assignment is a polynomial-length SAT/3SAT witness. | Cook (1971); Arora & Barak (2009) | Primary / synthesis | Formula evaluation verifies the assignment. |
| NP08 | UNSAT is decidable and coNP-complete. | Cook (1971); Arora & Barak (2009) | Primary / synthesis | Complement taken over well-formed formulas. |
| NP09 | A polynomially bounded propositional proof system for all tautologies/UNSAT instances exists iff NP = coNP. | Cook & Reckhow (1979) | Primary | System-independent existential statement; individual proof systems can have longer proofs. |
| NP10 | DPLL is a complete finite search procedure for CNF satisfiability. | Davis et al. (1962) | Primary | Completeness and termination do not imply a polynomial worst-case bound. |
| NP11 | 2SAT is decidable in linear time using implication structure. | Aspvall et al. (1979) | Primary | 2-CNF fragment, not general CNF or 3CNF. |
| NP12 | Fixed Boolean constraint languages admit a polynomial/NP-complete dichotomy under Schaefer's classification. | Schaefer (1978) | Primary | Applies to the constraint-language framework defined in that paper. |
| NP13 | Graph 3-Colourability is in NP, with a vertex-colour map as witness. | Garey et al. (1976) | Primary | Proper colouring of finite undirected graphs. |
| NP14 | Graph 3-Colourability remains NP-complete under stated low-degree restrictions. | Garey et al. (1976) | Primary | Only the restrictions proved in the source; other graph classes may be polynomial. |
| NP15 | Hamiltonian Cycle is in NP, with a cyclic vertex ordering as witness. | Karp (1972) | Primary | Directed and undirected variants require their stated edge checks. |
| NP16 | Directed Hamiltonian Circuit and Undirected Hamiltonian Circuit are NP-complete through Karp's reduction network. | Karp (1972); Garey et al. (1976) | Primary | The exact source/target graph conventions belong to each reduction. |
| NP17 | Subset dynamic programming gives exact exponential algorithms for sequencing/Hamiltonian-style problems. | Held & Karp (1962) | Primary | Exact finite algorithm; cited as an algorithmic route, not a polynomial classification. |
| NP18 | Exact Cover is in NP and belongs to Karp's early complete-problem reduction network. | Karp (1972) | Primary | Finite set systems; witness is a disjoint covering subfamily. |
| NP19 | X3C restricts the universe to size \(3q\) and every candidate set to size 3, and is NP-complete. | Garey & Johnson (1979) | Synthesis / canonical catalog | Instance conditions are part of the reduction interface. |
| NP20 | Algorithm X with dancing links is a complete exact-cover search organization. | Knuth (2000) | Primary algorithm source | Practical data structure and backtracking; no polynomial worst-case claim. |
| NP21 | Treewidth and related parameters support algorithms whose non-polynomial dependence can be isolated in a parameter. | Cygan et al. (2015) | Synthesis | Requires the relevant decomposition/parameter; does not change general NP-completeness. |
| NP22 | `UNRESOLVED` at a declared propagation fixed point is not an UNSAT verdict. | Analyzer contract; local checked artifact | Local interface / definition | Establishes exhaustion of licensed transitions only. |
| NP23 | Ordinary halting and PCP are undecidable, and TOT is \(\Pi^0_2\)-complete; under standard definitions they are not NP-complete. | Accompanying [`HALTING-PROBLEM.md`](../reviews/HALTING-PROBLEM.md); Turing (1937); Post (1946); computability synthesis | Cross-document synthesis | NP languages are decidable by bounded witness enumeration; computability reductions and polynomial reductions are different notions. |

## Central synthesis

The five surface problems are unified by witness-preserving polynomial reductions, not by an absence of algorithms. Each has a terminating exhaustive procedure and a direct polynomial verifier for yes-witnesses. NP-completeness identifies the consequence of a polynomial-time general decider. Local analyzer states must remain separate: a fixed point establishes what the declared rule exhausted, while SAT or UNSAT requires a semantic certificate or complete decision procedure.

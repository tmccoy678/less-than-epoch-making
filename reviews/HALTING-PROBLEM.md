# The Halting Problem: Historical Formulation, Computability Boundaries, Verification Practice, and Residual-Preserving Partial Procedures

## Abstract

The halting problem asks whether there is a single total effective procedure that, for every encoded program and input, correctly determines whether that computation eventually stops. In the standard Turing-machine model, there is no such procedure. This review reconstructs the result from its historical sources and then separates several questions that are often compressed into one slogan. Turing's 1936–1937 paper did not state the modern textbook problem in exactly its present form: it analyzed whether an arbitrary machine was *circle-free*, meaning that it would continue to produce infinitely many designated output symbols, and also proved that no machine can decide whether an arbitrary machine ever prints a specified symbol. These formulations are closely related to, but not verbally identical with, modern halting. The review situates Turing alongside Church, Kleene, and Post; explains diagonalization, computable enumerability, Rice's theorem, oracle computation, Turing degrees, and Busy Beaver functions; and distinguishes unbounded halting from bounded simulation and finite verification. It then examines how abstract interpretation, model checking, ranking functions, probabilistic and interactive computation, quantum models, proposed hypercomputers, and proof assistants relate to the theorem. The central synthesis is that the theorem excludes a total universally correct halting decider in the stated effective model, while leaving broad and technically important classes of sound, partial, bounded, domain-specific, proof-producing, and interactive verification procedures. The final section derives a residual-preserving grammar for partial procedures: stop when a declared rule reaches a fixed point, preserve the residual state, and return the strongest licensed result. That grammar is a design discipline for partial procedures, not a solution to or refutation of the classical theorem.

**Keywords:** halting problem; computability; undecidability; semidecidability; Rice's theorem; Turing degrees; Busy Beaver; program verification; abstract interpretation; model checking; proof assistants

[References](../references/HALTING-REFERENCES.md) ·
[Claim–source map](../claim-maps/HALTING-CLAIM-SOURCE-MAP.md)

## 1. Scope: One Universal Decision Problem, Several Distinct Practical Questions

Fix an effective encoding of programs and inputs. The modern halting set may be written

\[
K = \{\langle P,x\rangle : P \text{ eventually halts when executed on } x\}.
\]

To *decide* \(K\) is to supply one effective procedure that halts on every encoded pair and returns the correct yes-or-no answer. The classical theorem states that \(K\) is undecidable: no Turing machine computes its characteristic function. The quantifiers matter. The theorem concerns one total procedure, all well-formed program/input pairs, eventual stopping with no prior time bound, and exact correctness.

Several nearby tasks are different. Running \(P(x)\) until it stops semidecides positive instances. Simulating it for a declared number of steps decides whether it stops within that bound. A proof system may certify termination of a particular program once supplied with an invariant or ranking function. A static analyzer may be sound but return “unknown” outside the part of the state space it can resolve. A model checker may decide a property of a finite-state abstraction. None of those procedures has the quantifier structure of a total decider for \(K\). The useful boundary is therefore not “verification versus no verification”; it is universal total decision versus procedures whose domains, resources, proof obligations, or allowed outcomes are explicitly constrained (Hoare, 1969; Sipser, 2012; Soare, 2016).

## 2. Turing's Historical Formulation, 1936–1938

### 2.1 Publication chronology

Turing submitted “On Computable Numbers, with an Application to the Entscheidungsproblem” on May 28, 1936. The publisher records the journal article in volume s2-42 as published in 1937, pages 230–265; historical references also describe the paper as 1936, 1936–1937, or “1937 [1936]” because its presentation, issue production, and offprint history cross those dates (Turing, 1937). A correction appeared in volume s2-43, pages 544–546; current publisher metadata dates it to 1938 even though some collected references label the correction 1937 (Turing, 1938). The stable DOI and volume/page data are less ambiguous than the shorthand year conventions.

### 2.2 Computing machines, circularity, and output

Turing's central object was an *automatic machine* with a finite table of behavior operating on a tape. A universal machine could read a standard description of another machine and simulate it. This made machine behavior itself available as encoded input, which is the structural prerequisite for diagonal arguments (Turing, 1937).

The paper's exact terminology is not the modern phrase “halts on input.” Turing distinguished two classes by the production of designated output symbols called “figures.” A machine is *circle-free* if it continues to print infinitely many figures. It is *circular* if it prints only finitely many figures. Circularity includes a machine that reaches a configuration with no move, but it also includes a machine that continues moving forever while no longer producing figures. Thus circle-freeness is an output-productivity property, not simply the negation of entering a halt state.

Turing assigned description numbers to machines. A number describing a circle-free machine was called “satisfactory.” In section 8 he showed that there is no general machine which, given an arbitrary description, always classifies it correctly as circular or circle-free. The diagonal construction assumes such a classifier, uses it to enumerate the circle-free machines and select diagonal output symbols, and then applies the resulting machine to its own description. The assumed classification makes the constructed machine both circle-free and circular, so the classifier cannot exist (Turing, 1937).

Turing then proved a second result closer to later program-analysis formulations: there is no machine that, for an arbitrary machine description, determines whether that machine ever prints a specified symbol. By reductions among symbol production, infinitely repeated output, and circle-freeness, such a machine would decide the already excluded classification. Finally, he encoded machine behavior into the functional calculus to show that no general effective procedure decides theoremhood in the stated form of the *Entscheidungsproblem* (Turing, 1937). The 1938 correction repaired details in that final logical construction; it is part of the authoritative publication record and should be cited with the original (Turing, 1938).

### 2.3 Relation to the textbook halting problem

The contemporary halting problem is equivalent to standard variants of Turing's machine-behavior problems under effective transformations. Given a program/input pair, one can build a machine that prints a designated symbol exactly when the program halts. Conversely, machine models can be modified so that the relevant output event triggers a halt. These reductions preserve the existence or nonexistence of a total decider. Historical precision nevertheless matters: Turing proved undecidability through circle-freeness and symbol printing, while “the halting problem” is a later normal form used to organize the same computability boundary.

This distinction also prevents a common error. A machine can run forever yet be productive under Turing's figure convention, and another can run forever after becoming output-silent. The modern predicate “eventually enters a halt state” classifies both as nonhalting; Turing's original circle-free predicate separates them. Equivalent undecidability results do not make the underlying predicates identical.

## 3. The Modern Diagonal Argument

Assume, for contradiction, a total effective procedure \(H(P,x)\) that returns 1 exactly when \(P(x)\) halts and 0 otherwise. Construct a program \(D\) that takes a program description \(p\) and behaves as follows:

1. Compute \(H(p,p)\).
2. If \(H(p,p)=1\), continue forever.
3. If \(H(p,p)=0\), halt.

Now evaluate \(D\) on its own description \(d\). If \(H(d,d)=1\), the definition of \(D\) makes \(D(d)\) continue; if \(H(d,d)=0\), \(D(d)\) halts. In either case, \(H\)'s answer is incorrect. Therefore no total effective \(H\) with the assumed specification exists (Sipser, 2012; Soare, 2016).

The construction is sometimes summarized as self-reference, but three components do the technical work: effective program encoding, universal interpretation of encoded programs, and a transformation that reverses the proposed answer on the diagonal. The contradiction does not depend on ordinary software defects, finite memory, or insufficient runtime. It follows inside an idealized model that already grants unbounded tape and arbitrarily long execution.

Undecidability is also invariant across the standard equivalent models of effective computation. Church's lambda-definability, Kleene's general recursive functions, Post's finite combinatory processes, and Turing machines converge extensionally on the same class of computable numerical functions. This convergence supports the Church–Turing thesis: effectively calculable functions are exactly the Turing-computable functions. The thesis connects a formal class with the informal notion of effective procedure; the undecidability theorem itself is a mathematical statement within the formal model (Church, 1936; Kleene, 1936; Post, 1936; Turing, 1937).

## 4. Recognizability, Computable Enumerability, and the One-Sided Evidence Structure

The halting set \(K\) is computably enumerable (c.e.), historically called recursively enumerable (r.e.). A universal simulator recognizes it: on input \(\langle P,x\rangle\), simulate \(P(x)\); accept when the simulation halts. For a negative instance, the recognizer continues forever. Equivalently, one can dovetail the executions of all encoded program/input pairs and enumerate each pair when its computation halts (Post, 1944; Soare, 2016).

This gives halting an asymmetric evidence structure. A finite execution trace ending in a halt state is a certificate of membership. Merely observing that a computation has not halted by time \(t\) is not a certificate of nonmembership, because it may halt after \(t\). The complement \(\overline K\) is not c.e. If both \(K\) and its complement were c.e., dovetailing their recognizers would decide \(K\), contradicting the theorem. The asymmetry is therefore exact: positive halting instances are semidecidable; general divergence is not semidecidable in the same model.

This is also why “run it longer” is not a total method. Longer simulation resolves more positive instances, and it may be a good empirical policy under a workload distribution, but no finite waiting threshold converts absence of observed halting into a universally correct divergence judgment. A procedure can remain technically honest by returning a third result such as *not observed within the bound* or *unresolved*.

Post's 1944 paper made c.e. sets and reducibility central objects of study rather than treating undecidable problems as an undifferentiated class. It introduced questions about intermediate computational content and degrees of unsolvability that later became core computability theory (Post, 1944). That shift is important for modern verification: two undecidable sets can differ substantially in how they reduce to one another, what positive evidence they admit, and which oracles would decide them.

## 5. Church, Kleene, and Post: Converging Formal Models

Church used lambda-definability and recursive functions to analyze effective calculability and prove that a decision problem in elementary number theory has no total effective solution (Church, 1936). Kleene developed general recursive functions, including unbounded minimization, and established machinery that connected formal recursion with effective calculation (Kleene, 1936). Post presented a spare symbol-manipulation model in which a worker follows finitely stated instructions over a two-way sequence of boxes (Post, 1936). Turing independently derived a machine model by analyzing the bounded local acts of a human carrying out a written calculation (Turing, 1937).

The equivalence among these formalisms is stronger evidence than priority mythology or a single favored notation. Lambda terms, recursive schemata, Post-style productions, and Turing machines have materially different syntax and operational pictures, yet define the same effectively computable functions. The halting theorem is consequently not a peculiarity of tape geometry. Any effectively translatable universal programming system inherits a corresponding undecidable termination set.

The equivalence does not mean every feature of a computational system is undecidable. Syntax checking, type checking in many calculi, finite-state reachability, evaluation under a fixed step bound, and termination in structurally recursive sublanguages may be decidable. The transfer concerns models with enough expressive power for effective universal simulation and the unrestricted semantic property at issue.

## 6. Rice's Theorem: Extensional Program Properties

Rice's theorem generalizes the reduction pattern. Let programs denote partial computable functions. Any nontrivial *extensional* property of those functions—one possessed by some partial computable functions and not by others—is undecidable from arbitrary program descriptions (Rice, 1953). Extensional means that the property depends only on the partial function computed, not on source spelling, register names, instruction count, or another syntactic feature.

Examples include whether a program computes the everywhere-zero function, accepts at least one input, computes a total function, or agrees extensionally with a particular specification. A decider for such a property can be used to distinguish appropriately constructed programs whose behavior is conditioned on a halting event, thereby deciding halting. Rice's theorem explains why the boundary recurs across semantic program-analysis questions.

Three qualifications keep the theorem precise. First, trivial properties—true of all computed partial functions or none—are decidable. Second, syntactic properties may be decidable because they do not depend solely on denotation. Third, a semantic property can become decidable on a restricted program class: for example, termination of finite-state transition systems is decidable by exhaustive graph analysis. Rice's theorem quantifies over arbitrary programs in a universal effective model; it does not erase the value of domain restrictions.

The theorem also concerns decision, not every form of evidence. A sound proof system may certify that selected programs have a property without deciding the property for all programs. A verifier may check a supplied certificate even when discovering such a certificate uniformly is undecidable. This separation between proof checking, proof search, and total decision is central to formal methods.

## 7. Relative Computability, Oracles, and Turing Degrees

Turing introduced oracle machines in “Systems of Logic Based on Ordinals.” An oracle machine has a primitive query operation whose answers are supplied by a designated set or predicate. Computability *relative to* an oracle \(A\) asks what an otherwise effective machine can compute when membership in \(A\) is available in one step (Turing, 1939).

If \(A=K\), an \(A\)-oracle machine can decide the ordinary halting set. This is a relative statement, not an effective construction of \(K\)'s answers. The oracle is an added information source. Moreover, oracle access does not make all semantic questions decidable. The halting set for machines equipped with oracle \(A\), written \(A'\) and called the Turing jump, is not computable relative to \(A\). Diagonalization therefore reappears one level higher.

Turing reducibility orders sets by relative computational power. Two sets have the same Turing degree when each computes the other with oracle access. The degree \(\mathbf{0}\) contains computable sets; the halting set has degree \(\mathbf{0}'\). Post asked whether c.e. degrees exist strictly between \(\mathbf{0}\) and \(\mathbf{0}'\), and the later priority constructions of Friedberg and Muchnik answered affirmatively. Kleene and Post's work developed the upper-semilattice structure of degrees and established systematic relative computability as a theory (Kleene & Post, 1954; Post, 1944; Soare, 2016).

This framework gives a disciplined vocabulary for “extra power.” A proposed device that answers halting questions is not thereby outside analysis. One asks which oracle its answers encode, whether those answers are generated effectively, and what new jump remains undecidable relative to that oracle.

## 8. Busy Beaver: Finite Instances and Noncomputable Growth

Rado's Busy Beaver construction turns halting information into a numerical extremum. Fix a precise finite Turing-machine convention. Among all \(n\)-state machines that halt on a blank tape, define a function by the maximum number of steps taken before halting, or by the maximum number of designated marks produced. For each fixed \(n\), the candidate set is finite and the maximum exists. Across all \(n\), however, the function is not computable (Rado, 1962).

If a computable upper bound for the maximum halting time were available for every \(n\), one could decide whether any \(n\)-state candidate halts: simulate it through that bound and classify it as nonhalting if it has not stopped. That would decide a corresponding halting problem. Busy Beaver functions therefore eventually exceed every computable function under the usual dominance formulation (Rado, 1962).

The construction clarifies the relation between finite verification and uniform computation. Determining a particular small Busy Beaver value is a finite mathematical project. It may require classifying a very large but finite family of machines using simulation, reductions, hand-derived certificates, and proof assistants. The noncomputability result says there is no one effective method that returns the correct Busy Beaver value for every \(n\), not that no individual value can be established.

Modern formal work makes this distinction concrete. The Busy Beaver Challenge's Coq development established the fifth value for its stated machine convention, \(S(5)=47{,}176{,}870\), by checking a finite classification and its certificates (Stérin & The bbchallenge Collaboration, 2025). The result is an instance-specific formal theorem. It does not compute the Busy Beaver function uniformly; rather, it demonstrates how substantial finite verification can coexist with a noncomputable general function.

## 9. Bounded Halting, Finite Verification, and Encoding Choices

Given \(\langle P,x,t\rangle\), the deterministic question “Does \(P(x)\) halt within \(t\) steps?” is decidable by direct simulation. Its resource complexity depends on how \(t\) is encoded and on the machine model. If \(t\) is written in unary, simulation is polynomial in the explicit input length under standard overhead assumptions. If \(t\) is written in binary, \(t\) may be exponential in the length of its encoding, so direct simulation need not be polynomial in the encoded instance size.

The phrase *bounded halting is NP-complete* therefore needs a specification. A standard NP-complete version asks whether a nondeterministic machine has an accepting computation within a unary bound. The accepting computation is a polynomial-size certificate, and Cook's tableau construction reduces bounded computation to propositional satisfiability (Cook, 1971). By contrast, deterministic “halts within unary \(t\)” is directly simulable and is a standard P-complete problem under appropriate reductions. Other bounded termination problems can occupy still other complexity classes. Boundedness makes the semantic question decidable; it does not determine one complexity classification without the encoding and quantifiers.

Finite-state verification has the same structure. If a system has a finite reachable state graph, reachability and cycle questions can be decided by graph algorithms. If finite-state components are composed, the state space may be exponentially large, producing *state explosion*, but that is a complexity and representation problem, not classical undecidability. Unbounded data, unbounded process creation, or sufficiently expressive recursion can restore undecidability.

This separation is especially important for experiments. A finite test family can be exhaustively classified relative to a stated bound or model. That classification is exact for the family. Generalization beyond the family requires a theorem, a reduction, or an explicit statistical inference; it does not follow from the halting theorem or from finite coverage alone.

## 10. Program Analysis, Abstract Interpretation, and Model Checking

### 10.1 Deductive verification and ranking functions

Hoare logic relates preconditions, commands, and postconditions through proof rules (Hoare, 1969). Partial correctness proves that if execution terminates, the postcondition holds. Total correctness additionally proves termination, often through a well-founded variant or ranking function that decreases on every relevant transition.

Automated termination tools search within chosen families of ranking functions or transition invariants. Podelski and Rybalchenko (2004), for example, give a complete synthesis procedure for linear ranking functions for a stated class of linear loops: if a ranking function in that template exists, their method finds one. “Complete” here is relative to the program fragment and linear template. It is not a total procedure for arbitrary programs.

Proof assistants similarly separate theorem checking from universal proof discovery. A kernel can check a concrete termination proof, induction, well-founded recursion argument, or simulation theorem. Undecidability precludes a total effective tactic that produces a correct termination verdict for every arbitrary program, but it does not preclude verified proofs for broad and useful families.

### 10.2 Abstract interpretation

Abstract interpretation computes over an abstract domain that soundly approximates concrete program states. Cousot and Cousot (1977) formulated program analysis as construction or approximation of fixed points in ordered structures. Widening can force convergence of an ascending abstract iteration; the price may be imprecision. A sound analyzer can therefore prove safety or termination when its abstraction is precise enough and return an alarm or unknown result otherwise.

The halting theorem predicts a tradeoff for analyses rich enough to cover arbitrary universal programs: total automatic analysis cannot be simultaneously sound and complete for every nontrivial extensional property. Practical tools choose a point in that design space. They restrict the language, use incomplete domains, accept false alarms, request annotations, impose bounds, or combine these methods. Those choices are not evasions of the theorem; they are explicit specifications of a different procedure.

### 10.3 Model checking

Model checking automatically explores a transition system against a temporal specification. Clarke, Emerson, and Sistla (1986) established an efficient procedure for a branching-time logic over finite-state concurrent systems. Finite-state model checking can return a proof result or counterexample trace because all relevant states are, in principle, exhaustible. Symbolic representations and reductions make much larger systems tractable, though worst-case state growth remains.

Infinite-state model checking uses abstractions, accelerations, invariants, or decidable subclasses. When such a tool returns “unknown,” times out, or analyzes an abstraction, its result must be read according to that contract. The classical theorem constrains universal complete automation; it does not imply that finite-state temporal properties cannot be decided or that verified counterexamples are merely heuristic.

## 11. Probabilistic, Interactive, Quantum, and Hypercomputational Models

### 11.1 Probabilistic computation

A probabilistic Turing machine augments effective transitions with random choices. De Leeuw, Moore, Shannon, and Shapiro (1956) showed that the computability consequences depend on the precise machine and success criterion; their analysis already warns against transferring results across unspecified models. In the standard complexity-theoretic setting—with finite descriptions, computable transition probabilities, bounded error, and a recursive worst-case runtime bound—randomness changes efficiency classes but does not supply a halting oracle. For a fixed input, the error gap can be resolved by effective analysis of a sufficiently large finite probability tree, yielding an effective decision procedure without preserving the original efficiency.

Randomness can generate an individual noncomputable infinite sequence with probability one, but it does not identify a prescribed noncomputable sequence with a usable correctness guarantee. Likewise, a machine whose coin has a noncomputable bias may extract noncomputable information, but that information has entered through the physical constant; it functions as an oracle assumption rather than an ordinary effective random source. Gill's (1977) probabilistic complexity theory studies the resource advantages of randomness within effective computation, not a total decider for \(K\).

### 11.2 Interaction

Interactive proof systems allow a computationally bounded verifier to exchange messages with a prover and use randomness. They can verify claims beyond ordinary NP witness checking under specified completeness and soundness conditions (Goldwasser et al., 1989). Shamir's theorem \(\mathsf{IP}=\mathsf{PSPACE}\) is a major expansion in *efficient verifiability*: polynomial-time randomized interaction verifies exactly the polynomial-space languages under the standard definitions (Shamir, 1992).

This remains a complexity-theoretic result over decidable languages. A party that simply supplies correct halting answers for all programs is an oracle unless an effective sound verification protocol establishes those answers. Finite interaction with an unrestricted source can transmit noncomputable information, but the information source, completeness condition, and verifier's ability to reject false claims must be modeled explicitly. Interaction alone is not a total effective halting decider.

### 11.3 Quantum computation

Deutsch (1985) introduced a universal quantum computing model, and Bernstein and Vazirani (1997) developed quantum Turing machines as a complexity theory. Quantum algorithms can change the resources required for specified problems. Standard quantum computation with finite effective descriptions, computable amplitudes, and effective runtime promises does not decide the classical halting set by a total bounded-error procedure. Its input-output probabilities remain effectively approximable to the precision needed by the promised error gap.

Claims of quantum hypercomputation usually add another resource: exact access to a noncomputable amplitude, infinitely precise measurement, an unbounded energy or time idealization, or an oracle-like physical process. The logical analysis is then conditional: if the added resource returns a noncomputable predicate, the resulting model computes relative to that resource. Whether a physical theory realizes the assumption is separate from the mathematical consequence of assuming it.

### 11.4 Hypercomputation proposals

Hypercomputation is an umbrella for formal models that compute functions beyond ordinary Turing computability. Examples include accelerating machines that perform infinitely many steps in finite external time, machines with exact real-valued parameters, infinite-time machines, and machines operating in proposed spacetime geometries (Copeland, 2002; Ord, 2006). Such models are mathematically analyzable. Some decide the ordinary halting set because their primitive resources exceed those of a Turing machine.

Three boundaries are needed. First, a formal model can be consistent as mathematics without being physically realizable. Second, exact real constants or oracle predicates can encode the target answers in advance. Third, a stronger model generally has its own diagonal halting problem: a machine class capable of deciding ordinary Turing halting need not decide whether arbitrary machines of its own class halt. Davis (2004) emphasizes the gap between a description of super-Turing resources and evidence for a realizable effective procedure. The proper statement is conditional and model-relative, not a universal claim that all conceivable physical theories share one computational ceiling.

## 12. Mechanized Computability and Modern Proof Assistants

Proof assistants now formalize both the negative general theorem and positive instance-specific results. Carneiro (2019) extended Lean's mathlib with partial recursive functions, a universal partial recursive function, and a mechanized proof of halting undecidability. Xu, Zhang, and Urban (2013) mechanized recursive functions, abacus programs, Turing machines, universal computation, and the halting theorem in Isabelle/HOL. Forster, Kirst, and Smolka (2019) examined how undecidability arguments are represented in Coq's constructive type theory, where classical-looking statements can require careful formulation of enumerability and synthetic undecidability.

These developments contribute more than a checked diagonal paragraph. They force encodings, universal evaluators, reductions, logical assumptions, and constructive principles into explicit interfaces. That precision can expose where an informal theorem silently changes machine model or notion of decision. At the same time, a proof assistant's kernel is itself software with a stated logic and trusted computing base. A machine-checked theorem means that a proof term satisfies that kernel's rules under declared axioms; it does not mean the tool decides all semantic properties of all programs.

The Coq verification of the fifth Busy Beaver value illustrates the complementary positive role. A general Busy Beaver function is noncomputable, while one finite value can be supported by a large certificate infrastructure and checked proof (Stérin & The bbchallenge Collaboration, 2025). Formalization therefore sharpens rather than blurs the universal/instance distinction.

## 13. What the Theorem Does—and Does Not—Imply for Verification and AI

For a software system, the theorem excludes a total effective component that accepts every arbitrary program/input pair and always returns the correct eventual-halting bit. If an AI system is implemented as an ordinary effective program, the same statement applies to it. The theorem is representation-neutral among effectively equivalent universal models; changing the program's architecture, training method, or search strategy does not change that quantifier structure.

The theorem does **not** imply any of the following:

- that termination cannot be proved for a particular program;
- that broad restricted languages cannot enforce termination by construction;
- that finite-state or time-bounded systems cannot be exhaustively checked;
- that a sound analyzer cannot resolve many or most cases from a practical distribution;
- that human- or AI-generated invariants, ranking functions, abstractions, and proof scripts lack formal value;
- that an interactive theorem prover cannot check a supplied certificate;
- that a system must guess “halts” or “does not halt” when its procedure has exhausted its licensed inference rules.

An AI system can search for proofs, synthesize ranking functions, propose abstractions, run bounded tests, and coordinate independent checkers. It may substantially enlarge the set of instances resolved within a resource budget. Exact claims should state the coverage: a language fragment, proof template, bound, benchmark distribution, or independently checked certificate. A learned predictor that assigns a probability of halting is an empirical predictor, not a decider, unless it is total and universally correct—which the theorem excludes for arbitrary programs in the standard model.

The best practical reading is contractual. A verification system should declare its model, accepted inputs, resource bounds, soundness guarantee, completeness guarantee if any, and result vocabulary. `verified`, `counterexample`, `bounded-no-event`, and `unresolved` carry different logical content. Preserving those distinctions supports stronger automation because each success has a precise scope.

## 14. Residual-Preserving Partial Procedures

The phrase *residual-preserving partial procedure* names an engineering discipline rather than a new computability class. Its grammar is:

1. Declare a local transition, propagation, or inference rule.
2. Apply the rule while it produces justified progress.
3. Stop when a certificate is obtained or when the rule reaches a fixed point.
4. Preserve the residual state rather than coercing it into a yes-or-no answer.
5. Report the strongest result licensed by the procedure: solved, contradicted, bounded observation, or unresolved under this rule.

For a finite SAT-derived constraint state, a propagation rule may have a simple termination measure—for example, a finite set of candidate values that strictly shrinks on every effective update. When no update applies, the procedure halts locally. A singleton domain may certify a forced choice; an empty domain may certify contradiction; a non-singleton fixed point is a valid result state showing that this propagation rule did not decide the instance. If the experiment's thesis was “one seed always resolves every generated instance,” a reachable non-singleton fixed point is also a finite falsifier of that thesis.

This behavior resembles saturation procedures and abstract-interpretation fixed points. It is deliberately partial in *decision power* even when it is total as an implementation on a finite state space. It does not wait indefinitely for a global answer, and it does not relabel residual uncertainty as divergence or satisfiability. The residual is an explicit output available to a later phase, a stronger rule, branching, an oracle comparison, or human inspection.

This grammar neither solves nor refutes the classical halting theorem. It does not accept an arbitrary program/input pair and decide eventual stopping. It terminates because the local state space or progress measure is declared and finite, and it permits an unresolved result. Its value is precisely the alignment between its claim and its mechanism: stop when the specified rule is exhausted, preserve what remains, and do not infer beyond the certificate.

## 15. Conclusion

The halting problem is a theorem about a precise quantifier pattern: no total effective procedure in the standard model correctly decides eventual halting for every encoded program/input pair. Turing reached this boundary through circle-freeness and symbol production, not through the exact later textbook wording. Church, Kleene, and Post supplied convergent formal accounts of effective calculation; Post and Kleene developed relative structure; Rice extended the reduction logic to nontrivial extensional program properties; and Rado converted halting information into a noncomputable growth function.

The same literature also explains why practical verification remains mathematically substantial. Halting is semidecidable. Bounded execution is decidable. Finite-state model checking is decidable. Restricted termination templates can be complete relative to their fragment. Abstract interpretation can be sound and intentionally incomplete. Proof assistants can check specific proofs and large finite classifications. Probabilistic, interactive, and quantum methods alter resources and verification power without supplying an ordinary halting oracle; hypercomputational models must state the additional resource and inherit new relative boundaries.

The strongest synthesis is therefore procedural: state the machine model, quantifiers, bounds, and allowed results. A local fixed point with preserved residual state does not claim to be a universal decider; it is a correctly specified partial result. The residual-preserving partial-procedure grammar makes that distinction operational. It stops exactly where the declared rule stops carrying information, keeps the remaining structure intact, and leaves subsequent reasoning to earn each additional claim.

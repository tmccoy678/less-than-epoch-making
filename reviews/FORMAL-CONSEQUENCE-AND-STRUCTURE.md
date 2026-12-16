# Formal Consequence, Semantic Consequence, and Structural Interpretation

## Abstract

Formal proof, semantic consequence, and philosophy of mathematics answer
different questions. A derivation establishes that a conclusion follows from
declared premises under specified inference rules. A model-theoretic consequence
establishes that every structure satisfying the premises also satisfies the
conclusion. Soundness and completeness theorems may connect these relations for
a stated logic, but agreement on which sentences follow does not make the
relations identical as definitions or evidence. Formalism, deductivism, and the
several forms of mathematical structuralism then offer different accounts of
what mathematical statements mean or what their objects are. Those accounts are
philosophical interpretations, not additional conclusions silently certified by
a proof checker. This review separates the layers, surveys game and
metamathematical formalism, distinguishes syntactic deductivism from eliminative
structuralism, and maps methodological, ante rem, in re, post rem, and modal
structuralism. It closes with a reporting grammar for machine-checked
mathematics: publish the exact proposition, environment, assumptions, proof
artifact, checker result, and dependency consequence first; state semantic and
metaphysical interpretations separately.

**Keywords:** formal derivation; semantic consequence; formalism; deductivism;
structuralism; ante rem; in re; post rem; modal structuralism; proof assistant;
Lean; soundness; completeness

[References](../references/FORMAL-CONSEQUENCE-REFERENCES.md) ·
[Claim–source map](../claim-maps/FORMAL-CONSEQUENCE-CLAIM-SOURCE-MAP.md) ·
[Theorem matrix](../claim-maps/FORMAL-CONSEQUENCE-THEOREM-MATRIX.md) ·
[Formal supplement](../formal/FORMAL-CONSEQUENCE-LAYERS.md)

## 1. One mathematical sentence, several different questions

Let (L) be a formal language, let Γ be a set of (L)-sentences, and let
φ be an (L)-sentence. Three questions can be asked without changing the
visible formula:

1. **Derivability:** is there a finite derivation of φ from Γ in a specified
   deductive calculus (D)? This is written Γ ⊢ₑ φ.
2. **Semantic consequence:** does every permitted (L)-structure satisfying Γ
   also satisfy φ? This is written Γ ⊨ φ.
3. **Interpretation or ontology:** what, if anything, are the objects,
   structures, or positions over which the mathematics speaks?

The first relation is defined using formal expressions and licensed inference
steps. The second is defined using interpretations and satisfaction in
structures. The third asks how the mathematical language and structures should
be understood philosophically. A derivation can be checked without settling
the third question. Conversely, adopting an ontology does not supply a missing
derivation.

This separation is especially important in machine-checked mathematics. When a
proof assistant accepts a theorem, the strongest immediate report is concrete:
a proof term or compiled declaration has been checked against a formal
environment by a particular trusted kernel. That is substantial evidence for a
derivation in the implemented foundation. It does not by itself say that the
theorem is an uninterpreted game, that abstract structures exist independently,
or that mathematical objects are merely positions in instantiated systems (de
Moura et al., 2015; Avigad et al., 2024).

## 2. Formal derivation: the relation Γ ⊢ φ

A deductive system specifies a language, axioms or assumptions, and rules that
transform earlier formulas into later formulas. A derivation is a finite object
whose steps satisfy those rules. Writing Γ ⊢ₑ φ therefore abbreviates an
existence statement about a derivation in (D); changing the calculus can
change the relation.

This is not merely symbol pushing in the casual sense. The language must specify
well-formed expressions, binding, substitution, definitional equality, and the
admissible use of assumptions. A dependent type theory such as Lean's also
represents propositions as types and proofs as terms. The kernel checks that a
term has the declared type in the current environment. Tactics, automation, and
external search may construct the term, but acceptance ultimately depends on
the kernel's checking relation and the declarations already present in the
environment (de Moura et al., 2015).

Accordingly, a reproducible checked-proof report should identify at least:

- the exact declaration or proposition;
- the imported environment and explicit assumptions;
- the proof or compiled artifact;
- the checker and version or immutable pin;
- the verdict and, where available, hashes of the artifact and verdict; and
- the theorem's actual dependency consequence.

These facts are not administrative decoration. They determine the proposition
that was checked and the relation in which it was checked. A theorem proved
under assumption (A) has type (A\to B); it remains a complete theorem of
that conditional type even when no inhabitant of (A) has yet been supplied.
Calling it “only conditional” can conceal rather than clarify its exact formal
content.

## 3. Semantic consequence: the relation Γ ⊨ φ

Model theory begins with a signature and structures interpreting its
nonlogical symbols. A structure (M) satisfies a sentence φ, written
(M⊨φ), when the recursively defined satisfaction conditions hold. Then

\[
Γ ⊨ φ
\]

means that every permitted structure satisfying every sentence in Γ also
satisfies φ. Equivalently, the class of models of Γ is contained in the
class of models of φ (Hodges, 2026; Tarski, 1936/1983).

This relation makes the interpretation class part of the theorem. If the
signature, logic, or allowed structures change, the semantic consequence claim
may change. A countermodel (M⊨Γ) and (M⊭φ) refutes the stated semantic
consequence. It does not automatically refute every informal argument someone
may have intended, because the translation into the formal signature may have
omitted a relevant relation.

Semantic consequence should not be compressed into “meaning” without its
quantifiers. It is a precise universal statement over a declared model class.
Nor does it by itself decide what models metaphysically are. Standard model
theory can use set-theoretic structures while leaving open whether those sets
are the ultimate subject matter of the mathematics.

## 4. Soundness and completeness connect layers without collapsing them

A deductive system (D) is sound for a semantics when

\[
Γ ⊢_D φ \quad⇒\quad Γ ⊨ φ.
\]

It is complete for that semantics when

\[
Γ ⊨ φ \quad⇒\quad Γ ⊢_D φ.
\]

For classical first-order logic, soundness and completeness yield extensional
agreement: the derivable consequences are exactly the model-theoretic
consequences. This is a bridge theorem relating two independently defined
relations. It is not permission to erase their evidence types. A concrete proof
object witnesses derivability; a model-class argument or theorems connecting
the calculus to that class establish semantic consequence. For stronger or
different logics, the same equivalence may not hold (Hodges, 2026; Paseau &
Leech, 2023).

The bridge also does not settle ontology. If two accounts agree on every
first-order consequence, that agreement shows that they have the same extension
at that level. It does not decide whether structures exist ante rem, only in
instances, by abstraction after instances, or merely as a dispensable manner
of speaking.

## 5. Formalism is a family, not one sentence

“Formalism” names several positions rather than a single doctrine. Rigorous
game formalism specifies primitive symbols, well-formed strings, and proof
rules, and need not assume that numerals refer outside the system. On this
reading, different calculi can legitimately give the same visible symbols
different rules. The formal game and the metatheory that describes the game
must still be distinguished (Weir, 2024).

Metamathematical formalism treats mathematics as establishing claims about
formal systems—for example, that a certain sentence is derivable in Peano
arithmetic. Hilbert's program had a different and more articulated shape: it
distinguished finitary content from ideal mathematics and sought finitary
consistency proofs for ideal methods. It should therefore not be reduced to the
slogan that all mathematics is meaningless symbol manipulation (Hilbert,
1926/1967; Weir, 2024).

The phrase “not about anything” belongs to strong game-formalist readings. It
is not metadata emitted by a formal proof, and it is not a neutral synonym for
machine-checked. A checker verifies a formal relation. Whether that relation is
the whole content of mathematics is a further philosophical claim.

## 6. Deductivism and its exact if–then form

Deductivism reads mathematical statements as claims of deductive consequence.
Rather than taking “2 is prime” at surface value as predicating primeness of an
object, a deductivist reads it approximately as: “the sentence ‘2 is prime’ is
derivable from the axioms of arithmetic.” The governing relation is syntactic,
Γ ⊢ φ (Paseau & Leech, 2023).

This view gives proof a central role and avoids choosing an ontology for the
apparent objects. It also resembles ordinary conditional mathematical speech:
from the group axioms it follows that an identity element is unique. But the
resemblance must not erase scope. Deductivism is a general philosophy about the
content of mathematical assertions, while an individual theorem's conditional
type is a formal fact independent of whether anyone accepts deductivism.

Deductivism is especially close to eliminative structuralism. The former uses
syntactic consequence; the latter commonly uses semantic consequence over all
systems satisfying the relevant axioms. Thus

\[
Γ ⊢ φ
\]

and

\[
∀M\,(M⊨Γ \Rightarrow M⊨φ)
\]

may agree when an appropriate soundness-and-completeness theorem applies, while
still expressing different analyses (Paseau & Leech, 2023).

## 7. Structuralism: method first, metaphysics second

Methodological structuralism studies systems through relations, morphisms, and
invariants while setting aside the intrinsic nature of the elements. It appears
whenever mathematics passes between isomorphic groups, equivalent categories,
different encodings of one relation, or multiple realizations of the natural
numbers and preserves what is invariant. Reck and Schiemer (2024) emphasize
that accepting this method does not by itself commit one to a detailed
metaphysics of structures.

Benacerraf's identification argument supplies a central motivation. Standard
set theory admits multiple set-theoretic realizations of the natural numbers.
The realizations differ in their set membership facts while supporting the same
arithmetic pattern. This suggests that arithmetic depends on positions and
relations in the progression, not on which particular sets occupy the positions
(Benacerraf, 1965).

The methodological claim is powerful and modest:

> If a transformation preserves the specified structure, then the theorem may
> be transported along that preservation map.

It does not yet answer what structures are. Metaphysical structuralisms propose
answers:

### 7.1 Ante rem structuralism

Ante rem (“before the thing”) structuralism treats structures and their places
as existing independently of particular systems that instantiate them.
Shapiro's version understands arithmetic as concerning the natural-number
structure and numbers as positions in it (Shapiro, 1997). This is a
Platonist-flavored, non-eliminative view: structures are part of the ontology.

### 7.2 In re structuralism

In re (“in the thing”) approaches locate structure in concrete or accepted
systems that instantiate it. There is no separately existing structure over and
above all instances in the ante rem sense. Precise versions differ over what
the systems are and how their shared organization is expressed; the label does
not name one settled theory (Reck & Schiemer, 2024).

### 7.3 Post rem structuralism

Post rem (“after the thing”) approaches obtain structures through abstraction
from systems. Russellian approaches may use equivalence classes of isomorphic
systems; Dedekindian abstraction introduces an abstract structure on the basis
of more concrete relational systems. Because the abstraction mechanisms differ,
post rem is not simply another spelling of every eliminative view (Reck &
Schiemer, 2024).

### 7.4 Eliminative and modal structuralism

Eliminative structuralism paraphrases apparent reference to mathematical
objects into general claims about systems satisfying the relevant theory.
Hellman's modal structuralism analyzes mathematics in terms of what would hold
in any possible system of the appropriate kind and supplements the universal
claim with modal existence conditions (Hellman, 1989). It is designed to avoid
commitment to independently existing abstract structures.

The taxonomy therefore has two axes that should not be flattened:

```text
methodological structuralism
  study relations, morphisms, and invariants

metaphysical structuralism
  non-eliminative
    ante rem
    in re or post rem variants
  eliminative
    modal, relativist, or other variants
```

Some authors classify individual positions differently at the boundaries.
Reporting the position's commitments is more reliable than inferring them from
one label.

## 8. What proof assistants establish

Lean and similar systems turn informal mathematical work into explicit formal
declarations that a small checking body can verify. This narrows a real source
of uncertainty: omitted cases, implicit coercions, hidden assumptions, and
invalid inference steps must be represented in a form accepted by the kernel.
Large automation can be useful without enlarging the trusted checking relation
when it ultimately produces a checkable term (de Moura et al., 2015; Avigad et
al., 2024).

A kernel-checked artifact establishes neither more nor less than its formal
type in its environment. It does not automatically establish:

- that the formal statement faithfully captures an earlier informal claim;
- that imported axioms or definitions are appropriate for a proposed
  application;
- that a semantic interpretation is the uniquely intended one;
- that one metaphysical account of mathematical objects is correct;
- that a complexity bound absent from the proposition has been proved; or
- that an accepted child theorem has been linked correctly on a public
  dependency board.

Those are separate obligations, but they must not be used to diminish the
checked theorem that does exist. The correct response is additive: publish the
formal theorem exactly, then state each remaining interpretation, bridge, or
application obligation by name.

## 9. A precise P versus NP example

Suppose a checked environment contains

\[
\textsf{ThreeColorabilityInP} \to \mathbf{P}=\mathbf{NP}.
\]

The conditional is a complete theorem of its stated type. It records a standard
complexity consequence of the NP-completeness of 3-Colourability. It does not
inhabit `ThreeColorabilityInP`; therefore it does not alone prove
\(\mathbf{P}=\mathbf{NP}\). None of this depends on deciding whether graphs exist ante rem,
whether graph structure exists only in instances, or whether graph talk should
be paraphrased modally.

If a separate checked artifact later inhabits `ThreeColorabilityInP`, then the
application of the conditional is an ordinary proof-composition question. The
record should name both declarations, their environment, and the composed
parent artifact or exact missing composition. Calling the children anonymous,
changing their assumptions in prose, or substituting a philosophical discussion
of what the objects “really are” does not answer that finite dependency
question.

The same discipline applies to reductions. A checked reduction theorem states
its function, input language, output language, polynomial bound if present, and
membership equivalence. It should not be summarized only as a “colouring rule”
or “card reader” when the formal source contains exact names and quantifiers.
Metaphor can teach after the proposition is visible; it should not replace the
proposition in the research record.

## 10. Application does not require one settled metaphysics

Taylor's observation that the structure and positions can be clear when the
mathematics is applied identifies another layer. In an application, one supplies
a representation map from a physical, computational, or empirical system into
a mathematical structure and argues that the relevant relations are preserved.
The mathematical theorem then transfers through that bridge.

For example, a tensor may be presented through coordinates in many bases. The
coordinate arrays change under a basis transformation while the tensorial
relation is preserved. One can reason methodologically about invariance, treat
the tensor as an ante rem structural object, locate it in an instantiated
physical system, or abstract it post rem from a class of coordinate
representations. The calculation may be shared across these interpretations.
The interpretive plurality is real, but it does not make the invariant or the
computed consequence subjective.

This is why structural practice can feel compatible with several metaphysical
accounts at once. The practice fixes what must be preserved. The metaphysics
offers accounts of what the preserved structure is. A research paper can make
its representation bridge exact without requiring every contributor to adopt
one ontology.

## 11. Teaching and publication grammar

The following order keeps the evidence visible:

1. **Formal body:** language, definitions, proposition, quantifiers, assumptions,
   and inference environment.
2. **Proof evidence:** proof term or source, checker, pin, verdict, hashes, and
   dependency edge.
3. **Semantic bridge:** model class, interpretation, soundness theorem, and any
   application map.
4. **Structural transport:** morphism or equivalence and the invariant it
   preserves.
5. **Philosophical interpretation:** deductivist, formalist, ante rem, in re,
   post rem, modal, or another explicitly attributed account.

Each later layer may deepen understanding. None may silently rewrite an earlier
one. In particular:

```text
checked derivation
  does not mean uninterpreted game

semantic validity
  does not mean one ontology has been selected

structural invariance
  does not mean structures must exist ante rem

conditional theorem
  does not mean incomplete proof of that conditional

missing application premise
  does not erase the theorem already checked
```

This grammar also improves disagreement. A critic can identify a false premise,
invalid derivation, countermodel, unsound bridge, non-preserved invariant, or
disputed philosophical interpretation. Each objection lands on a named layer
rather than dissolving the whole result into one evaluative label.

## 12. Conclusion

Formal derivation, semantic consequence, structural invariance, and
mathematical ontology are connected but nonidentical. Proof assistants provide
exceptionally strong evidence at the derivation layer. Model theory supplies a
precise account of truth preservation across structures. Soundness and
completeness theorems connect these relations under stated hypotheses.
Structural methodology explains why mathematics transfers across different
realizations. Formalism, deductivism, and structuralist metaphysics then offer
competing interpretations of what that practice means.

The clean research record carries all four layers without allowing one to wear
another's name. State the theorem first. State its checked evidence. State the
semantic and application bridges. Then, if useful, state the philosophy as
philosophy. Mathematics does not become less objective when its interpretations
are separated; its exact invariant becomes easier to see.

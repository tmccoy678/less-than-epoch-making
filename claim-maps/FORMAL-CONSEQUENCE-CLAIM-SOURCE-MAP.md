# Claim–Source Map: Formal Consequence and Structural Interpretation

| ID | Claim | Main source(s) | Source role | Exact boundary |
|---|---|---|---|---|
| FC01 | Γ ⊢ₑ φ states that φ has a derivation from Γ in a specified deductive system (D). | Paseau & Leech (2023); Weir (2024) | Scholarly synthesis | Calculus-relative; not yet a model-theoretic claim. |
| FC02 | Γ ⊨ φ states that every permitted structure satisfying Γ satisfies φ. | Tarski (1936/1983); Hodges (2026) | Primary / scholarly synthesis | Signature and model class must be fixed. |
| FC03 | Soundness maps derivability to semantic consequence. | Hodges (2026); standard logic | Scholarly synthesis | Requires a proved soundness theorem for the stated calculus and semantics. |
| FC04 | Completeness maps semantic consequence to derivability. | Hodges (2026); standard logic | Scholarly synthesis | Holds for classical first-order logic; not universal across logics. |
| FC05 | Extensional agreement of ⊢ and ⊨ does not make their definitions or evidence identical. | Hodges (2026); Paseau & Leech (2023) | Derived synthesis | Philosophical and evidential distinction, not denial of completeness. |
| FC06 | A Lean kernel checks proof terms/declarations against a formal environment. | de Moura et al. (2015); Avigad et al. (2024) | Primary / scholarly | Does not automatically validate the informal formalization bridge. |
| FC07 | Tactics and automation may construct terms without enlarging the trusted checker when the result is kernel-checked. | de Moura et al. (2015) | Primary | Depends on the actual artifact and trust path. |
| FC08 | A checked conditional (A\to B) is a complete theorem of that type even without an inhabitant of (A). | Type-theoretic reading; de Moura et al. (2015) | Derived formal synthesis | Does not by itself establish (A) or (B). |
| FC09 | Game formalism need not assume that mathematical symbols refer outside the formal system. | Weir (2024) | Scholarly taxonomy | One form of formalism, not all formal practice. |
| FC10 | The formal game and its metatheory are different layers. | Weir (2024) | Scholarly taxonomy | The metatheory may carry mathematical commitments. |
| FC11 | Hilbertian formalism distinguishes finitary content and ideal methods and should not be reduced to meaningless symbol manipulation. | Hilbert (1926/1967); Weir (2024) | Primary / scholarly | Historical program has further technical details not reconstructed here. |
| FC12 | Deductivism interprets mathematical assertions as syntactic consequence claims. | Paseau & Leech (2023) | Scholarly taxonomy | Philosophical interpretation, not automatic proof metadata. |
| FC13 | Eliminative structuralism typically interprets mathematical assertions through semantic generalization over structures. | Paseau & Leech (2023); Reck & Schiemer (2024) | Scholarly taxonomy | Individual variants add different existence or modal clauses. |
| FC14 | Methodological structuralism studies relations, morphisms, and invariants while setting aside intrinsic element identity. | Reck & Schiemer (2024) | Scholarly taxonomy | Does not select a metaphysics of structures. |
| FC15 | Multiple set realizations of arithmetic motivate identifying mathematical content with structural position rather than particular set identity. | Benacerraf (1965) | Primary | Motivating argument; later literature disputes its force. |
| FC16 | Ante rem structuralism treats structures as independent of particular exemplifications. | Shapiro (1997); Reck & Schiemer (2024) | Primary / scholarly | Non-eliminative, Platonist-flavored family. |
| FC17 | In re structuralism locates structure in instantiated systems. | Reck & Schiemer (2024) | Scholarly taxonomy | Boundary classifications vary among authors. |
| FC18 | Post rem structuralism obtains structures through abstraction from systems. | Reck & Schiemer (2024) | Scholarly taxonomy | Russellian and Dedekindian abstractions differ. |
| FC19 | Hellman's modal structuralism paraphrases mathematics through claims about possible systems. | Hellman (1989) | Primary | Includes modal existence resources; not mere syntactic deductivism. |
| FC20 | Mathematical practice can be methodologically structural without accepting one structuralist metaphysics. | Reck & Schiemer (2024) | Scholarly synthesis | Compatibility claim, not proof that all metaphysics are equivalent. |
| FC21 | A formal checker does not decide the ontology of mathematical objects. | Resnik (1981, 1997); Shapiro (1997); synthesis | Derived synthesis | It can check formalized claims about an ontology if encoded. |
| FC22 | A checked complexity implication and the inhabitation of its antecedent are separate proof obligations. | Formal typing; standard complexity logic | Derived application | Exact theorem environment remains authoritative. |
| FC23 | Public proof records should name proposition, environment, assumptions, artifact, checker, verdict, and dependency effect. | de Moura et al. (2015); Avigad et al. (2024); reproducibility synthesis | Derived methodology | Concrete repository fields may vary. |
| FC24 | Metaphor may teach but should not replace an exact proposition in a research record. | Synthesis from FC01–FC23 | Editorial method | Does not prohibit plain-language explanation. |
| FC25 | An application requires a representation bridge preserving the relations used by the theorem. | Resnik (1981, 1997); methodological structuralism | Scholarly synthesis | Bridge correctness is domain-specific. |

## Strongest synthesis

```text
kernel acceptance
  ⇒ derivation in the encoded environment
  ⇒ semantic consequence only through an applicable soundness bridge
  ⇒ application only through a faithful representation bridge
  ⇏ one metaphysical interpretation of mathematical objects
```

The converses require their own theorems. A completeness theorem may supply the
semantic-to-syntactic converse for a stated logic. No soundness or completeness
theorem turns ontology into checker output.

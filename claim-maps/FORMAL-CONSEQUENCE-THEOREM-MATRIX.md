# Formal Consequence Theorem and Reporting Matrix

## 1. Layer matrix

| Layer | Exact form | Evidence | Establishes | Does not establish by itself |
|---|---|---|---|---|
| Syntax | φ is well formed in (L) | Parser/elaborator result | Formula belongs to declared language | Derivability or truth |
| Derivation | Γ ⊢ₑ φ | Finite derivation or checked proof term | Consequence under (D)'s rules | Semantic soundness of (D) |
| Satisfaction | (M⊨φ) | Interpretation and satisfaction argument | φ holds in (M) | φ holds in every model |
| Semantic consequence | Γ ⊨ φ | Universal model argument / no countermodel | Every Γ-model is a φ-model | A concrete derivation absent completeness |
| Soundness bridge | Γ ⊢ₑ φ ⇒ Γ ⊨ φ | Metatheorem for (D) and model class | Derivations preserve semantic validity | Completeness |
| Completeness bridge | Γ ⊨ φ ⇒ Γ ⊢ₑ φ | Metatheorem for (D) and model class | Semantic consequences are derivable | Decidability or finite proof search bound |
| Structural transport | (F) preserves invariant (I) | Isomorphism, morphism, reduction, equivalence | (I)-relative transport | Preservation of properties outside (I) |
| Application | representation (r:S\to M) preserves required relations | Domain-specific bridge | Theorem applies to represented system | One ultimate ontology |
| Metaphysical interpretation | ante rem, in re, post rem, eliminative/modal | Philosophical argument | An account of mathematical subject matter | A new derivation unless formalized separately |

## 2. Machine-checking matrix

| Recorded fact | Strong positive statement | Residual question |
|---|---|---|
| Source elaborates | The declaration is well-formed in the imported environment. | Was the intended informal claim formalized faithfully? |
| Kernel accepts proof term | The declaration has a checked derivation in that environment. | Which axioms and imported theorems occur in the dependency closure? |
| Build is reproducible at pin | The checked result can be regenerated under the named toolchain and source state. | Does a later toolchain preserve the result? |
| Theorem has type (A\to B) | The implication from (A) to (B) is proved. | Is (A) inhabited in the same compatible environment? |
| Theorem has type (A) and another has type (A\to B) | The two artifacts supply the logical ingredients for (B). | Is the composition artifact required, present, and checked? |
| Complexity bound appears in theorem | The encoded bound has been proved under its assumptions. | Does the encoding measure match the intended application size? |
| No complexity bound appears | No complexity classification follows merely from acceptance. | Add algorithm, representation, termination, and cost theorems. |

## 3. Structuralist taxonomy matrix

| Position | Primary commitment | Typical reading of arithmetic | Compatible methodological practice | Not implied by |
|---|---|---|---|---|
| Methodological structuralism | Study relations, morphisms, invariants | Work up to structure-preserving equivalence | Yes | One ontology |
| Ante rem | Structures exist independently of exemplifications | Numbers are positions in an abstract natural-number structure | Yes | Isomorphism invariance alone |
| In re | Structure exists in instantiated systems | Arithmetic concerns systems exhibiting the progression | Yes | One formal derivation |
| Post rem | Structures arise through abstraction from systems | Abstract the common progression after instances | Yes | One canonical abstraction mechanism |
| Eliminative/modal | Paraphrase object talk through all possible suitable systems | What must hold in any possible natural-number system | Yes | Syntactic deductivism without modal bridge |
| Game formalism | Rules over formal expressions need no external reference | Arithmetic is a specified calculus | Sometimes | Use of a proof assistant alone |
| Deductivism | Mathematical assertion expresses derivability from axioms | Arithmetic theorem says its sentence follows from arithmetic axioms | Sometimes | Semantic consequence alone |

## 4. Cheapest falsification checks

| Proposed claim | Cheapest decisive check |
|---|---|
| “The checker proved the informal English claim.” | Compare the exact formal declaration, definitions, and quantifiers with the English claim. |
| “Kernel acceptance proves semantic validity.” | Identify the soundness theorem and its assumptions for this calculus and semantics. |
| “Γ ⊨ φ gives a derivation.” | Identify an applicable completeness theorem or produce the derivation. |
| “This formal proof shows mathematics refers to nothing.” | Ask where that ontological conclusion occurs in the theorem type or metatheory. |
| “Structural reasoning entails ante rem structures.” | Exhibit why the invariant cannot be interpreted in re, post rem, or eliminatively. |
| “The conditional theorem is incomplete.” | Read its exact type; distinguish proving (A\to B) from proving (A). |
| “The proved child does not affect the parent.” | Name the parent proposition and mechanically inspect the dependency/composition edge. |
| “Plain language is sufficient public provenance.” | Try to recover exact proposition, assumptions, proof identity, checker pin, and verdict from the prose alone. |

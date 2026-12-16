# Formal Supplement: Consequence Layers

This supplement fixes the types used by the accompanying scholarly review. It
is a mathematical specification, not a machine-checked artifact.

## 1. Declared objects

Let:

- (L) be a formal language;
- Γ be a set of (L)-sentences;
- φ be an (L)-sentence;
- (D) be a deductive calculus over (L);
- ℳ be a declared class of (L)-structures;
- `Derivation(D, Γ, φ)` be the type or set of finite (D)-derivations of
  φ from Γ; and
- (M⊨φ) be the satisfaction relation for (M∈ℳ).

Define:

\[
Γ⊢_Dφ \;:\!\iff\; \operatorname{Derivation}(D,Γ,φ)\neq∅
\]

and

\[
Γ⊨_ℳφ \;:\!\iff\;
∀M∈ℳ\;\bigl((∀γ∈Γ,\;M⊨γ)\Rightarrow M⊨φ\bigr).
\]

The two definitions quantify over different witnesses: formal derivations and
interpreted structures.

## 2. Bridge obligations

Soundness is the proposition

\[
\operatorname{Sound}(D,ℳ) \;:\!\iff\;
∀Γ,φ\;(Γ⊢_Dφ\RightarrowΓ⊨_ℳφ).
\]

Completeness is the proposition

\[
\operatorname{Complete}(D,ℳ) \;:\!\iff\;
∀Γ,φ\;(Γ⊨_ℳφ\RightarrowΓ⊢_Dφ).
\]

Even if both hold, the witness types remain distinct. A derivation is not a
structure, and a universal model argument is not a derivation. The metatheorems
show extensional agreement of the consequence relations.

## 3. Kernel acceptance

Let (E) be a proof-assistant environment and (K) its checker. Write

\[
K(E,t,φ)=\mathsf{accept}
\]

when (K) verifies that proof term (t) has type φ in (E). The immediate
evidence is

\[
t :_E φ.
\]

To infer model-theoretic consequence, add a theorem connecting (E)'s formal
judgment to a declared semantics. To infer an applied result, add a faithful
representation from the application system into that semantics. Neither bridge
is generated merely by writing `accept`.

## 4. Conditional composition

Given checked terms

\[
f :_E A\to B
\qquad\text{and}\qquad
a :_E A,
\]

ordinary application yields

\[
f(a) :_E B.
\]

Before (a) is available, (f) is nevertheless a complete inhabitant of
(A\to B). The missing premise and the proved implication are separate entries
in a dependency ledger.

## 5. Structural transport

Let (X) and (Y) be systems and (F:X\to Y) preserve a declared family of
relations (R). A theorem invariant under (R)-preserving maps may be
transported along (F). The transport theorem establishes only properties in
its invariant family. It does not decide whether the shared structure exists
ante rem, in the systems, after abstraction from them, or through a modal
paraphrase.

## 6. Publication normal form

For a checked mathematical claim, publish the tuple

\[
(\text{proposition},\text{environment},\text{assumptions},\text{artifact},
\text{checker pin},\text{verdict},\text{dependency effect}).
\]

Then publish semantic, application, and philosophical bridges as separately
typed claims. This ordering preserves every interpretation while preventing an
interpretation from replacing the checked body.

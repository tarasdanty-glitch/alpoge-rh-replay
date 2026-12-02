# Singular minors under a weight of positive type

This note explains
[`New.card_mul_sum_det_eq_zero_le`](../src/New/Spanning/SecondMoment/PositiveType.lean#L158), the
counting lemma of `PositiveType.lean`, and the one place where the spanning argument uses it: the
bound on the elements that are not open in
[`MomentBounds.lean`](../src/New/Spanning/Unfolding/MomentBounds.lean#L333). Line numbers are at
commit `3c375647`. Names below omit the prefix `New.`.

## The setting

`G` is a finite group and `k` a field with `q` elements. A function `Θ : G → ℝ` is of *positive type*
if `Θ (a⁻¹ b) = ⟪u a, u b⟫` for some vectors `u a` of a complex inner product space `H`. Write
`Θ(T) = ∑_{s ∈ T} Θ s` for the mass of a set `T ⊆ G`. A matrix representation `π : G → GL n k` comes
with its contragredient `π' s = (π sᵀ)⁻¹`
([`invTransposeGL`](../src/Lib/General/LinearAlgebra/IntegralLattices.lean#L302)).

## The statement

Take two `n × m` matrices `A₀`, `A₁` over `k`, a weight `Θ ≥ 0` of positive type and `Y ≥ 0`. Suppose
that for every nonzero `v ∈ kᵐ`:

- the `s` with `π s` fixing `A₀ v` have mass at most `Y`, and
- the `s` with `π' s` fixing `A₁ v` have mass at most `Y`.

Then

$$
q \cdot \Theta\{s : \det(A_1^{\mathsf T}\,\pi(s)\,A_0) = 0\} \;\le\; 2\,\Theta(G) + q^{|m|}\sqrt{q^{|n|}}\;Y .
$$

So if the stabilisers are light compared with `Θ(G) / q^{|m| + |n|/2}`, the `m × m` "minor"
`A₁ᵀ π(s) A₀` is singular on a share of mass of order `1/q`. With `Θ ≡ 1` (take all `u a` equal) this
is a statement about counting group elements: few `s` make the minor singular when no nonzero vector
has a large stabiliser.

## The proof

1. **Kernels and characters.** Fix a primitive additive character `ψ` of `k`. For `Z = A₁ᵀ π(s) A₀`,
   the mean over `v ∈ kᵐ` of `ψ(yᵀ Z v)` is `1` if `y` is in the left kernel of `Z` and `0` otherwise.
   A singular `Z` has at least `q` vectors in its left kernel
   ([`card_le_card_filter_vecMul_eq_zero`](../src/New/Spanning/SecondMoment/PositiveType.lean#L145):
   the multiples of one nonzero kernel vector). Hence `q · Θ{det Z = 0}` is at most
   `∑_y 𝔼_v Re ∑_s ψ(yᵀ Z(s) v) Θ s`.
2. **The axes.** If `y = 0` or `v = 0` the character is `1`, so the inner sum is `Θ(G)`. The `y = 0`
   row contributes `Θ(G)` once; the `v = 0` column contributes `q^{|m|}` terms each weighted by the
   mean `1 / q^{|m|}`, so `Θ(G)` again. That is the `2 Θ(G)`.
3. **Off the axes: one Cauchy–Schwarz.**
   [`re_sum_addChar_dotProduct_mul_le`](../src/New/Spanning/SecondMoment/PositiveType.lean#L108)
   writes `yᵀ Z(s) v = (A₁ y) · π(s)(A₀ v)` and bounds `Re ∑_s ψ(x · π(s) z) Θ s` by
   `√(q^{|n|}) Y` when the stabilisers of `x` under `π'` and of `z` under `π` both have mass at most
   `Y`. The proof builds two vectors in `L²(kⁿ) ⊗ H`:
   - `X₁ = ∑_a c(π' a x) ⊗ u a`, where `c(w)` is the Fourier vector `ζ ↦ ψ(−w·ζ)/√(q^{|n|})`;
     these are orthonormal
     ([`orthonormal_addChar_div_sqrt`](../src/New/Spanning/SecondMoment/PositiveType.lean#L78));
   - `X₀ = ∑_a e(π a z) ⊗ u a`, with `e` the standard basis.

   Their inner product only depends on `a⁻¹ b`
   ([`inner_addChar_invTranspose_smul_single`](../src/New/Spanning/SecondMoment/PositiveType.lean#L95)),
   so `⟪X₁, X₀⟫ = |G| ∑_s ψ(x · π(s) z) Θ s / √(q^{|n|})`
   ([`inner_sum_sum_eq_card_mul`](../src/New/Spanning/SecondMoment/PositiveType.lean#L52)). The squared
   norms are `|G|` times the stabiliser masses
   ([`norm_sq_sum_tmul_eq_card_mul_sum`](../src/New/Spanning/SecondMoment/PositiveType.lean#L64)),
   because an orthonormal family makes the inner product of two terms vanish unless the two
   translates of the vector agree. Then `2 Re⟪X₁, X₀⟫ ≤ ‖X₁‖² + ‖X₀‖² ≤ 2 |G| Y`.

   There are at most `q^{|m|}` values of `y`, each with mean over `v` at most `√(q^{|n|}) Y`, which
   gives the second term.

Positivity of type is used only in step 3: it is what makes `Θ` a Gram function, so that the
weighted sum becomes an inner product of two explicit vectors.

## Where it is used

[`sum_leadingMinor_eq_zero_le`](../src/New/Spanning/Unfolding/MomentBounds.lean#L333) applies the
lemma with `π` the reduction of the group modulo a chosen place `w` above `p₀` (so `q = p₀`), `A₀ = e`
the first `l` frame vectors and `A₁ = J e` their linear forms under the split Gram matrix. Then
`det(A₁ᵀ π(s) A₀)` is the leading minor `δ_l` of the frame Gram matrix of `s`. The hypothesis is a
stabiliser bound `Y = Θ(Γ) / b^{6k}` for frame vectors modulo `w` or its conjugate, and
[`levelPrime_pow_mul_sqrt_le`](../src/New/Spanning/Unfolding/MomentBounds.lean#L311) checks
`p₀^{l + r/2} ≤ b^{6k}` from `p₀ ≤ b¹¹`, `r = 2ϱ + k + 1` and `2000 n ≤ k`
([`thousand_mul_le_k`](../src/New/Spanning/Unfolding/Setup.lean#L159)). With `p₀ ≥ b¹⁰`
([`le_levelPrime`](../src/New/Spanning/Unfolding/Setup.lean#L96)) this gives
mass at most `3 Θ(Γ) / b¹⁰` for each `l`.

[`sum_not_isOpenElement_le`](../src/New/Spanning/Unfolding/MomentBounds.lean#L402) sums over the
`n = ϱ + 1` leading minors: an element that is not open has some vanishing `δ_l`, so these elements
carry at most `3 n Θ(Γ) / b¹⁰ ≤ Θ(Γ) / b⁴`, using `n ≤ b` and `3 ≤ b⁵`. This feeds the second-moment bound
[`sum_secondMoment_le`](../src/New/Spanning/Unfolding/MomentBounds.lean#L444),
`∑ ‖P_s‖² ≤ (1 + 9 b⁻⁴) 𝒟_main`, where `Θ s = ‖P_s‖²` is assumed to be of positive type.

## What the note does not claim

The exponents `6k`, `10` and `4` are those of the source; this note does not ask whether they are
optimal. `FewTranslates.lean` imports this file but does not use the lemma.

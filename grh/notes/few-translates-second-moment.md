# Few translates fill: the second-moment argument behind Theorem B

This note explains the abstract linear algebra of
[`FewTranslates.lean`](../src/New/Spanning/SecondMoment/FewTranslates.lean): how a second-moment
bound for the operators `B* s B` forces a few translates `s B` to span almost all of a target. It is
the engine of Theorem B (`Data.enough_forms`). The note `theorem-b-ramification-and-spanning.md`
starts from the conclusion of this file for the Poincaré map; this note explains where that
conclusion comes from. Line numbers are at commit `3c375647`. Names omit the prefix `New.`.

## The setting

`S` and `T` are finite-dimensional complex inner product spaces, `B : S → T` is linear, and a finite
group `Γ` acts unitarily on `T` by `ρ`. `pr₀` is the orthogonal projection onto a `Γ`-stable subspace
`T₀`, so `pr₀` commutes with every `ρ s`. All norms of linear maps are Hilbert–Schmidt norms
([`hilbertSchmidtNorm`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L72)):
`‖A‖² = ∑ ‖A bᵢ‖²` over an orthonormal basis, and `‖pr_U‖² = dim U` for an orthogonal projection
([`hilbertSchmidtNorm_orthoProj_sq`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L130)).

Two hypotheses:

- **Near isometry** ([`IsNearIsometry`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L158)):
  `‖pr₀ B pr_U‖² ≥ dim U − ε dim S` for every subspace `U` of `S`. It follows from
  `‖B* pr₀ B − 1‖² ≤ ε² dim S` by one Cauchy–Schwarz
  ([`isNearIsometry_of_hilbertSchmidtNorm_le`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L164)),
  and survives composing with a projection that loses little
  ([`IsNearIsometry.proj_comp`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L246)).
- **Second moment:** `dim T₀ · ∑_s ‖B* ρ(s) B‖² ≤ |Γ| (1 + ε) (dim S)²`.

The second hypothesis says the moment is nearly as small as it can be. (A remark of this note, not
a lemma of the file: taking `W = T₀` in step 2 below and using the near isometry for `U = S` gives
`dim T₀ · ∑_s ‖B* ρ(s) B‖² ≥ |Γ| (1 − ε)² (dim S)²`, a Welch-type lower bound.)

## Step 1: `s ↦ ‖B* ρ(s) B‖²` has positive type

Put `X_s = ρ(s) B`. In the Hilbert–Schmidt inner product, `⟪X_s X_s*, X_t X_t*⟫ = tr(X_s X_s* X_t X_t*)
= ‖X_s* X_t‖² = ‖B* ρ(s⁻¹ t) B‖²`
([`inner_hilbertSchmidtVector_translate`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L274)).
So the vectors `X_s X_s*` have a Gram function of `s⁻¹ t`, and
`‖∑_s X_s X_s*‖² = |Γ| ∑_s ‖B* ρ(s) B‖²` by
[`inner_sum_sum_eq_card_mul`](../src/New/Spanning/SecondMoment/PositiveType.lean#L52). The same
positivity is assumed for the operators `P_s` in `MomentBounds.lean`; the note
`singular-minors-positive-type.md` explains its other use.

## Step 2: one translate spreads

For a subspace `W ⊆ T`, `‖pr_W X_s‖² = Re⟪pr_W, X_s X_s*⟫`
([`hilbertSchmidtNorm_orthoProj_comp_sq`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L147)).
Summing over `s` and applying Cauchy–Schwarz against `‖pr_W‖² = dim W` gives
([`sq_sum_hilbertSchmidtNorm_orthoProj_comp_le`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L295))

$$
\Big(\sum_s \|\mathrm{pr}_W\,\rho(s)B\|^2\Big)^2 \le \dim W\cdot|\Gamma|\sum_s\|B^*\rho(s)B\|^2 .
$$

[`isSpread_of_second_moment`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L327) takes
`W ⊆ T₀` with `dim W = α dim T₀`. The right side is then at most `α (1 + ε) (|Γ| dim S)²`, and
`α (1 + ε) ≤ ((α + 1 + ε)/2)²` (AM–GM). So some `s` has

$$
\|\mathrm{pr}_W\,\rho(s)B\|^2 \le \tfrac{\alpha+1+\varepsilon}{2}\,\dim S .
$$

On the preimage `W'` of `W` under `pr₀ ρ(s) B`, the maps `ρ(s) pr₀ B` and `pr_W ρ(s) B` agree (here
`pr₀` commuting with `ρ(s)` is used), and `ρ(s)` is an isometry, so
`‖pr₀ B pr_{W'}‖ ≤ ‖pr_W ρ(s) B‖`. The near isometry on `U = W'` gives
`dim W' − ε dim S ≤ (α + 1 + ε)/2 · dim S`, that is

$$
\dim W' \le \Big(\tfrac{1+\alpha}{2} + \tfrac32\varepsilon\Big)\dim S .
$$

This is the property [`IsSpread`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L48) with error
`3ε/2`: every subspace of the target has, under some translate, a preimage of at most about the
average of its share and `1`.

## Step 3: greedy covering

Write `V = S`, and let `F` be the span of the images chosen so far. Adding `range(B s)` raises
`dim F` by `dim V − dim B_s⁻¹F`
([`finrank_sup_range_add_finrank_comap`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L399)).
If `F` misses a share `u = 1 − α > 16ε` of `W`, then `3ε/2 < (3/32) u` and the spreading `s` adds at
least `(1/2 − 3/32) u dim V ≥ (2/5) u dim V` dimensions. So the codimension is multiplied by at most
`1 − rate`, with `rate = 2 dim V / (5 dim W)`
([`IsSpread.exists_codim_le`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L413)). After `l`
steps the missing share is at most `max(16ε, exp(−l · rate))`
([`IsSpread.exists_codim_le_max`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L447)). Stopping
at the first `l` with `l · rate ≥ log(1/(16ε))` gives
[`IsSpread.exists_few_le_finrank_iSup_range`](../src/New/Spanning/SecondMoment/FewTranslates.lean#L492):
for `0 < ε < 1/16`, at most `#t` maps with

$$
\#t\cdot\dim V \le \tfrac52\big(1+\log\tfrac{1}{16\varepsilon}\big)\dim W
$$

span at least `(1 − 16ε) dim W`.

## Where it is used

- [`Data.isSpread_goodPoincare`](../src/New/Spanning/SecondMoment/SpanningTheorem.lean#L337) applies
  step 2 to the scaled Poincaré map, with `ρ` the action of `D.chosenGL` on forms, `pr₀` the central
  idempotent `e₀` onto the target, and both error terms relaxed to `ε = (8b²)⁻¹`. The second-moment
  hypothesis comes, through `Unfolding/Moments.lean`, from `MomentBounds.sum_secondMoment_le` (error
  `9 b⁻⁴`) and the target-dimension
  estimate.
- [`exists_le_finrank_iSup_range_normalizedPoincare`](../src/New/Reduction/ShortAndEnough.lean#L357)
  applies step 3 with `16ε = 2/b²`, bounds `(5/2)(1 + log(b²/2))` by `5 log(1 + 2b²)`, and loses a
  further `2/b²` when it restricts to ramified source forms. Hence Theorem B's
  `(1 − 4/b²) dim W` and `5 dim W log(1 + 2b²)`.

## What the note does not claim

The literature pointers (Welch 1974 for second-moment rank bounds, Wolsey 1982 for greedy covering)
are the file's own. The Welch-type lower bound above is derived in this note and is not stated in
Lean.

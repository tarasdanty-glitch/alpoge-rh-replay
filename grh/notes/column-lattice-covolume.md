# The lattice of columns has covolume at least one

This note explains
[`Filling.exists_isAddFundamentalDomain_columnLattice`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L246):
the tuples of vectors of `Λ ∩ X₀`, seen at the infinite places, form a lattice whose fundamental
domain has volume at least `1`. The interesting step is a parity fact about traces in a CM field
that contains `i`. Line numbers are at commit `3c375647`. Names omit the prefix `New.Filling.`.

## The setting

`E` is a CM field with a chosen complex embedding `Φ v` at each infinite place `v`, and `E` has a
primitive `5040`-th root of unity (`HasPrimitiveRoot5040`), so in particular a square root `i` of
`−1`. `X₀ = E^κ` is the positive definite part of the hermitian space, `c` is a class of its definite
unitary group, and `Λ` is the lattice of `c`. A matrix `q` with `|ι|` columns in `X₀` has its columns
in `Λ` when `classCoordX₀ c · q` is integral at every finite place
([`integralColumns`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L79)).

[`columnLattice ι c`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L87) is the image of
these matrices under
[`conjColumnsAtInfinity`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L45), which sends
`q` to the conjugates `conj(Φ v (q a l))`, one complex number for each place `v`, column `l` and
row `a`. It sits in `ℂ^{places × ι × κ}`, a real space with the standard basis `{1, I}` in each
coordinate.

## The statement

`columnLattice ι c` has a measurable fundamental domain `D` with `1 ≤ vol D < ∞`.

## The proof

1. **It is a lattice.**
   - *Discrete* (the `DiscreteTopology` instance at
     [line 126](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L126)): if every column has
     squared length below `1` at every place, the columns vanish (`col_eq_zero_of_norm_lt_one`), so
     a neighbourhood of `0` meets the lattice only in `0`.
   - *Spanning*
     ([`span_columnLattice`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L156)): every
     matrix over `E` has a nonzero integer multiple with columns in `Λ` (clear the finitely many
     denominators), and `E` is dense in the product of its complex places
     ([`denseRange_conjColumnsAtInfinity`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L65)).
     A real subspace that contains a dense set and is closed is everything.
2. **Hermitian products are algebraic integers.**
   [`isIntegral_conjTranspose_mul`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L108): if
   `q`, `q'` have columns in `Λ`, the entries of `qᴴ q'` are algebraic integers, because `Λ` is
   unimodular for the hermitian form (`gram_classCoordX₀`, `isUnimodular_latticeMiddle`).
3. **The euclidean product is half a trace.** In the real coordinates, the euclidean product of the
   points of `q` and `q'` is `∑_v Re Φ v (x)` with `x = ∑_l (qᴴ q')_{ll}`. For a CM field,
   `∑_v Re Φ v (x) = Tr_{E/ℚ}(x) / 2`.
4. **The parity step.**
   [`exists_int_eq_sum_re`](../src/New/Spanning/RemainingTerms/ColumnLattice.lean#L188): for an
   algebraic integer `x`, `Tr(x)` is even. Put `p = Tr(x)` and `q = Tr(i x)`, both integers. At each
   place take the embedding that sends `i` to `I` and let `t` be the sum of the images of `x`. Then
   `t` is an algebraic integer, and `t = (p − q I) / 2`. So `|t|² = (p² + q²) / 4` is a rational
   algebraic integer, hence an integer, so `p² + q² ≡ 0 (mod 4)`. Squares are `0` or `1` mod `4`,
   so `p` and `q` are even.
5. **Covolume.** A lattice whose euclidean products are integers has a Gram matrix with integer
   entries and nonzero determinant, so its covolume `√|det Gram|` is at least `1`
   ([`exists_isAddFundamentalDomain_of_integral`](../src/Lib/General/NumberTheory/LatticeCovolumes.lean#L752),
   applied with the standard basis, whose fundamental domain has volume `1`).

**Why `i` is needed.** Without `i ∈ E` step 4 fails. In `ℚ(√−3)`, `ω = (−1 + √−3)/2` is an algebraic
integer with `Tr ω = −1`, so `Re Φ(ω) = −1/2`. (This example is the note's, not the file's.) The
hypothesis `HasPrimitiveRoot5040 E` supplies `i` because `4 ∣ 5040`.

## Where it is used

[`tsum_schurIntegral_le`](../src/New/Spanning/RemainingTerms/SchurOrbit.lean#L799) bounds one factor
of Schur's test over the orbit of a term. It integrates in stages over the shifts with parameter in
the fundamental domain `D` of `columnLattice (Fin (min ϱ j)) c`. On each coset the mean of the
weights is bounded by the integral of a kernel divided by `vol D`, and `vol D ≥ 1` lets the proof
drop that division (`le_mul_of_one_le_left'` with `hD_vol`).

## What the note does not claim

The note does not check how tight the bound `vol D ≥ 1` is for the lattices that occur; the proof
uses only the lower bound.

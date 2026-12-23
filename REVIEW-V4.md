# Review of the version 4 revision

Section 9 adds Theorems 5 and 6 relative to 659dfb2. Please check the proof independently of the numerical tests. No priority claim is intended.

1. Derive the polynomial from the proposed coordinates. Check both signs at the isolating endpoints and the reduction modulo 17 for rational parameters. Check separately that no denominator vanishes.
2. Verify both ranks, affine spans and exact equality of the field, including after rescaling. The minimal version omits the axial − row. In the order of the enlarged checker the length matrix at z = 1 should be

   | A / B | ++ | +- | -+ | -- |
   |---|---:|---:|---:|---:|
   | axial + | 4 | 4 | 6 | 6 |
   | axial − | 6 | 6 | 4 | 4 |
   | ++ | 1 | 7 | 4 | 8 |
   | +- | 7 | 1 | 8 | 4 |
   | -+ | 4 | 8 | 1 | 7 |
   | -- | 8 | 4 | 7 | 1 |

3. Recompute the discriminants at 0 and 1. The specialization at 0 is used only for the discriminant polynomial. It is not a geometric instance. Check the leading coefficient factor for the nonmonic cubic.
4. Audit the prime argument, including multiplicities, finite exclusions, lift modulo the prime squared and the simultaneous approximation near 1. Check that a fresh odd valuation distinguishes fields up to isomorphism.
5. Compare with the obstruction for Example 9.1. It applies to that example alone. Do not infer realization of all totally real cubic fields with integer lengths.

Run `python3 -I checks/verify_4_cubic.py` for the finite controls. The Lean proof of infinitude is independent of these computations. The finite check computes all 45 squared distances on the enlarged set, tests the reduced configuration and executes 25 steps of prime lifting. The initial sample and the prime-lifting sample both begin at z = 1.

## Formal claims

- `IntegerCubic.integer_example` proves unconditional existence of the minimal configuration for one cubic field. It uses `degree_at_one` and `geometry`.
- `geometry` proves both sizes, affine spans, defects, field equality and the possible edge squares for a rational parameter and a positive root with positive second scale. `scaled` verifies each edge under denominator clearing.
- `factor` checks the displayed polynomial identity. The degree-12 factor is not assumed irreducible.
- `IntegerCubic.infinitely_many` is the unconditional sequence theorem. Inspect its full type in `DistanceFields/CubicInfinite.lean` or the corresponding #check in `logs/v4-verify.txt`. Each pair of distinct indices excludes all ring equivalences. The construction uses a homogeneous discriminant and an explicit lift in place of the general Chinese remainder argument. The optional enlargement and the Ivory interpretation remain written proofs.
- Check the factor called R in Section 9 against `hh x 1` in CubicPrimes. The integral Bézout identity is proved by expansion. No irreducibility assumption on R or trusted external arithmetic is needed. Section 10 describes how the parameter selection differs from Section 9. The third root is negative and supplies no real configuration in these coordinates.

## Changes after review

The previous six-by-four statement was sharpened by deleting one axial point. The horizontal side of B alone generates the field through its squared length. Section 5 now explains finite extraction by a basis of evaluations. Section 9 spells out the exceptional primes, denominator and valuation steps. For the rectangle mechanism the manuscript now cites the classification of Kovalev and Orevkov. For unfolding it limits historical attribution to the abstracts. No exhaustive priority claim is made.

## Review after e4fa176

The earlier review predates Theorem 6. Check the new argument independently.

1. In `PlanarRank`, verify the five-point interpolation branch. In `PlanarMetric`, check the order of triangle reconstruction. Neither set has a finiteness or disjointness hypothesis.
2. In `PlanarBound`, verify rationality of the line parameter and the choice of a nonzero determinant before division. Check both inclusions for the generated field and the conclusion in degree four.
3. In `PlanarSharp`, check all rational axis points and the independent square classes. The finite truncation is on paper. The comparison using Kovalev and Orevkov is independent of the Lean proof.
4. For Theorem 5, distinguish the positivity in `Paper.theorem_5` from the separate size inequality and the conditional edge set at z = 1 in `CubicEdges`. Check the hypotheses against `root_one` and the positive scales.
5. Recompute the cyclic example and compare with `checks/verify_5_planar.py`. This example is a written proof. Review the scope of the Stachel and Maehara–Ota–Tokushige references and the distinction between integer lengths and rational squares.

The audit lists 55 declarations. The replay covers 26 package modules. The earlier review's theorem count and assessment apply only to e4fa176.

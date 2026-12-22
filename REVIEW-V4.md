# Review of the version 4 draft

The mathematical change from 659dfb2 is Theorem 5 in Section 9. Please check the proof independently of the numerical tests. No priority claim is intended.

1. Derive the polynomial from the proposed coordinates. Check both signs at the isolating endpoints and the reduction modulo 17 for rational parameters. Check separately that no denominator vanishes.
2. Verify both ranks, affine spans and exact equality of the field, including after rescaling. In the order of the checker the length matrix at z = 1 should be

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

Run `python3 -I checks/verify_4_cubic.py` for the finite controls. The proof for infinitely many fields is written and has no Lean declaration.

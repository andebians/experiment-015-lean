# Experiment 015 · Sharp degree bounds for fields of squared distances in complete bipartite configurations

**Working draft 2 · 21 December 2026** · [Paper](015.pdf) · [LaTeX](015.tex) · [Lean proofs](DistanceFields.lean) · [Local checks](logs/replay.log) · [Review of draft 1](reviews/Review-015-Claude.md) · [Review request](REVIEW.md)

## Question and answer

Suppose two sets each affinely span Euclidean r-space and all squared distances between the sets are rational. Which field can the squared distances of the whole configuration generate?

Let δ count the independent polynomials of degree at most two vanishing on a set. If δ = 1 on the first set, the field is a **totally real number field of degree at most 1 + min(r, δ)**, with δ taken on the second set. Conversely **every totally real number field within this bound occurs**, for finite sets. If δ ≥ 2 on both sets there is no such bound: the field can contain transcendental numbers. In the plane, two regular hexagons with integer cross-distances 7, 13 and 17 realise a quadratic field.

Sections 2 to 4 prove the bound and total realness, Section 5 the converse, Section 6 gives an explicit family, Section 7 the examples with two defects of two. Section 10 states what Lean covers. This paper grew out of the work on [008](https://certxiv.org/abs/certxiv:2612.00060v5) and does not resolve the seven-anchor question there. Whether degree three occurs at ranks (5,4) with rational cross-distances themselves remains open; the explicit cubic example of Section 9 cannot do it, by an obstruction modulo 16.

## Changes in draft 2

Draft 2 answers the [review of draft 1](reviews/Review-015-Claude.md), which found no mathematical error and asked for major revisions of exposition, attribution and coverage.

- New: total realness (Lemma 3.2, Proposition 3.4), the converse (Theorem 2, Section 5), unboundedness for two defects of at least two (Theorem 3, Section 7), and the remark that no cross-distance of the cubic example is rational.
- The proof of the second rank bound is written out in the one-point form that `DistanceFields.specialization` formalises (Proposition 4.1). All other proofs are stated as numbered lemmas with full arguments.
- The full-rank case is attributed to Schönemann and Gold. Bolker and Roth, Whiteley, Connelly, Gortler and Theran, Maehara and Tokushige, Dixon, and Jackson and Owen are cited and compared.
- The former Theorem 3 is now Example 9.1. The radii of Section 8 no longer share a letter with the dimension.
- Lean: `Hexagons.count` (each cross-value occurs twelve times) and `DistanceFields.pencil_real` (the real-root lemma, in real and imaginary parts) are new. Section 10 has a coverage table.
- Checks: `sharp.py` now verifies the geometry of the explicit family in the number field, the thinning ranks and the products with the grid used in the paper. `hexagons.py` checks collinearity numerically and counts square classes. `fields.py` is new.

Not done: the author line is unchanged, and the full texts of Schönemann, Gold, Bolker and Roth, and Whiteley have still not been read; the comparison rests on abstracts and secondary descriptions. The literature search remains targeted and not exhaustive.

## Reproduce locally

Use elan, Git, Python 3.10 or later, Tectonic for the paper and the checked-in manifest. Run the following commands at the root of the unpacked package.

    shasum -a 256 -c SHA256SUMS
    sh verify.sh
    tectonic 015.tex

The initial Lake dependency download requires network access. The included [replay log](logs/replay.log) is from Lean 4.34.1 with mathlib d13f23b723b8a846827a245b89c10fc7d3f11612, using already cached dependencies and SKIP_FETCH=1. The log records the build, the axiom reports, leanchecker replay of the local module and the Python controls. The verification does not entail rerunning leanchecker over all of mathlib. The PDF was compiled with a local Tectonic cache.

## What Lean checks

- `DistanceFields.two_sided` gives finiteness and the degree-two bound from rational-span certificates for coefficient recovery, positive definiteness and the dual-frame hypotheses. `DefectOne` means defect at most one. The passage from point sets to these hypotheses is written out in Sections 2 and 10.
- `DistanceFields.specialization` proves the last paragraph of Proposition 4.1: if every rational-linear functional with L(tv) = uL(v) on W vanishes on W, then Q(t) lies in W. That this holds in the geometric problem is the claim inside Proposition 4.1 and remains on paper.
- `DistanceFields.pencil_real` proves Lemma 3.2 for a kernel vector p + iq at a root a + ib. Its use, Proposition 3.4, remains on paper.
- `Hexagons.cross`, `Hexagons.count` and `Hexagons.internal` check the squared lengths, their multiplicities and internal irrationality for explicit planar coordinates. The generated field, the ranks, the family of fields and the no-three-collinear argument are written proofs.
- No Lean theorem is stated for point sets in Euclidean space. Theorem 1 is not formally verified end to end, and Theorems 2 and 3, the explicit family and the cubic example are not Lean theorems.

## Exact tests

- `hexagons.py`: 36 cross-pairs and 30 internal pairs, 10,000 progression parameters, 200 distinct square classes for n = 5..204, the cubic example, and a 60-digit numerical control that no three of the twelve vertices are collinear.
- `sharp.py`: Eisenstein conditions for active dimensions 1 to 12; for 1 to 6 also every cross-square in the number field, both defects, total realness by Sturm sequences and all thinning ranks; product ranks for all 35 pairs with 2 ≤ r ≤ 8 and 1 ≤ k ≤ r on a reduced point set, and on the full grid products of Lemma 5.3 for k ≤ 3, r ≤ 4.
- `fields.py`: Section 5 carried out for x³−3x+1, x⁴−4x²+2 and x²−x−1; the rectangles of Section 7; the residues modulo 16 for the remark in Section 9.
- `nf.py`: shared exact arithmetic.

Exhausting these small parameters is a regression check only.

## Prior work to compare

- P. H. Schönemann, On Metric Multidimensional Unfolding, Psychometrika 35 (1970), 349–366. https://doi.org/10.1007/BF02310794
- E. M. Gold, Metric unfolding: data requirement for unique solution and clarification of Schönemann's algorithm, Psychometrika 38 (1973), 555–569.
- E. D. Bolker and B. Roth, When is a bipartite graph a rigid framework? Pacific J. Math. 90 (1980), 27–44.
- W. Whiteley, Infinitesimal motions of a bipartite framework, Pacific J. Math. 110 (1984), 233–255.
- R. Connelly and S. J. Gortler, Universal Rigidity of Complete Bipartite Graphs. https://arxiv.org/abs/1502.02278
- R. Connelly, S. J. Gortler and L. Theran, Global rigidity of complete bipartite graphs. https://arxiv.org/abs/2105.01389
- H. Maehara and N. Tokushige, When does a planar bipartite framework admit a continuous deformation? Theoret. Comput. Sci. 263 (2001), 345–354.
- B. Jackson and J. C. Owen, Radically solvable graphs. https://arxiv.org/abs/1207.1580
- Earlier planar problem and circle examples in 008. https://certxiv.org/abs/certxiv:2612.00060v5

No matching statement was identified in the material checked.

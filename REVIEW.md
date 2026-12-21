# Independent review request

Please audit 015.pdf (working draft 2) from scratch. First try to refute Theorems 1 to 3 or show that they follow from known results. Give precise hypotheses and citations for any overlap. Treat the numerical and Lean logs only as evidence for the specific statements checked. A review of draft 1 is in reviews/; draft 2 adds Sections 3, 5 and 7, which no one has reviewed independently.

1. Check Lemma 2.1 (change of coordinates), Lemma 2.2 (rational rank count, infinite sets) and Corollary 2.3 (recovery of t).
2. Check Lemma 3.2 and Proposition 3.4: is the bordered matrix a Gram matrix at t, and does real-rootedness pass to the minimal polynomial of t?
3. Check Proposition 4.1. The functional is only rational-linear; verify every product to which it is applied.
4. Check Section 5: the interlacing and the signs of the residues, the choice making the first residue a square for k = 1 and for k ≥ 2, density of rational points on the ellipsoid, and Lemmas 5.3 to 5.5.
5. Try to break Section 6 at k = 1 and k = r, and Section 7 at r = 2 and under thinning.
6. Audit the 7, 13, 17 configuration, the square-class argument and the cubic example with its remark.
7. Compare the Lean statements with the coverage table in Section 10. Identify any hidden assumption or overstatement.
8. Read Schönemann, Gold, Bolker and Roth, and Whiteley in full and correct the comparison in Section 1 where needed.

Return a verdict, issues ordered by severity, minimal repairs, and the strongest surviving novelty claim. Separate proven errors from questions and bibliographic gaps.

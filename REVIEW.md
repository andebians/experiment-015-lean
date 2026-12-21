# Independent review request

Please audit 015.pdf from scratch. First try to refute Theorem 1 or show it follows from a known result. Give precise hypotheses and citations for any overlap. Treat the numerical and Lean logs only as evidence for the specific statements checked.

1. Check the change of coordinates, the rational rank count for infinite point sets, and the recovery of t from internal distances.
2. Check the functional on W+tW carefully. Does it exist for each rational u in the interval under the contradiction hypothesis? Can it be normalised? Verify all products to which it is applied. The map is only rational-linear.
3. Verify the determinant degree estimate, the constancy contradiction, and the claim that the two bounds combine.
4. Try to break the construction at k=1, at k=r, and when the second set is thinned. Check the coefficient of degree k, the modular interpolation, the sign change, and preservation of the field and ranks.
5. Audit the exact 7, 13, 17 configuration and the infinite-square-class argument. Check the cubic control separately.
6. Compare the Lean statements with the text. Identify any hidden assumption, circular premise, or overstatement of formal coverage.

Return a verdict, issues ordered by severity, minimal repairs, and the strongest surviving novelty claim. Separate proven errors from questions and bibliographic gaps.

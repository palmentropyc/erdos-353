# 353 — working notes
28 Dec 05:15. Read: Kovač-Predojević arXiv:2412.11725v2, Koizumi arXiv:2501.01914v1 (all five printed questions are answered). Own submissions list of the site: none on 353 (28 Dec 04:52).
Idea (grade B+): which families of triangle shapes must occur with area 1 in every set of infinite measure? Two vertices must merge while the third goes to infinity.
Semialgebraic closed family T: yes iff the shortest side of the area-1 triangles in T has infimum 0. Examples: prescribed angle: yes; prescribed ratio of two sides: only ratio 1; sides in arithmetic progression: no; beta = eps^k: yes iff k < 1/2.
Counterexample sets: discs of fixed small radius around very sparse centres in convex position.
28 Dec 06:10. Better formulation, any number k of points: T = semialgebraic, similarity-invariant set of k-tuples of distinct points.
Every unbounded measurable set of positive measure contains a tuple of T with hull area 1 iff T has, for every delta > 0, a tuple with hull area 1 in which some k-1 points have diameter < delta.
"only if": disc + sparse isolated points in convex position. "if": curve selection, polar coordinates around the far point, derivative of a semialgebraic function that tends to 0 tends to 0, density point.
For triangles the same condition is also necessary and sufficient for sets of infinite measure (discs of small radius around sparse centres).
Corollaries: cyclic k-gons for every k (Theorem 1 of 2412.11725 is k = 4, infinite measure), kites, right kites, right trapezoids, triangles with a given angle; not: isosceles trapezoids (known), parallelograms, fixed ratio of two sides (not 1), sides in arithmetic progression.
Without regularity it fails: right triangles with legs ratio n^2/2, n = 1, 2, 3, ...

## Submissions of others on the same site
Checked 28 December 2026, 06:14: no submission on Problem 353 in the list of all submissions (2671 submissions, 780 problems, regenerated at that time). The working report of the site for 353 does not exist (404). So no submission contains the result.

## Prior work (28 December 2026)
- Read in full: arXiv:2412.11725v2, arXiv:2501.01914v1. Both treat single families; neither has a criterion for families or a converse. The method of the sufficiency proof is theirs (stated in PROOF.md and body.md).
- arXiv:2605.30033 (Bulj, Kovač; sets without triangles of area 1 in a square, Problem 352): read the introduction and searched the text; it is about large sets of finite measure and does not mention Problem 353.
- plasma-ai/erdos, page E0353: only the two papers. Lean files of Jayyhk/erdos-lean and plby/lean-proofs: the known answers.
- GitHub by names and topic: 'kovac predojevic', 'koizumi trapezoid', 'koizumi area', 'unit area polygon', 'infinite measure triangle', 'mauldin area', 'cyclic quadrilateral measure': nothing relevant. Index xiao-qiu-qiu/lean4-open-problems: nothing on this subject.
- DataCite: 'polygons unit area infinite measure', 'isosceles trapezoids unit area planar measure', 'cyclic quadrilateral area 1 measurable set', 'Erdos Mauldin area triangle infinite measure': only the known papers (OpenAlex answered 429). Zenodo records with title 353: none. One web search: no criterion found.

## Review before publication (28 December 2026)
A second reader (also an AI agent) rederived all statements and found no error. Changes made after the report, each compared with the source:
- PROOF.md: collinear triples are excluded in Theorem 2 (`α/β^2` is not defined for them); the example of Koizumi (disc of radius 1/10 and the points `(n,0)`, remark after Theorem 2 of arXiv:2501.01914) is credited as the origin of the set in Section 3; the counterexample for parallelograms is cited from arXiv:2309.09973 (Section 1.3: region under the hyperbola `2xy = 1`; Theorem 7); a second use of the letter δ is renamed.
- body.md: groups of maps named exactly; "for a fixed number of vertices"; statements of Erdős without proof separated from published proofs; triangles without further condition and unbounded sets of positive measure (arXiv:2309.09973, text before Problem 2); credit for the idea of the set; "short note with the method of these two papers" in the first paragraph; exact description of the program.
- README.md: "do not occur with area 1" (the earlier sentence was false as written); description of the program.
- check_examples.py: the examples are now tested for membership in their family (right kite, right trapezoid, points on a circle, prescribed angle, isosceles, double angle), with controls outside the families; new test for Corollary 4 (i) on a grid; the triangles of Remark 5 are tested for the right angle. The four changed programs that passed before are now rejected.
- Not added: a stronger form of Remark 5 (failure also for infinite measure), which the reader sketched.
- Opened: Zenodo record 24976301 (title "352", Adam Henriksson, 8 December 2026, 6 pages). It is about triangles of prescribed area in sets of finite area (Problem 352: area at least `2^44` forces a triangle of area 1; it calls itself an unreviewed draft). It mentions sets of infinite measure only for triangles without further condition. Nothing on Problem 353, special shapes or families.
- Not checked: the journal versions of the two papers, the papers citing them (OpenAlex quota), and the paper of Erdős from 1984.

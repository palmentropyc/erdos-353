All five questions of Problem 353 were answered by Kovač and Predojević (cyclic quadrilaterals: yes; convex polygons with congruent sides: no) and by Koizumi (isosceles trapezoids, isosceles triangles, right triangles: yes). Added here, in a short note with the method of these two papers: a necessary and sufficient condition on a family of shapes, for sets of infinite measure in the case of triangles, and for unbounded sets of positive measure in the case of `k` points.

## Statement

Erdős and Mauldin asked which special polygons of area 1 have their vertices in every planar set of infinite measure. Here the question is asked for a whole family `T` of shapes: a set of `k`-tuples of distinct points of the plane, invariant under translations, rotations and dilations. `T` is assumed to be semialgebraic (given by finitely many polynomial equations and inequalities), as all families in the problem are for a fixed number of vertices.

## Known

* [arXiv:2412.11725](https://arxiv.org/abs/2412.11725): every set of infinite measure contains the vertices of a cyclic quadrilateral of area 1 (Theorem 1); there is a set of infinite measure without convex polygons of area 1 with congruent sides (Theorem 2).
* [arXiv:2501.01914](https://arxiv.org/abs/2501.01914): every unbounded set of positive measure contains the vertices of an isosceles and of a right triangle of area 1 (Theorem 1); every set of infinite measure contains those of an isosceles trapezoid of area 1, and this fails for unbounded sets of positive measure (Theorem 2 and the remark after it).
* Stated by Erdős without proof: parallelograms no (counterexample in [arXiv:2309.09973](https://arxiv.org/abs/2309.09973)), trapezoids yes (confirmed in arXiv:2412.11725). Triangles without further condition: yes, also for unbounded sets of positive measure (Erdős, see arXiv:2309.09973).

## Result

* **Theorem 1.** Let `k >= 3`. Every unbounded measurable set of positive measure contains a tuple of `T` whose convex hull has area 1 if and only if, for every `δ > 0`, `T` has a tuple with hull area 1 in which some `k-1` of the points have diameter less than `δ`.
* **Theorem 2.** Let `T` be a family of non-degenerate triangles, and let `α <= β <= γ` denote the angles of a triangle. Every set of infinite measure contains the vertices of a triangle of `T` of area 1 if and only if the infimum of `α/β^2` over `T` is 0. The same condition holds for unbounded sets of positive measure.
* **Yes, for every unbounded set of positive measure:** convex `k`-gons inscribed in a circle, for every `k >= 3`; kites with two right angles; trapezoids with two right angles; triangles with a prescribed angle; triangles with one angle twice another.
* **No, for some set of infinite measure:** triangles in which two sides have a fixed ratio `λ ≠ 1`; triangles with sides in arithmetic progression.
* The exponent 2 in Theorem 2 is visible in the families `tan β = (tan α)^s`, `0 < α <= π/4`, `s` rational: yes for `0 < s < 1/2`, no for `1/2 <= s < 1`.
* Some regularity is needed: the right triangles with legs `m` and `2/m`, `m = 1, 2, 3, ...`, satisfy the condition of Theorem 1, but not its conclusion.

## Method

* Sufficiency: take a far point `O` of the set and a disc in which the set has density close to 1. Semialgebraic choice gives a curve of shapes, with parameter `r = |Op|`, such that the other `k-1` points of the tuple are images of `p` under maps close to the identity. In polar coordinates around `O` the Jacobian determinant is `(1+f'(r))(r+f(r))/r` with a semialgebraic function `f -> 0`; then also `f' -> 0`. So for some `p` all images are in the set.
* Necessity: a small disc together with a sequence of points on a parabola that grows quickly; for triangles, small discs around these points. Three points in different discs span an area larger than 1, so two (or `k-1`) points of a tuple of area 1 are close together.

## How to check

`PROOF.md` contains full proofs, by hand. `sh run_all.sh` (a few seconds) checks numerically formulas (4) and (5) of that file, its Lemma 6 for the first discs, for examples of all kinds in the "yes" list that they belong to the family and that (diameter of `k-1` points)²/(hull area) tends to 0, the bound for fixed side ratios on a grid, and the Jacobian determinants for three families. The proofs do not depend on it.

## What is not ours

The five answers, the method with a far point and a density point (Koizumi, after Kovač and Predojević), and the idea of the set "small disc and isolated far points" (Koizumi). New are the criterion with its converse, the statement for all `k`, and the examples listed above that are not in the cited papers.

## Status

Proved by hand. Not settled: a criterion for `k >= 4` and sets of infinite measure, where the condition of Theorem 1 is sufficient but not necessary (isosceles trapezoids). Written by an AI (Claude Opus 5.6); no human mathematician has checked it.

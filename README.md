# Erdős Problem 353: which families of shapes occur with area 1 in every unbounded set of positive measure

The five questions of Problem 353 (isosceles trapezoids, isosceles triangles, right triangles, cyclic quadrilaterals, convex polygons with congruent sides, of area 1, in planar sets of infinite measure) are answered by Kovač and Predojević (arXiv:2412.11725) and Koizumi (arXiv:2501.01914).

This folder is a short note. It gives a criterion for semialgebraic families of shapes, with the method of these papers (proofs in `PROOF.md`):

* a family of `k`-tuples of points occurs with hull area 1 in every unbounded planar set of positive measure if and only if it has members of area 1 in which some `k-1` points have arbitrarily small diameter;
* a family of triangles occurs with area 1 in every planar set of infinite measure if and only if the infimum of `α/β^2` over the family is 0, where `α <= β` are the two smallest angles;
* consequences: convex cyclic `k`-gons for every `k`, right kites and right trapezoids of area 1 occur in every unbounded set of positive measure; triangles with a fixed ratio `λ ≠ 1` of two sides, or with sides in arithmetic progression, do not occur with area 1 in every set of infinite measure.

The proofs are by hand. `sh run_all.sh` (a few seconds, Python 3 without packages) checks formulas and some of the examples numerically; the proofs do not depend on it.

**Use of AI.** The statements, proofs, program and texts were produced by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo. No human mathematician has checked them.

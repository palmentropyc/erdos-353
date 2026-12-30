# Polygons of unit area with vertices in unbounded planar sets: a criterion for families of shapes

Problem 353 asks, after Erdős and Mauldin, whether every planar set of infinite measure contains the vertices of an isosceles trapezoid, an isosceles triangle, a right triangle, a cyclic quadrilateral, or a convex polygon with congruent sides, of area 1. All five questions are answered: Kovač and Predojević (arXiv:2412.11725; cyclic quadrilaterals: yes, congruent sides: no) and Koizumi (arXiv:2501.01914; the other three: yes, the two on triangles even for every unbounded set of positive measure). This note gives a necessary and sufficient condition on a family of shapes. It contains the positive results on triangles and on cyclic quadrilaterals. This is a short note: the proof of sufficiency uses the method of these papers (a far point of the set and a density point), and the set used for necessity in Theorem 1 is a variant of an example of Koizumi.

## 1. Results

"Measure" is Lebesgue measure in the plane, which is identified with `C`; `|E|` is the measure of `E`. Let `k >= 3`. A *family* is a set `T` of `k`-tuples `z = (z_1, ..., z_k)` of distinct points of the plane with `(a z_1 + b, ..., a z_k + b) in T` for all `z in T` and all complex numbers `a ≠ 0`, `b`. It is *semialgebraic* if it is a semialgebraic subset of `R^{2k}` (described by finitely many polynomial equations and inequalities). All families named in this note are semialgebraic, except the one in Remark 5. Let `H(z)` be the area of the convex hull of `z_1, ..., z_k`, and

`ρ(z) = min_j diam {z_i : i ≠ j}`,

the smallest diameter of `k-1` of the points. A set *contains* `z` if it contains all `z_i`.

**Theorem 1.** Let `T` be a semialgebraic family of `k`-tuples. The following are equivalent.
(a) Every unbounded measurable set of positive measure contains some `z in T` with `H(z) = 1`.
(b) For every `δ > 0` there is `z in T` with `H(z) = 1` and `ρ(z) < δ`; in other words, the infimum of `ρ(z)^2/H(z)` over all `z in T` with `H(z) > 0` is 0.

**Theorem 2.** Let `T` be a semialgebraic family of triangles (`k = 3`, the three points not collinear). For a triangle let `α <= β <= γ` be its angles. The following are equivalent.
(a) Every unbounded measurable set of positive measure contains the vertices of a triangle of `T` of area 1.
(b) Every measurable set of infinite measure contains the vertices of a triangle of `T` of area 1.
(c) The infimum of `α/β^2` over the triangles of `T` is 0.

**Corollary 3.** Every unbounded measurable set of positive measure contains the vertices of polygons of area 1 of each of the following kinds:
(i) a convex `k`-gon inscribed in a circle, for every `k >= 3`;
(ii) a convex kite, and even a kite inscribed in a circle (a kite with two right angles);
(iii) a trapezoid with two right angles;
(iv) an isosceles triangle; a triangle with a prescribed angle `γ_0 in (0,π)`; a triangle with one angle twice another.

For (i) with `k = 4` and sets of infinite measure this is Theorem 1 of arXiv:2412.11725, and for isosceles and right triangles it is Theorem 1 of arXiv:2501.01914.

**Corollary 4.** For each of the following families there is a set of infinite measure that does not contain the vertices of a member of area 1:
(i) triangles in which two sides have the ratio `λ`, for a fixed `λ ≠ 1`;
(ii) triangles whose sides form an arithmetic progression;
(iii) triangles with angles `α, β` that satisfy `0 < α <= π/4`, `tan β = (tan α)^s`, for a fixed rational number `s` with `1/2 <= s < 1`. For rational `s` with `0 < s < 1/2` every unbounded set of positive measure contains one of area 1.

For `k >= 4` and sets of infinite measure, (b) of Theorem 1 is sufficient, but not necessary: isosceles trapezoids do not satisfy it (Section 4), and Theorem 2 of arXiv:2501.01914 finds them in every set of infinite measure. For parallelograms the answer is negative (stated by Erdős without proof; a counterexample is in arXiv:2309.09973, Section 1.3 and Theorem 7).

**Remark 5.** Some regularity of `T` is necessary. Let `T` be the family of the right triangles with ratio of the legs `m^2/2`, `m = 1, 2, 3, ...`. The members of area 1 have the legs `m` and `2/m`, so (b) of Theorem 1 holds. But (a) fails, see Section 3. An observation, which we do not state as a theorem because we have not written out the details: the proof seems to use only two properties of semialgebraic sets, definable choice and the monotonicity theorem, so Theorems 1 and 2 should also hold for families that are definable in an o-minimal expansion of the real field.

## 2. Condition (b) implies (a) in Theorem 1

The two forms of (b) are equivalent, because `ρ^2/H` does not change under similarities.

**Step 1: a curve of shapes.** Assume (b). One index `j` is such that `T` contains tuples with `H = 1` for which the diameter of the points `z_i`, `i ≠ j`, is arbitrarily small. Change the numbering such that this point is `z_0` and the others are `z_1, ..., z_{k-1}`. After a rotation and a translation, `z_0 = 0` and `z_1 = r > 0`. Let `Σ` be the set of all `(r, w_1, ..., w_{k-1})` with `r > 0`, `w_1 = r`, `(0, w_1, ..., w_{k-1}) in T` and `H(0, w_1, ..., w_{k-1}) = 1`. It is semialgebraic. For `σ in Σ` let `δ(σ)` be the diameter of `{w_1, ..., w_{k-1}}`. All points of the tuple have distance at most `δ` from the real line, and their projections to it are in `[-δ, r+δ]`, because `|w_i - r| <= δ`. So `1 = H <= 2δ(r + 2δ)`, and

`r >= 1/(2δ) - 2δ`.                                                                           (1)

For `s > 0` the set `Σ_s = {σ in Σ : δ(σ) <= 1/s}` is not empty by (b). By semialgebraic choice there is a semialgebraic map `s -> σ(s) in Σ_s`, `s > 0`. Its component `r(s)` tends to infinity by (1). A semialgebraic function of one real variable is, for all large arguments, continuously differentiable and constant or strictly monotone. So `r(s)` is strictly increasing for large `s`, and we can use `r` as the parameter: there are `r_0` and semialgebraic functions `w_i(r)`, `r > r_0`, continuously differentiable, with

`(0, w_1(r), ..., w_{k-1}(r)) in T`, area of the hull 1, `w_1(r) = r`, `d(r) := max_i |w_i(r) - r| -> 0`.       (2)

Write `w_i(r) = (r + f_i(r)) e^{i α_i(r)}` with `r + f_i(r) = |w_i(r)|` and `α_i(r) -> 0`; the functions `f_i` and `α_i` are continuously differentiable for large `r`. (In exponents, `i` in front of `α_i` is the imaginary unit.) We have `|f_i(r)| <= d(r) -> 0`. The function `f_i` is semialgebraic, so its derivative is semialgebraic and has a limit in `[-∞,∞]` for `r -> ∞`. The limit is 0, because otherwise `|f_i|` would tend to infinity. So

`f_i(r) -> 0` and `f_i'(r) -> 0`.                                                                  (3)

**Step 2: a density point.** Let `A` be an unbounded measurable set of positive measure. By Lebesgue's density theorem there is a disc `B` with centre `a` and radius `ε < 1` such that `|B \ A| < |B|/(8k)`. Let `B'` be the disc with centre `a` and radius `ε/2`. Since `A` is unbounded, there are points `O in A` whose distance from `a` is as large as we like. For `p = O + r e^{iθ} in B'` and `1 <= i <= k-1` put

`Φ_i(p) = O + (r + f_i(r)) e^{i(θ + α_i(r))} = O + e^{iθ} w_i(r)`.

If `O` is far enough, these maps are defined on `B'`, and `|Φ_i(p) - p| = |w_i(r) - r| <= d(r) < ε/2`; so `Φ_i(B') ⊂ B`. In polar coordinates around `O`, `Φ_i` is `(r,θ) -> (r + f_i(r), θ + α_i(r))`. By (3) it is injective on `B'` for `O` far enough (`r + f_i(r)` is strictly increasing, and `B'` is seen from `O` under a small angle), and its Jacobian determinant is

`(1 + f_i'(r)) (r + f_i(r))/r`,

which is at least `1/2` for `O` far enough. Hence the set of the `p in B'` with `Φ_i(p) not in A` has measure at most `2 |B \ A|`. For the `k-1` maps together this is at most `2(k-1)|B|/(8k) < |B|/4 = |B'|`. So there is `p in B'` such that `Φ_i(p) in A` for all `i`. The points `O, Φ_1(p), ..., Φ_{k-1}(p)` are the image of `0, w_1(r), ..., w_{k-1}(r)` under a rotation and a translation. By (2) they form a tuple of `T` (in the changed numbering) with hull of area 1, and all of them are in `A`. ∎

## 3. Necessity

The set used for "(a) implies (b)" in Theorem 1 is a variant of an example of Koizumi (a small disc together with the points `(n,0)`, `n = 1, 2, ...`; remark after Theorem 2 of arXiv:2501.01914).

**Lemma 6.** Let `c_0 = (0,0)` and `c_n = (x_n, x_n^2)`, `x_n = 4^{n+1}`, for `n >= 1`. A triangle whose vertices are in three different discs of radius `1/3` with centres among the `c_n`, `n >= 0`, has an area larger than 1.

*Proof.* Put `x_0 = 0`. Let `l < m < n`. The area of the triangle `c_l c_m c_n` is `(x_m-x_l)(x_n-x_m)(x_n-x_l)/2`, and its longest side is `c_l c_n`, of length `(x_n-x_l) sqrt(1+(x_n+x_l)^2)`. (Both projections of this side to the axes are the longest.) So its smallest height, which is its width, is

`(x_m - x_l)(x_n - x_m)/sqrt(1 + (x_n+x_l)^2)`.

Here `x_m - x_l >= (3/4) x_m >= 12`, `x_n - x_m >= (3/4) x_n`, and `sqrt(1+(x_n+x_l)^2) <= 1 + x_n + x_l <= (9/8) x_n`, because `x_l <= x_n/16` and `1 <= x_n/64`. So the width is at least `12 · (3/4)/(9/8) = 8`. If the vertices move by at most `1/3`, the width in each direction changes by at most `2/3`; so the new triangle has width more than 7. Its heights are at least 7, and a side is not shorter than a height; so its area is more than `49/2`. ∎

*(a) implies (b) in Theorem 1.* Suppose that (b) is false: there is `c in (0,1)` with `ρ(z) >= c` for all `z in T` with `H(z) = 1`. Let `D` be the disc with centre `c_0 = 0` and radius `η = c/3`, and `A = D ∪ {c_1, c_2, ...}`. This set is unbounded and has positive measure. Let `z in T` be contained in `A` with `H(z) = 1`. If two of the points `z_i` were outside `D`, they would be two different points `c_m, c_n`, and a third point would be in `D` or a third point `c_l`; by Lemma 6 the hull would have an area larger than 1. So at least `k-1` of the points are in `D`, and `ρ(z) <= 2η < c`. This is a contradiction. ∎

*Remark 5, (a) fails.* Take `D` with radius `1/3`, and let `A` be the union of `{c_1, c_2, ...}` and of the set of the points of `D` whose distances from all `c_n`, `n >= 1`, are not integers. We removed countably many arcs of circles from `D`; so `A` is unbounded and has positive measure. A right triangle with legs `m` and `2/m` and vertices in `A` has area 1; so its vertices are not all in `D`, and by Lemma 6 exactly one of them is a point `c_n`. Its two sides at `c_n` are longer than 200, and the third side is shorter than 1. So the third side is the leg `2/m`, and the right angle is at a point `q in D` with `|q - c_n| = m`. But this distance is not an integer. ∎

## 4. Triangles and examples

*Proof of Theorem 2.* (a) implies (b), because a set of infinite measure is unbounded and has positive measure.

(b) implies (c). For a triangle with sides `a <= b <= c` opposite to `α <= β <= γ` we have `ρ = a`, `H = (1/2) b c sin α`, and by the law of sines

`ρ^2/H = 2 sin α/(sin β sin γ)`.                                                               (4)

Here `α <= π/3`, `β < π/2`, and `sin γ = sin(α+β)` with `β <= α+β <= 2β` and `α+β = π - γ <= 2π/3`. The function `sin x/x` is decreasing on `(0,π)`; so `sin α >= (4/5)α`, `sin β >= (3/5)β`, `sin(α+β) >= (2/5)β`, and therefore

`(4/5) α/β^2 <= ρ^2/H <= (25/3) α/β^2`.                                                       (5)

Suppose that (c) is false. By (5) there is `c in (0,1)` such that `ρ(z) >= c` for all `z in T` with `H(z) = 1`. Let `A` be the union of the discs with the centres `c_n`, `n >= 0`, and radius `c/3`. It has infinite measure. Consider a triangle of area 1 with vertices in `A`. By Lemma 6 its vertices are not in three different discs. So two of them are in the same disc, and `ρ <= 2c/3 < c`. So the triangle is not in `T`.

(c) implies (a) by (5) and Theorem 1. ∎

*Proof of Corollary 3.* It suffices to give members of the families with `ρ^2/H -> 0`.
(i) Take `-1` and `k-1` points `e^{iφ_j}` with `-t = φ_1 < ... < φ_{k-1} = t`, `t -> 0`. Then `ρ <= 2 sin t`, and `H` is at least the area `sin t (1 + cos t)` of the triangle `-1, e^{it}, e^{-it}`.
(ii) `(0,0), (1,t), (1+t^2, 0), (1,-t)`: a convex kite with right angles at `(1,±t)`, `ρ <= 2t`, `H = t(1+t^2)`.
(iii) `(1,0), (0,0), (0,t), (t,t)`: `ρ <= 2t`, `H = t(1+t)/2`.
(iv) By Theorem 2 it suffices to find members with `α -> 0` and `β` bounded away from 0. Isosceles triangles: angles `α, (π-α)/2, (π-α)/2`. Prescribed angle `γ_0`: angles `α, γ_0, π - γ_0 - α`. One angle twice another: `α, (π-α)/3, 2(π-α)/3`. ∎

*Proof of Corollary 4.* (i), (ii) If `a >= q b` for all triangles of the family with some `q > 0`, then `sin α >= q sin β`, so `α >= (3/5) q β` and `α/β^2 >= (3/5) q/β >= q/3`; so (c) of Theorem 2 is false. In (i) let `λ > 1`. If the two sides are `a, b` or `a, c`, then `a >= b/λ`. If they are `b, c`, then `a > c - b = (λ-1) b`. In (ii) `c = 2b - a` and `c < a + b` give `a > b/2`.
(iii) As `tan α <= 1` and `s < 1`, we have `α <= β <= π/4`, and these are the two smallest angles. For `α -> 0` the quotient `α/β^2` behaves like `α^{1-2s}`. It tends to 0 if `s < 1/2`; for `s >= 1/2` it is bounded from below for small `α`, and for the other `α` it is bounded from below because it is continuous and positive. The family is semialgebraic because `s` is rational. ∎

*Isosceles trapezoids do not satisfy (b) of Theorem 1.* Let `z` be the vertices of an isosceles trapezoid, and let `z_0` be the point that is omitted in the definition of `ρ = ρ(z)`. One leg joins `z_0` with a vertex `z_1`. The other leg joins the other two vertices, so its length is at most `ρ`. The legs are equal; so all four points have distance at most `ρ` from `z_1`, and `H(z) <= π ρ^2`. ∎

## 5. What remains open

For `k >= 4` we have no criterion for sets of infinite measure: there two or more vertices can be far away from the others, as for isosceles trapezoids (yes) and parallelograms (no).

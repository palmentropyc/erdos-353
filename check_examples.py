"""Numerical checks of statements in PROOF.md (the proof does not depend on them).
1. Lemma 6 for the first discs.  2. Formulas (4) and (5) for random triangles.  3. Examples of Corollary 3: the tuples belong to their family (tested from the coordinates), and rho^2/H tends to 0. Corollary 4: families with
   a fixed ratio of two sides satisfy the lower bound of the proof on a grid; the trend for tan(beta) = tan(alpha)^s; two arithmetic progressions.
4. The maps of Section 2 for three families: the tuples have area 1 and belong to the family, and the Jacobian determinant tends to 1.
5. The triangles of Remark 5 are right triangles of area 1 with rho = 2/m.
Controls: a square, a kite without right angles, a trapezoid without right angles, points not on a circle and a triangle with another angle are rejected."""
import math, random
import cmath
class Fail(Exception): pass
def need(c, s):
    if not c: raise Fail(s)
R = random.Random(1)
def tri(a, b, c): return abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2
def hull_area(z):
    P = sorted((w.real, w.imag) for w in z)
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    h = half(P)[:-1]+half(P[::-1])[:-1]
    return abs(sum(h[i-1][0]*h[i][1]-h[i][0]*h[i-1][1] for i in range(len(h))))/2
def rho(z):
    return min(max(abs(a-b) for a in y for b in y) for y in (z[:j]+z[j+1:] for j in range(len(z))))
# 1
c = [(0, 0)]+[(4**(n+1), 16**(n+1)) for n in range(1, 9)]; low = 1e99
for l in range(9):
    for m in range(l+1, 9):
        for n in range(m+1, 9):
            for _ in range(60):
                V = []
                for q in (l, m, n):
                    t = R.uniform(0, 2*math.pi); V.append((c[q][0]+math.cos(t)/3, c[q][1]+math.sin(t)/3))
                low = min(low, tri(*V))
need(low > 24.5, 'Lemma 6'); print('1. smallest area found for vertices in three different discs: %.1f' % low)
# 2
lo, hi = 1e9, 0
for _ in range(200000):
    a, b = sorted((R.random()**R.choice((1, 4)), R.random()**R.choice((1, 2)))); al, be, ga = sorted((a*math.pi/2, b*math.pi/2, math.pi-(a+b)*math.pi/2))
    if al < 1e-6: continue
    z = [0j, complex(math.sin(ga), 0), math.sin(be)*cmath.exp(1j*al)]  # sides sin(alpha), sin(beta), sin(gamma)
    q = rho(z)**2/hull_area(z); need(abs(q*math.sin(be)*math.sin(ga)/(2*math.sin(al))-1) < 1e-4, '(4)'); x = q*be*be/al; lo = min(lo, x); hi = max(hi, x)
need(lo >= 0.8 and hi <= 25/3, '(5)'); print('2. (4) holds; quotient in (5) between %.3f and %.3f' % (lo, hi))
# 3
def ang(p, q, r): return abs(cmath.phase((p-q)/(r-q)))  # angle at q
def cl(a, b, tol=1e-7): return abs(a-b) < tol
def convex(z):
    n = len(z); s = [((z[(i+1) % n]-z[i]).conjugate()*(z[(i+2) % n]-z[(i+1) % n])).imag for i in range(n)]
    return all(x > 0 for x in s) or all(x < 0 for x in s)
def is_cyclic(z):  # different points on one circle: the cross ratio of the first three points with every other point is real
    if any(abs(a-b) < 1e-12 for i, a in enumerate(z) for b in z[:i]): return False
    q = [(z[0]-z[2])*(z[1]-w)/((z[1]-z[2])*(z[0]-w)) for w in z[3:]]; return all(abs(x.imag) < 1e-7*abs(x) for x in q) and abs(ang(z[0], z[1], z[2])-math.pi) > 1e-9
def is_right_kite(z):  # vertices in cyclic order, equal sides at z0 and at z2, right angles at z1 and z3
    s = [abs(z[(i+1) % 4]-z[i]) for i in range(4)]; return convex(z) and cl(s[0]/s[3], 1) and cl(s[1]/s[2], 1) and cl(ang(z[0], z[1], z[2]), math.pi/2) and cl(ang(z[0], z[3], z[2]), math.pi/2)
def is_right_trapezoid(z):  # z0 z1 parallel to z2 z3, right angles at z1 and z2, not a rectangle
    a, b = z[1]-z[0], z[3]-z[2]; return convex(z) and abs((a.conjugate()*b).imag) < 1e-7*abs(a*b) and cl(ang(z[0], z[1], z[2]), math.pi/2) and cl(ang(z[1], z[2], z[3]), math.pi/2) and not cl(abs(a), abs(b))
def angles(z): return sorted((ang(z[1], z[0], z[2]), ang(z[0], z[1], z[2]), ang(z[0], z[2], z[1])))
def has_angle(z, g): return len(z) == 3 and any(cl(x, g) for x in angles(z)) and hull_area(z) > 0
def cyc(k, t): return [-1+0j]+[cmath.exp(1j*(-t+2*t*i/(k-2))) for i in range(k-1)]
ex = {'cyclic %d-gon' % k: ((lambda t, k=k: cyc(k, t)), lambda z, k=k: len(z) == k and is_cyclic(z)) for k in (3, 4, 5, 8)}
ex['right kite'] = (lambda t: [0j, 1+1j*t, 1+t*t+0j, 1-1j*t], is_right_kite)
ex['right trapezoid'] = (lambda t: [1+0j, 0j, 1j*t, t+1j*t], is_right_trapezoid)
ex['angle 1 rad'] = (lambda t: [0j, 1+0j, math.sin(1)/math.sin(1+t)*cmath.exp(1j*t)], lambda z: has_angle(z, 1))
ex['isosceles'] = (lambda t: [0j, 1+0j, cmath.exp(1j*t)], lambda z: any(cl(a, b) for a, b in zip(angles(z), angles(z)[1:])))
ex['double angle'] = (lambda t: [0j, 1+0j, math.sin((math.pi-t)/3)/math.sin(2*(math.pi-t)/3)*cmath.exp(1j*t)], lambda z: any(cl(2*a, b) for a in angles(z) for b in angles(z)))
for k, (f, member) in ex.items():
    need(all(member(f(t)) for t in (.2, 1e-1, 1e-2, 1e-3)), k+': not a member of the family')
    q = [rho(f(t))**2/hull_area(f(t)) for t in (1e-1, 1e-2, 1e-3)]; need(q[2] < q[1] < q[0] and q[2] < 0.01, k); print('3. %-16s member; rho^2/H = %.4f %.5f %.6f' % (k, *q))
bad = [('right kite', [0j, 1+.1j, 1.3+0j, 1-.1j]), ('right kite', [0j, 1+.1j, 1.1+.1j, .1+0j]), ('right trapezoid', [1+0j, 0j, .02+.1j, .1+.1j]), ('right trapezoid', [1+0j, 0j, .1j, .1+.12j]),
       ('cyclic 5-gon', [-1+0j]+[cmath.exp(1j*x)*(1+x*x/5) for x in (-.1, 0, .05, .1)]), ('angle 1 rad', [0j, 1+0j, math.sin(1.01)/math.sin(1.11)*cmath.exp(.1j)])]
need(not any(ex[k][1](z) for k, z in bad) and not is_right_trapezoid([1+0j, 0j, 1j, 1+1j]), 'control: a tuple outside the family was accepted'); print('3. controls: %d tuples outside the families are rejected' % (len(bad)+1))
# Corollary 4 (i): the two sides with ratio L are 1 and L, the third side c runs through (L-1, L+1)
for L in (1.01, 1.1, 2., 10.):
    low = 1e9; qL = min(1/L, L-1)
    for i in range(1, 20000):
        s = sorted((1., L, L-1+2*i/20000)); a, b, c2 = s; g = [math.acos(max(-1, min(1, (x*x+y*y-w*w)/(2*x*y)))) for w, x, y in ((a, b, c2), (b, a, c2))]
        need(a >= qL*b*(1-1e-12), 'Corollary 4 (i): a >= q b')
        if min(g) > 1e-6: low = min(low, g[0]/g[1]**2)
    need(low >= qL/3, 'Corollary 4 (i)'); print('3. ratio %.2f of two sides: smallest alpha/beta^2 on the grid %.4f, bound q/3 = %.4f' % (L, low, qL/3))
def fam(s, al): return math.atan(math.tan(al)**s)
for s in (0.4, 0.5, 0.75):
    print('3. tan(beta) = tan(alpha)^%.2f: alpha/beta^2 = ' % s+' '.join('%.3f' % (al/fam(s, al)**2) for al in (1e-2, 1e-4, 1e-6, 1e-8)))
need(1e-8/fam(.4, 1e-8)**2 < .03 and 1e-8/fam(.5, 1e-8)**2 > .99, 'Corollary 4')
apz = [[0j, 5+0j, complex(4, 3)], [0j, 7+0j, complex((49+25-9)/14, math.sqrt(25-((49+25-9)/14)**2))]]
need(all(rho(z)**2/hull_area(z) > .5 for z in apz), 'control: sides in arithmetic progression')
# 4
def solve(f, r):
    """the member with far point 0, hull area 1 and |w_1| = r (bisection in the parameter)"""
    a, b = 1e-14, .3
    g = lambda t: hull_area(f(t))*(r/abs(f(t)[1]-f(t)[0]))**2
    for _ in range(200):
        m = math.sqrt(a*b); a, b = (m, b) if g(m) < 1 else (a, m)
    z = f(a); return [(w-z[0])*r/(z[1]-z[0]) for w in z]
for k in ('cyclic 5-gon', 'right kite', 'angle 1 rad'):
    out = []
    for r in (10., 100., 1000.):
        h = r*1e-4; u, v, w = solve(ex[k][0], r-h), solve(ex[k][0], r), solve(ex[k][0], r+h); need(abs(hull_area(v)-1) < 1e-6 and v[0] == 0, 'area'); need(ex[k][1](v), 'membership of the tuple of area 1')
        out.append((max(abs(x-r) for x in v[1:]), max(abs((abs(y)-abs(x))/(2*h)*abs(q)/r-1) for x, q, y in zip(u[1:], v[1:], w[1:]))))
    need(out[2][0] < .01 and out[2][1] < 1e-3 and out[0][0] > out[1][0] > out[2][0], k); print('4. %-13s largest displacement and |Jacobian - 1| at r = 10, 100, 1000: ' % k+'  '.join('%.1e %.1e' % x for x in out))
# 5
for m in range(3, 2000):
    z = [0j, m+0j, m+2j/m]; need(cl(ang(z[0], z[1], z[2]), math.pi/2) and abs(hull_area(z)-1) < 1e-9 and abs(rho(z)-2/m) < 1e-9, 'Remark 5')
print('5. right triangles with legs m, 2/m: area 1, rho = 2/m'); print('check_examples: ok')

"""Theorem 5. Exact finite controls, independent of the infinitude argument."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nf import NF, qrow, rank, real_roots

if not __debug__:
    raise RuntimeError("assertions required")


def coeff(z):
    c, b = 3*z*z/4, 12*z*z
    k, d = 1-c*c, 65*z*z/2-26
    return [16*x for x in (25*d, 25*k-26*d+b*b, d-26*k, k)]


def disc(F):
    d, c, b, a = F
    return b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d


def mod17(q):
    return q.numerator * pow(q.denominator, -1, 17) % 17


def evaluate(f, x):
    return sum(v*x**i for i, v in enumerate(f))


def square(x):
    return x >= 0 and all(isqrt(n)**2 == n for n in (x.numerator, x.denominator))


def verify(z):
    f = coeff(z)
    residues = [mod17(evaluate(f, i)) for i in range(17)]
    assert mod17(f[-1]) == 7 and 0 not in residues
    assert evaluate(f, 5) > 0 > evaluate(f, 6)
    assert real_roots(f) == (3, True)
    if z == 1:
        assert f == [2600, -225, -78, 7]
        assert residues == [16,9,7,1,16,9,5,12,4,6,9,4,16,2,4,13,3]
        assert (evaluate(f, 5), evaluate(f, 6)) == (400, -46)
    K = NF([v/f[-1] for v in f])
    t = K.red([0, 1])
    c, b = 3*z*z/4, 12*z*z
    assert 0 < c < 1 and 65*z*z/2 > 26
    s = K.add(K.sc(1-c*c, t), K.c(65*z*z/2-26))
    signs = list(product((1, -1), repeat=2))
    A = [(Q(1), Q(0)), (Q(-1), Q(0))] + [(i*c, Q(j)) for i,j in signs]
    B = [(Q(5*i), j*b) for i,j in signs]
    # Invertible diagonal maps from these rational models preserve both ranks.
    for S, r in [(A,5), (B,4)]:
        assert rank([[1,x,y] for x,y in S]) == 3
        assert rank([qrow(p) for p in S]) == r
    # Express both sets in the same orthogonal basis of squared norms t,s.
    # No appeal to the simplified cross-distance formula in the paper.
    U = [(K.c(x), K.c(y)) for x,y in A]
    V = [(K.sc(x,K.inv(t)), K.sc(y,K.inv(s))) for x,y in B]

    def distance2(P, R):
        result = K.c(0)
        for x, y, w in zip(P,R,(t,s)):
            delta = K.add(x,K.sc(-1,y))
            result = K.add(result, K.mul(w,K.mul(delta,delta)))
        return result

    g = distance2(U[0], U[1])
    assert g == K.sc(4,t) and rank([K.c(1),g,K.mul(g,g)]) == 3
    n = z.denominator
    for i, P in enumerate(U):
        row = [distance2(P,R) for R in V]
        assert all(K.israt(w) for w in row)
        expected = [4,4,6,6] if i < 2 else [z,4*z,7*z,8*z]
        assert sorted(w[0] for w in row) == [length**2 for length in expected]
        assert all((length*n).denominator == 1 for length in expected)
        if z == 1:
            print("lengths", *(isqrt(w[0].numerator) for w in row))
    return disc(f)


D0 = disc(coeff(Q(0)))
assert D0 > 0 and square(D0)
D1 = verify(Q(1))
assert D1 == 2368180800 and 48663**2 < D1 < 48664**2
Ds = [D1]
for n in range(10000, 10024):
    if n % 17:
        D = verify(1 + Q(17,n))
        assert D > 0 and all(not square(D/old) for old in Ds)
        Ds.append(D)
print(len(Ds), "distinct discriminant square classes, ranks (5,4), degree 3,",
      24*len(Ds), "integer lengths verified after scaling")

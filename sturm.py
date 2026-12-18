"""Separate algebraic check using the proposal for PC-90284.
Set PYTHONPATH to its lensplane directory. No such dependency for tube.py.
"""

from parameters import Q, path, start, end
from count import Pair, count, H, V, polynomial, require
from flint import fmpq, fmpq_poly


def rational(v):
    return fmpq(v.numerator, v.denominator)


def solve(x, slope=1):
    a, b, c, e, m, n, p, s, d = map(rational, x)
    beta = 1 - 1 / d
    lens = (
        Pair(fmpq(0)),
        [Pair(a), Pair(b)],
        [Pair(c), Pair(e)],
        [m / beta, n / beta],
        [p / (d - 1), s / (d - 1)],
        beta,
    )
    F = polynomial(Pair(H - slope * V, V), *lens)
    p = [fmpq(0)] * 34
    for (i, j, k, l0), val in F.x.resultant(F.y, "v").terms():
        require(i <= 33 and j == k == l0 == 0)
        p[i] = val
    return count(fmpq_poly(p).numer())


if __name__ == "__main__":
    line = [(a + b) / 2 for a, b in zip(start, end)]
    assert solve(line) == 23
    print("normalized chord midpoint 23", flush=True)
    for slope in (2, 3, 17, 210):
        assert [solve(v, slope) for v in [start, line, path(Q(1, 2)), end]] == [
            31,
            23,
            31,
            31,
        ]
        print("inclination", slope, "31 23 31 31", flush=True)
    for j in range(25):
        k = solve(path(Q(j, 24)))
        assert k == 31
        print(j, k, flush=True)

"""Verify inverse-function disks for a rational quadratic parameter path."""

from parameters import start, end, bend
from flint import acb_poly as P, acb, arb, ctx
import json

ctx.prec = 200
r = arb(1) / 10**6


def q(x):
    return arb(x.numerator) / x.denominator


def bar(A):
    return P([v.conjugate() for v in A.coeffs()])


def coeff(t):
    return [
        q(a) * (1 - t) + q(b) * t + 4 * q(u) * t * (1 - t)
        for a, b, u in zip(start, end, bend)
    ]


def center(row):
    return P([acb(arb(x) / 10**15, arb(y) / 10**15) for x, y in row])


def residual(Z, X):
    a, b, c, e, m, n, p, q, d = X
    W = bar(Z)
    D = (W - a) * (W - b)
    Y = Z * D - m * (W - b) - n * (W - a)
    L = bar(Y) - c * bar(D)
    R = bar(Y) - e * bar(D)
    H = (d * Y - Z * D) * L * R - D * bar(D) * (p * R + q * L)
    return sum(abs(v) for v in H.coeffs())


def cert(x, z, E):
    a, b, c, e, m, n, p, q, d = x
    A = z.conjugate() - a
    B = z.conjugate() - b
    y = z - m / A - n / B
    C = y.conjugate() - c
    D = y.conjugate() - e
    u = m / A**2 + n / B**2
    v = p / C**2 + q / D**2
    f = d - 1 + v * u.conjugate()
    g = d * u + v
    norm = abs(f) - abs(g)
    bound = abs(norm)
    if not (abs(A) > r and abs(B) > r):
        return 0
    W = 1 + m / (abs(A) - r) ** 2 + n / (abs(B) - r) ** 2
    if not (abs(C) > r * W and abs(D) > r * W):
        return 0
    p1 = abs(C) - r * W
    p2 = abs(D) - r * W
    L = 2 * (
        (d + p / p1**2 + q / p2**2) * (m / (abs(A) - r) ** 3 + n / (abs(B) - r) ** 3)
        + W**2 * (p / p1**3 + q / p2**3)
    )
    err = E / (abs(A * B) ** 3 * abs(C) * abs(D))
    if bound > 2 * err / r + r * L:
        assert norm > 0 or norm < 0
        return 1 if norm > 0 else -1
    return 0


def scan(Z, X, E, mid=arb(0), rad=arb(1), depth=0):
    t = arb(mid, rad)
    sign = cert([a(t).real for a in X], Z(t), E)
    if sign:
        return sign, 1, depth
    assert depth < 16
    left, n, u = scan(Z, X, E, mid - rad / 2, rad / 2, depth + 1)
    k, m, v = scan(Z, X, E, mid + rad / 2, rad / 2, depth + 1)
    assert left == k
    return left, n + m, max(u, v)


def lower(Z):
    return abs(Z[0]) - sum(abs(v) for v in Z.coeffs()[1:])


parity = [1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1, 1, -1, -1, 1, -1, 1, -1, -1, 1]


def verify(data):
    assert len(data) == 24
    total = depth = 0
    old = []
    for k, table in enumerate(data):
        assert len(table) == 20
        X = coeff(P([2 * k + 1, 1]) * (arb(1) / 48))
        a, b, c, e, m, n, p, s, d = [v(arb(0, 1)).real for v in X]
        assert (
            0 < c < a < e < b
            and d > 1
            and d * c > a
            and d * c < b
            and d * e > b
            and all(v > 0 for v in [m, n, p, s])
        )
        Z = []
        count = 0
        for i, row in enumerate(table):
            assert all(type(x) is int and type(y) is int for x, y in row)
            assert 1 <= len(row) <= 11
            z = center(row)
            if i < 9:
                assert all(y == 0 for x, y in row)
            else:
                assert z(arb(0, 1)).imag > arb(1) / 2
            assert all(lower(z - w) > arb(4) / 100 for w in Z)
            sign, num, dep = scan(z, X, residual(z, X))
            assert sign == parity[i]
            count += num
            depth = max(depth, dep)
            Z.append(z)
        if k:
            assert all(abs(u(1) - v(-1)) < arb(1) / 10**10 for u, v in zip(old, Z))
        old = Z
        total += count
        print("panel", k + 1, "leaves", count, flush=True)
    print(
        "certified 9+2*11 roots, 480 center pieces;", total, "leaves; max depth", depth
    )


if __name__ == "__main__":
    import sys

    if not __debug__:
        raise RuntimeError("assertions required")
    with open(sys.argv[1] if len(sys.argv) > 1 else "centers.json") as f:
        verify(json.load(f))

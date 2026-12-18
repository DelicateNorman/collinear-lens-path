"""Second residual calculation by interpolation at complex arguments."""

import json
from flint import acb, arb, ctx
from tube import center, coeff, P, residual

ctx.prec = 320
N = 128
# Independently key in the numerical parameters from Table 2, c-normalize.
A = [1711, 5361, 704, 2676, 12363, 2647, 21903, 1676, 5570]
B = [24843, 73170, 10000, 36044, 219315, 43993, 386523, 29679, 54793]
U = [-2, 7, 0, 6, -85, -10, -147, 32, -26]


def values(t):
    return [
        (1 - t) * a + t * (arb(b) / 10000) + 4 * t * (1 - t) * u / 1000
        for a, b, u in zip(first, B, U)
    ]


def pole(x, z, w):
    a, b, c, e, m, n, p, q, d = x
    beta = 1 - 1 / d
    g = m / (beta * (w - a)) + n / (beta * (w - b))
    Y = w - beta * (m / (beta * (z - a)) + n / (beta * (z - b)))
    second = p / ((d - 1) * (Y - c)) + q / ((d - 1) * (Y - e))
    return (
        (z - g - second)
        * (d - 1)
        * (w - a)
        * (w - b)
        * ((z - a) * (z - b)) ** 2
        * (Y - c)
        * (Y - e)
    )


def check(row, X, params):
    z = acb.dft(
        [acb(arb(a) / 10**15, arb(b) / 10**15) for a, b in row]
        + [acb(0)] * (N - len(row))
    )
    y = [pole(x, w, z[(-j) % N].conjugate()) for j, (x, w) in enumerate(zip(params, z))]
    h = acb.dft(y, inverse=True)
    # Degree at most 92. The independently transformed tail must contain zero.
    assert all(u.contains(0) for u in h[93:])
    E = residual(center(row), X)
    gap = abs(sum(map(abs, h)) - E)
    assert gap < arb("1e-65")
    return gap.upper()


if __name__ == "__main__":
    first = [
        arb(a) / 1000 * (arb(1000) / 704) ** (1 if i < 4 else (2 if i < 8 else 0))
        for i, a in enumerate(A)
    ]
    unit = acb.dft([0, 1] + [0] * (N - 2))
    peak = arb(0)
    for k, table in enumerate(json.load(open("centers.json"))):
        X = coeff(P([2 * k + 1, 1]) * (arb(1) / 48))
        params = [values((j + 2 * k + 1) / 48) for j in unit]
        for row in table:
            peak = peak.max(check(row, X, params))
    print(
        "480 coefficient norm comparisons; 61440 complex samples; max upper bound", peak
    )

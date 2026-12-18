"""Exploratory continuation in the zero-source gauge used by Jung."""

import numpy as np

left = np.array([1.711, 5.361, 0.704, 2.676, 12.363, 2.647, 21.903, 1.676, 5.57])
right = np.array([2.4843, 7.317, 1, 3.6044, 21.9315, 4.3993, 38.6523, 2.9679, 5.4793])
# Wcol,31 upper-half seeds (Jung, Table 3). All data here are only for discovery.
seeds = np.array(
    [
        0.118209904 + 3.043216141j,
        1.994666340 + 3.198783837j,
        3.409982072 + 2.482217759j,
        3.568448420 + 2.332123035j,
        3.921253709 + 3.117006760j,
        4.216089164 + 1.030769299j,
        4.34448237 + 0.73287025j,
        5.235681717 + 2.166241442j,
        5.406379255 + 2.178994959j,
        6.419868388 + 1.285387718j,
        6.501284577 + 1.249524648j,
    ]
)


def scale(X, s):
    return X * np.array([s] * 4 + [s * s] * 4 + [1])


def func(x, z):
    a, b, c, e, m, n, p, q, d = x
    y = z - m / (z.conjugate() - a) - n / (z.conjugate() - b)
    val = d * y - z - p / (y.conjugate() - c) - q / (y.conjugate() - e)
    u = m / (z.conjugate() - a) ** 2 + n / (z.conjugate() - b) ** 2
    v = p / (y.conjugate() - c) ** 2 + q / (y.conjugate() - e) ** 2
    f = d - 1 + v * u.conjugate()
    g = d * u + v
    det = abs(f) ** 2 - abs(g) ** 2
    return val, f, g, det


def newton(x, z, n=12):
    for _ in range(n):
        val, f, g, det = func(x, z)
        z = z - (f.conjugate() * val - g * val.conjugate()) / det
    return z


x0 = scale(left, 1 / left[2])
z0 = newton(x0, seeds / left[2])
if __name__ == "__main__":
    print(z0, func(x0, z0)[3], max(abs(func(x0, z0)[0])))

"""Generate candidate center polynomials. Floating, not trusted."""

from parameters import path
from walk import z0, z1, newton, func
from scipy.optimize import brentq
import numpy as np
from numpy.polynomial.chebyshev import chebfit, cheb2poly
import json


def axes(x):
    a, b, c, e, m, n, p, q, d = x

    def y(z):
        return z - m / (z - a) - n / (z - b)

    def F(z):
        return d * y(z) - z - p / (y(z) - c) - q / (y(z) - e)

    roots = []
    for i, j in zip((-1000, a, b), (a, b, 1000)):
        g = [i] + [brentq(lambda z: y(z) - t, i + 1e-8, j - 1e-8) for t in (c, e)] + [j]
        for lo, r in zip(g, g[1:]):
            roots.append(brentq(F, lo + 1e-8, r - 1e-8, xtol=1e-14))
    return roots


def centers(panels, degree):
    u = np.cos(np.pi * np.arange(degree + 1) / degree)
    v = (np.arange(panels)[:, None] + (u[None, :] + 1) / 2) / panels
    t = np.unique(v.ravel())
    z = z0.copy()
    out = {}
    for k in t:
        x = np.array(path(k), float)
        z = newton(x, z)
        assert max(abs(func(x, z)[0])) < 1e-10
        out[k] = np.r_[axes(x), z]
    print("last error", max(abs(z - z1)))
    assert max(abs(z - z1)) < 1e-8
    data = []
    for row in v:
        y = np.array([out[k] for k in row])
        coeff = chebfit(u, y, degree).T
        tab = []
        for j, r in enumerate(coeff):
            p = cheb2poly(r)
            tab.append(
                [
                    [round(a.real * 10**15), 0 if j < 9 else round(a.imag * 10**15)]
                    for a in p
                ]
            )
        data.append(tab)
    return data


if __name__ == "__main__":
    with open("centers.json", "w") as f:
        json.dump(centers(24, 10), f, separators=(",", ":"))

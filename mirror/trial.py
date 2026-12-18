"""Generate untrusted polynomial centers using floating point."""

from segments import grid, start, end, center_lens
from fit import axes, z0, z1, func, newton, chebfit, cheb2poly
import numpy as np
import json


def fit(which, deg=10):
    z = [z0, z1][which].copy()
    U = np.array([start, end][which], float)
    X = np.array(center_lens, float)
    v = -np.cos(np.pi * np.arange(deg + 1) / deg)
    pieces = []
    for left, right in zip(grid, grid[1:]):
        roots = []
        for u in v:
            t = float(left) + float(right - left) * (u + 1) / 2
            x = (1 - t) * U + t * X
            z = newton(x, z)
            assert max(abs(func(x, z)[0])) < 1e-9
            roots.append(np.r_[axes(x), z])
        tab = []
        for i, r in enumerate(chebfit(v, roots, deg).T):
            tab.append(
                [
                    [round(a.real * 10**15), 0 if i < 9 else round(a.imag * 10**15)]
                    for a in cheb2poly(r)
                ]
            )
        pieces.append(tab)
    return pieces


if __name__ == "__main__":
    for which in [0, 1]:
        out = fit(which)
        with open("line%d.json" % which, "w") as file:
            json.dump(out, file, separators=(",", ":"))
        print(which, len(out))

"""Use the same disk test as in the first part, with the two new segments."""

import json
from segments import grid, coeff
from tube import arb, acb, center, lower, scan, residual, parity


def verify(which, data):
    N = len(data)
    assert N == len(grid) - 1
    total = depth = 0
    old = []
    for k, table in enumerate(data):
        assert len(table) == 20
        X = coeff(which, k)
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

    print(
        "certified 9+2*11 roots, ",
        N * 20,
        "center pieces;",
        total,
        "leaves; max depth",
        depth,
    )

    return [z(1) for z in old]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    ends = [verify(j, json.load(open("line%d.json" % j))) for j in [0, 1]]
    assert all(abs(x - y) < arb(1) / 10**10 for x, y in zip(*ends))
    print("common endpoint order checked")
    r = arb(1) / 10**6
    a = arb(59) / 25
    b = arb(41) / 5
    Z = [z + acb(arb(0, r), arb(0, r)) for z in ends[0][9:]]
    for z, j in zip(Z, [5, 3, 2, 1, 6, 0, 4, 7, 9, 8, 10]):
        image = (
            a * (z - 33 / (z.conjugate() - a) - (arb(21) / 5) / (z.conjugate() - b))
        ).conjugate()
        assert image.imag > 0
        assert all(abs(image - w) > 0 for i, w in enumerate(Z) if i != j)
        assert image.overlaps(Z[j])
    print("permutation checked: 05 13 46 89, fixed 2 7 10")

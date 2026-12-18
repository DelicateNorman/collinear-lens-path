"""Second residual route: physically parameterize the segment at roots of unity."""

from segments import coeff, grid
from fourier import check, N, acb, arb, ctx, A, B
import json

assert ctx.prec == 320
h = arb("2.36")
mid = [
    h,
    arb("8.2"),
    arb(1),
    arb(205) / 59,
    arb(33),
    arb("4.2"),
    arb(33),
    arb("4.2"),
    h * h,
]
unit = acb.dft([0, 1] + [0] * (N - 2))
for i, U in enumerate([A, B]):
    d = 10000 if i else 1000
    X0 = [
        arb(r) * arb(d) ** (a - 1) / arb(U[2]) ** a
        for r, a in zip(U, [1] * 4 + [2] * 4 + [0])
    ]
    top = arb(0)
    num = 0
    for k, table in enumerate(json.load(open("line%d.json" % i))):
        X = coeff(i, k)

        def point(j):
            return arb(grid[j].numerator) / grid[j].denominator

        ts = [(point(k) * (1 - z) + point(k + 1) * (1 + z)) / 2 for z in unit]
        params = [[x + (y - x) * t for x, y in zip(X0, mid)] for t in ts]
        for row in table:
            top = top.max(check(row, X, params))
            num += 1
    print(i, num, N * num, top)

"""Endpoint, chamber and inclined Sturm checks. See the README about the dependency."""

from segments import Q, center_lens, start, end
from quotient import test
from sturm import solve
from parameters import path


def rev(x):
    a, b, c, e, m, n, p, q, d = x
    assert c == 1
    return [
        d / a,
        d * e / a,
        Q(1),
        b / a,
        d * p / a**2,
        d * q / a**2,
        d * m / a**2,
        d * n / a**2,
        d,
    ]


def line(x, y, t):
    return [(1 - t) * u + t * v for u, v in zip(x, y)]


if __name__ == "__main__":
    assert rev(center_lens) == center_lens
    for x in [start, end]:
        assert rev(rev(x)) == x
    datasets = [
        start,
        end,
        center_lens,
        rev(start),
        rev(end),
        path(Q(1, 2)),
        line(start, end, Q(1, 2)),
    ]
    for j, x in enumerate(datasets):
        H, T = test(x)
        n = solve(x)
        print("test", j, "H", H, "T", T, "Sturm", n, flush=True)
        assert n == 9 + 2 * (T[0] - H[1]) == (23 if j == 6 else 31)
        assert (T == (11, 1)) == (n == 31)
    other = [Q(23, 10), Q(8), Q(1), Q(80, 23), Q(30), Q(4), Q(30), Q(4), Q(529, 100)]
    assert rev(other) == other
    for j in [0, 1, 3, 5, 8]:
        x = line(other, start, Q(j, 10))
        H, T = test(x)
        n = solve(x)
        print("second symmetric to first witness", j, H, T, n)
        assert n == 9 + 2 * (T[0] - H[1])
        assert (T == (11, 1)) == (n == 31)

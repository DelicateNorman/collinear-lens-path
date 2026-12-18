"""Use position units in which the first pole of the second plane is 1."""

from fractions import Fraction as Q


def fixed(raw, n):
    a, b, c, e, m, r, p, q, d = (Q(i, n) for i in raw)
    return [a / c, b / c, Q(1), e / c, m / c**2, r / c**2, p / c**2, q / c**2, d]


start = fixed([1711, 5361, 704, 2676, 12363, 2647, 21903, 1676, 5570], 1000)
end = fixed([24843, 73170, 10000, 36044, 219315, 43993, 386523, 29679, 54793], 10000)
bend = [Q(i, 1000) for i in [-2, 7, 0, 6, -85, -10, -147, 32, -26]]


def path(t):
    return [
        (1 - t) * a + t * b + 4 * t * (1 - t) * u for a, b, u in zip(start, end, bend)
    ]

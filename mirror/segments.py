"""Two independent straight segments from Jung's witnesses to a fixed lens."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from parameters import Q, start, end
from tube import P, q

h = Q(59, 25)
b = Q(41, 5)
center_lens = [h, b, Q(1), b / h, Q(33), Q(21, 5), Q(33), Q(21, 5), h * h]

grid = [Q(i, 1024) for i in [0, 1, 2, 4, 8, 16]] + [Q(i, 32) for i in range(1, 33)]


def coeff(which, k):
    left, right = grid[k : k + 2]
    t = P([q((left + right) / 2), q((right - left) / 2)])
    return [q(u) * (1 - t) + q(v) * t for u, v in zip([start, end][which], center_lens)]

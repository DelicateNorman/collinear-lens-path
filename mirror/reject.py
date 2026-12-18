"""Negative controls, with assertions enabled."""

import json
from copy import deepcopy
from verify import verify


def reject(which, data):
    try:
        verify(which, data)
    except AssertionError:
        return 1
    raise RuntimeError("corruption not rejected")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for j in [0, 1]:
        D = json.load(open("line%d.json" % j))
        n = reject(1 - j, D)
        for tab in [D[1:], D[::-1], [D[0][:-1]] + D[1:]]:
            n += reject(j, tab)
        for i in [0, 1, 8, 9, 11, 13, 18, 19]:
            t = deepcopy(D)
            t[0][i][0][0] += 10**11
            n += reject(j, t)
            t = deepcopy(D)
            t[0][i] = t[0][(i + 1) % 20]
            n += reject(j, t)
        print("line", j, "corruptions rejected", n)

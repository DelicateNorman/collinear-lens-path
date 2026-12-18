"""Deliberately damage the proposed path certificate."""

import json
from copy import deepcopy
from tube import verify

with open("centers.json") as f:
    data = json.load(f)


def rejected(v):
    try:
        verify(v)
    except AssertionError:
        return True
    return False


n = 0
for v in [data[1:], data[::-1], [data[0][:-1]] + data[1:]]:
    assert rejected(v)
    n += 1
for i in (0, 1, 8, 9, 12, 19):
    v = deepcopy(data)
    v[0][i][0][0] += 10**11
    assert rejected(v)
    n += 1
    v = deepcopy(data)
    v[0][i] = v[0][(i + 1) % 20]
    assert rejected(v)
    n += 1
print(n, "corrupted certificates rejected")

"""Exact plane-quotient calculation. No choice of a separating projection."""

from flint import fmpq as Q, fmpq_mpoly_ctx, fmpq_mat as Mat

R = fmpq_mpoly_ctx.get(("u", "v"))
u, v = R.gens()


def quartics(X):
    a, b, c, e, m, n, p, q, d = [Q(x.numerator, x.denominator) for x in X]
    assert 0 < c < a < e < b and a < d * c < b < d * e and min(m, n, p, q) > 0
    beta = 1 - 1 / d

    def G(z, w):
        def D(z):
            return (z - a) * (z - b)

        def U(z):
            return (m + n) * z - m * b - n * a

        J = (w - c) * D(z) - U(z)
        K = (w - e) * D(z) - U(z)
        return (z * D(w) - U(w) / beta) * J * K - D(w) * D(z) * (p * K + q * J) / (
            d - 1
        )

    # First use the two variable names as z,w. Then reduce in sum and product.
    A = 0 * u
    B = 0 * u
    for (i, j), r in G(u, v).terms():
        s, t = 0 * u, 0 * u + 1
        for k in range(i):
            s, t = u * s + t, -v * s
        for k in range(j):
            s, t = -t, v * s + u * t
        A += r * s
        B += r * t
    assert A.total_degree() == B.total_degree() == 4
    return A, B


def mon(n):
    return [u**i * v ** (d - i) for d in range(n + 1) for i in range(d + 1)]


def column(P):
    c = [Q(0)] * 55
    for (i, j), r in P.terms():
        h = i + j
        c[h * (h + 1) // 2 + i] = r
    return c


def actions(X):
    A, B = quartics(X)
    rel = [column(F * M) for F in (A, B) for M in mon(5)]
    M = mon(6)
    data = rel + [column(w) for w in M]
    E, k = Mat(data).transpose().rref()
    piv = [next(j for j in range(len(data)) if E[i, j]) for i in range(k)]
    assert k == 51 and sum(i < len(rel) for i in piv) == 39
    basis = [M[i - len(rel)] for i in piv if i >= len(rel)]
    D = Mat(
        [data[i] for i in piv] + [column(t * w) for t in [u, v] for w in basis]
    ).transpose()
    F, k = D.rref()
    assert k == 51 and all(F[i, i] == 1 for i in range(k))

    def block(s):
        return Mat([[F[i + 39, j + s] for j in range(12)] for i in range(12)])

    U, V = block(51), block(63)
    assert U * V == V * U
    return U, V, basis


def trace(X):
    return sum(X[i, i] for i in range(12))


def inertia(X):
    assert X == X.transpose()
    # Eigenvalues real. Count positive and negative roots of the characteristic
    # polynomial with multiplicity by sign variations, discarding zeros.
    a = X.charpoly().coeffs()

    def variations(e):
        seq = [c * e**j for j, c in enumerate(a) if c]
        return sum(x * y < 0 for x, y in zip(seq, seq[1:]))

    return variations(1), variations(-1)


def test(X):
    U, V, basis = actions(X)
    identity = Mat([[int(i == j) for j in range(12)] for i in range(12)])

    def power(X, n):
        a = identity
        for _ in range(n):
            a = a * X
        return a

    def act(P):
        (((i, j), r),) = list(P.terms())
        assert r == 1
        return power(U, i) * power(V, j)

    A = list(map(act, basis))
    W = 4 * V - U * U

    def table(Z):
        return Mat([[trace(L * M) for L in A] for M in [Z * R for R in A]])

    H = table(identity)
    T = table(W)
    assert H * W == T
    return inertia(H), inertia(T)

from start import func, newton, right, x0, z0
import numpy as np

z1 = newton(
    right,
    np.array(
        [
            1.3726 + 4.43249j,
            2.34497 + 4.40144j,
            4.99404 + 3.04411j,
            5.60966 + 2.13558j,
            5.02110 + 4.28281j,
            5.74117 + 1.7818j,
            6.00987 + 1.03057j,
            7.112 + 2.86184j,
            7.17628 + 2.87414j,
            8.74419 + 1.57158j,
            8.78538 + 1.55069j,
        ]
    ),
)


def walk(t, h=1):
    x = x0 * (1 - t) + right * t
    z = z0 * (1 - t) + z1 * t
    for _ in range(12):
        val, f, g, det = func(x, z)
        if max(abs(val)) < 2e-13:
            break
        dz = np.column_stack([np.diag(f + g), 1j * np.diag(f - g)])
        B = np.eye(9) * x
        B[2, 2] = 0
        dx = np.column_stack(
            [(func(x + e * 1e-6, z)[0] - func(x - e * 1e-6, z)[0]) / 2e-6 for e in B]
        )
        J = np.column_stack([dx, h * dz])
        y = np.linalg.lstsq(
            np.vstack([J.real, J.imag]), -np.r_[val.real, val.imag], rcond=None
        )[0]
        x = x + y[:9] @ B
        z = z + h * (y[9:20] + 1j * y[20:])
    return x, z


if __name__ == "__main__":
    for h in [0.3, 1, 3, 10, 30, 100]:
        D = []
        for t in np.linspace(0, 1, 101):
            x, z = walk(t, h)
            val, f, g, det = func(x, z)
            assert max(abs(val)) < 1e-11
            D.append(det * np.sign(func(x0, z0)[3]))
        print(h, np.min(D, axis=0).round(4))

"""Exact sign thresholds: finite Born-rule and completeness checks with NumPy."""

import numpy as np


def check(actual, expected, label):
    if not np.allclose(actual, expected, rtol=0, atol=1e-12):
        raise ArithmeticError(label)


def phase_test(m, k):
    # Form the two ensembles before taking any partial transpose.
    n = m + 1
    basis = np.eye(n * n)
    a, b = basis[n::n], basis[1:n]
    plus, minus = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)
    diff = (plus.T @ plus - minus.T @ minus) / m

    def pt(x, d):
        return x.reshape((d,) * 4).transpose(0, 3, 2, 1).reshape(d * d, -1)

    pair = np.eye(k).ravel() / np.sqrt(k)
    signal_eigs = np.linalg.eigvalsh(pt(diff, n))
    pair_eigs = np.linalg.eigvalsh(pt(np.outer(pair, pair), k))
    check(np.sum(abs(signal_eigs)), 2 / np.sqrt(m), "signal trace norm")
    check(np.sum(abs(pair_eigs)), k, "resource trace norm")
    check(np.sum(abs(np.outer(signal_eigs, pair_eigs))) / 2,
          k / np.sqrt(m), "PPT upper bound")


def cyclic_test(m, d):
    # Each interval is used once, even if sets coincide when d=m.
    filters = np.zeros((m, m + 1))
    filters[:, 0] = 1 / np.sqrt(m)
    for i in range(m):
        filters[i, 1 + (i + np.arange(d)) % m] = 1 / np.sqrt(d)
    check((filters**2).sum(axis=0), 1, "filter completeness")
    for j in range(1, m + 1):
        for sign in (-1, 1):
            success = mass = 0.0
            for row in filters:
                a, b = row[j] / np.sqrt(2), sign * row[0] / np.sqrt(2)
                if a == 0:  # Bob rejects outside the interval and guesses.
                    mass += b**2
                    success += b**2 / 2
                    continue
                # A corrected interval receiver preserves the two amplitudes.
                for x in (-1, 1):
                    for y in (-1, 1):
                        prob = abs((x * a + y * b) / 2)**2
                        mass += prob
                        success += prob * (x * y == sign)
            check(mass, 1, "all trials")
            check(2 * success - 1, np.sqrt(d / m), "filtered bias")


def forward(k, empty):
    start = int(empty)
    omega = np.exp(2j * np.pi / k)
    for l in range(start, k):
        # Rows are Alice's outcomes, columns Bob's.
        a = np.roll(np.eye(k), l, axis=0) / np.sqrt(k)
        b = np.roll(np.eye(k), -l, axis=1) / np.sqrt(k)
        check(a, b, "opposite controlled shifts")
        for u, v in zip(*np.nonzero(a)):
            decoded = (u - v) % k
            if decoded != l or (empty and decoded == 0):
                raise ArithmeticError("digit decoding")
            for z in range(k):
                alice_path = a[u, v] * omega**(-z*l) * omega**(z*decoded)
                check(alice_path, b[u, v], "phase after Fourier erasure")


def vacuum_bound(k, rng):
    # Test the complex inequality, including phase conventions in the bras.
    for _ in range(120):
        z = rng.normal(size=(k, 4)) + 1j * rng.normal(size=(k, 4))
        q, _ = np.linalg.qr(z[:, :2])
        a, b = q[:, 1], q[:, 0].conj()
        c, d = z[:, 2], z[:, 3]
        check(a @ b, 0, "vacuum orthogonality")
        prod = np.linalg.norm(c) * np.linalg.norm(d)
        wedge = np.sqrt(max(0, prod**2 - abs(c @ d)**2))
        if 2 * abs((c @ b) * (a @ d)) > prod + wedge + 1e-12:
            raise ArithmeticError("two-column bound")
    return int(k * (k-1) * (1 + np.sqrt(1-1/k))**2 / 4)


if __name__ == "__main__":
    for bins in range(1, 12):
        for rank in range(1, 6):
            phase_test(bins, rank)
            for capacity in (rank, rank**2):
                cyclic_test(bins, min(bins, capacity))
    for rank in range(1, 10):
        for allow_empty in (False, True):
            forward(rank, allow_empty)
    rng = np.random.default_rng(514)
    ranks = [2, 3, 4, 8, 32]
    bounds = [vacuum_bound(k, rng) for k in ranks]
    if bounds != [1, 4, 10, 52, 976]:
        raise ArithmeticError("integer upper bounds")
    print("PASS sign ensembles, cyclic filters and one-way correction")
    print("Vacuum upper bounds at ranks", ranks, "are", bounds)

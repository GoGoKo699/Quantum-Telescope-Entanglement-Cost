"""Finite checks for science/entropy.md. Run with python -O verification/entropy.py.

All sign and bin probabilities come from explicit local measurements.
The contraction checks integrate over every interval of constant tail sets.
"""

import numpy as np


TOL = 2e-11


def close(actual, expected, label):
    if not np.allclose(actual, expected, rtol=0, atol=TOL):
        error = np.max(np.abs(actual - expected))
        raise ArithmeticError(f"{label}: maximum error {error}")


def at_most(value, bound, label):
    if not value <= bound + TOL:
        raise ArithmeticError(f"{label}: {value} exceeds {bound}")


def complete(bras, label):
    """Rows are the bras of rank-one effects, including their weights."""
    close(bras.conj().T @ bras, np.eye(bras.shape[1]), label)


def inputs(m, weights):
    """Bipartite amplitudes indexed by sign, bin, Alice, Bob.

    Each side orders its local basis as (signal, resource), with vacuum 0.
    The two signs are ordered +, -. Each input is separately normalized.
    """
    signals = np.zeros((2, m, m + 1, m + 1))
    j = np.arange(m)
    signals[:, j, j + 1, 0] = 1
    signals[0, j, 0, j + 1] = 1
    signals[1, j, 0, j + 1] = -1
    return np.kron(signals / np.sqrt(2), np.diag(np.sqrt(weights)))


def check_bias(probs, target, label):
    """probs[true sign, bin, reported sign] includes every transcript."""
    close(probs.sum(axis=2), 1, label + " normalization")
    success = (probs[0, :, 0].mean() + probs[1, :, 1].mean()) / 2
    close(2 * success - 1, target, label + " bias")


def check_one_way(m, p):
    weights = np.full(m, p / m)
    weights[0] += 1 - p
    states = inputs(m, weights)
    d = m * (m + 1)
    a, b, s, i = np.indices((m + 1, m, m + 1, m))
    phases = a * s / (m + 1) + (b + s) * (i + 1) / m
    alice = np.exp(2j * np.pi * phases).reshape(d, d) / np.sqrt(d)
    complete(alice, "Alice Fourier basis")

    probs = np.zeros((2, m, 2))
    for bra in alice:
        # Rows contain Bob's unnormalized state vectors, one per bin.
        bob = bra @ states
        rho = bob.swapaxes(-1, -2) @ bob.conj() / m
        values, vectors = np.linalg.eigh(rho[0] - rho[1])
        measurement = vectors.conj().T
        complete(measurement, "Bob eigenbasis")
        # A nonnegative eigenvalue gives the + decision.
        for guess, mask in enumerate((values >= 0, values < 0)):
            amplitudes = bob @ measurement[mask].T
            probs[:, :, guess] += np.sum(np.abs(amplitudes) ** 2, axis=-1)

    target = np.sqrt(weights).sum() / np.sqrt(m)
    at_most(np.sqrt(p), target, "one-way lower bound")
    check_bias(probs, target, f"one-way M={m}, p={p}")


def xor_branches(states, m):
    """Order each branch with the XOR-one party first."""
    basis = np.eye((m + 1) ** 2).reshape(m + 1, m + 1, -1)
    odd = np.vstack((basis[1:, 0], basis[0, 1:]))
    even = np.vstack((basis[0, 0], basis[1:, 1:].reshape(m * m, -1)))
    complete(np.vstack((odd, even)), "XOR sectors")
    branches = []
    for pair in (states, states.swapaxes(-1, -2)):
        branch = odd @ pair @ even.T
        close(np.sum(np.abs(branch) ** 2, axis=(-2, -1)), 0.5, "XOR weight")
        branches.append(branch)
    return branches


def check_two_way(m, p):
    weights = np.r_[1 - p, np.full(m, p / m)]
    branches = xor_branches(inputs(m, weights), m)
    probs = np.zeros((2, m, 2))
    sender = []
    for shift in range(m):
        for phase in range(m):
            z = np.exp(2j * np.pi * phase * np.arange(m) / m)
            unitary = np.roll(np.diag(z), shift, axis=0)
            bell = unitary.T.reshape(-1) / np.sqrt(m)
            for r in (1, -1):
                bra = np.r_[1 / m, r * bell.conj()] / np.sqrt(2)
                sender.append(bra)
                # Fold the correction and the final +/- basis into one matrix.
                eye = np.eye(m)
                correction = r * unitary.T
                receiver = np.block([[eye, correction],
                                     [eye, -correction]]) / np.sqrt(2)
                complete(receiver, "corrected sign basis")
                for branch in branches:
                    amplitudes = receiver @ (branch @ bra)[..., None]
                    amplitudes = amplitudes.reshape(2, m, 2, m)
                    probs += np.sum(np.abs(amplitudes) ** 2, axis=-1)

    complete(np.array(sender), "vacuum and Bell effects")
    check_bias(probs, 2 * np.sqrt(p * (1 - p)), f"two-way M={m}, p={p}")


def envelope(z):
    return 2 * np.sqrt(z * (1 - z)) if z <= 0.5 else 1.0


def split(u, cutoff):
    """Normalized head and tail directions, masses and scaled head sum."""
    head = u**2 >= cutoff
    parts = np.column_stack((u * head, u * ~head))
    lengths = np.linalg.norm(parts, axis=0)
    directions = parts / np.where(lengths > 0, lengths, 1)
    return directions, lengths, np.sqrt(cutoff) * u[head].sum()


def check_contraction(m, weights, matrix):
    close(weights.sum(), 1, "Schmidt normalization")
    at_most(np.linalg.norm(matrix, 2), 1, "operator norm")
    at_most(np.max(np.abs(matrix)), 1 / np.sqrt(m), "entry bound")
    u = np.sqrt(weights)
    bias = np.real(u @ matrix @ u)
    surprise = -np.log(weights) / np.log(m)
    h = weights @ surprise
    cuts = np.unique(np.clip(np.r_[0, surprise, 1 - surprise, 1], 0, 1))
    mean_tail = mean_error = mean_envelope = 0.0
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        t = (lo + hi) / 2
        right, a, g = split(u, m ** (-t))
        left, b, other_g = split(u, m ** (t - 1))
        x, y = a[1] ** 2, b[1] ** 2
        A = np.outer(b, a)
        B = left.T @ matrix @ right
        at_most(np.linalg.norm(B, 2), 1, "compressed operator norm")
        close((A * B).sum().real, bias, "compressed bias")
        bound = envelope((x + y) / 2)
        if x + y <= 1:
            c = A[0, 0] - np.sqrt(x * y)
            residual = A.copy()
            residual[0, 0] -= c
            nuclear = np.linalg.svd(residual, compute_uv=False).sum()
            close(nuclear, A[0, 1] + A[1, 0], "residual nuclear norm")
            at_most(abs((residual * B).sum()), nuclear, "norm duality")
            at_most(nuclear, bound, "concave envelope")
            at_most(c * abs(B[0, 0]), g * other_g, "removed entry")
        at_most(bias, bound + g * other_g, "pointwise bound")
        # The powers of m in g(t)g(1-t) cancel within each interval.
        mean_tail += (hi - lo) * x
        mean_error += (hi - lo) * g * other_g
        mean_envelope += (hi - lo) * bound

    close(mean_tail, weights @ np.minimum(surprise, 1), "tail integral")
    at_most(mean_error, 1 / np.log(m), "integrated error")
    at_most(mean_envelope, envelope(h), "Jensen bound")
    at_most(bias, envelope(h) + 1 / np.log(m), "entropy bound")


def main():
    bins = (1, 2, 3, 4, 5)
    parameters = (0.0, 0.03, 0.25, 0.5, 0.9, 1.0)
    for m in bins:
        for p in parameters:
            check_one_way(m, p)
            check_two_way(m, p)
    print(f"Both receivers passed {len(bins) * len(parameters)} cases each.")

    for m in (13, 31, 64):
        # A real contraction attaining the limiting bias, then a complex
        # contraction with several distinct head/tail transitions.
        star = np.zeros((m + 1, m + 1))
        star[0, 1:] = star[1:, 0] = 1 / np.sqrt(m)
        check_contraction(m, np.r_[0.75, np.full(m, 0.25 / m)], star)
        fourier = np.fft.fft(np.eye(m + 1), norm="ortho")
        weights = np.r_[0.74, 0.13, 0.08, np.full(m - 2, 0.05 / (m - 2))]
        check_contraction(m, weights, 0.6 * star + 0.4 * fourier)
    print("All six contraction and entropy checks passed.")


if __name__ == "__main__":
    main()

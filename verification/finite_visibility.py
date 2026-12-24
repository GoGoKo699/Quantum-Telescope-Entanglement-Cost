#!/usr/bin/env python3
"""Two independent four-bin blocks, one Bell pair and Alice-to-Bob messages.

Run with Python 3 and NumPy. The parameter is the common sign mean v at v=0.
All Fisher information values are totals for two blocks. Each site uses 0 for
vacuum and 1,...,4 for occupied bins. The script constructs a finite Alice POVM
and evaluates the classical FI of Bob's SLD eigenbasis directly from raw kets.
"""
from fractions import Fraction as Q
from itertools import product

import numpy as np


X = Q(16, 5)
BINS = range(1, 5)
TOL = 2e-12


def seed(x, move=False, erase=False):
    """The output qubit index comes first, followed by Alice's two labels."""
    k = np.zeros((2, 5, 5))
    k[0, 0, 0] = 1
    k[0, 1, 0], k[1, 2, 0] = np.sqrt([float(x), 4 - float(x)])
    k[0, 0, 1] = k[1, 0, 2] = np.sqrt(2)
    k[0, 1, 1] = k[1, 2 if move else 1, 2] = np.sqrt(8)
    if erase:
        k[0] += k[1]
        k[1] = 0
    return k


def raw_ensemble():
    """Return 64 normalized kets and their probability scores s+t at zero."""
    states, scores = [], []
    for j, h in product(BINS, repeat=2):
        for s, t in product((-1, 1), repeat=2):
            # Indices are Alice 1, Alice 2, Bob 1, Bob 2.
            psi = np.zeros((5, 5, 5, 5))
            psi[j, h, 0, 0] = 0.5
            psi[0, h, j, 0] = s / 2
            psi[j, 0, 0, h] = t / 2
            psi[0, 0, j, h] = s * t / 2
            states.append(psi)
            # Each ket has probability (1+s*v)(1+t*v)/64.
            scores.append(s + t)
    return np.array(states), np.array(scores)


STATES, SCORES = raw_ensemble()


def moments(k):
    """Unnormalized moments for a specified map from Alice to Bob's qubit."""
    y = np.einsum('rij,nijab->nrab', k, STATES).reshape(64, 50)
    return y.T @ y / 64, y.T @ (SCORES[:, None] * y) / 64


def check_twirl(k):
    """Check the finite, rank-one Alice measurement, including its scale.

    Write U=U1 x U2 for independent signed cyclic shifts of occupied bins.
    Bob applies U to undo the action on his two blocks since each ensemble is
    invariant under U on both sites. He also undoes the real Pauli V. The
    Alice bra has entries sqrt(2/N) (V K U)[r,ij] on |ij> |r>. Contracting
    her Bell half gives V K U / sqrt(N). The Pauli average depolarizes the
    qubit, signs remove off-diagonals and shifts average the squared weights
    to 1 per input basis state. This makes the sum of effects the identity.
    """
    shifts = []
    for shift in range(4):
        for signs in product((-1, 1), repeat=4):
            u = np.eye(5)
            u[1:, 1:] = np.roll(np.diag(signs), shift, axis=0)
            shifts.append(u)
    u = np.array(shifts)
    v = np.array([np.eye(2), [[0, 1], [1, 0]],
                  [[1, 0], [0, -1]], [[0, -1], [1, 0]]])
    n = len(v) * len(u)**2
    bras = np.einsum('ark,kij,bip,cjq->abcpqr', v, k, u, u, optimize=True)
    bras *= np.sqrt(2 / n)
    matrix = bras.reshape(n, 50)
    residual = np.max(np.abs(matrix.T @ matrix - np.eye(50)))
    assert residual < TOL
    # Check two branches at the density-matrix and derivative levels.
    rho, drho = moments(k)
    for a, b, c in [(0, 15, 15), (3, 26, 51)]:
        bell_map = bras[a, b, c].transpose(2, 0, 1) / np.sqrt(2)
        undo = np.kron(v[a].T, np.kron(u[b], u[c]))
        for actual, expected in zip(moments(bell_map), (rho, drho)):
            np.testing.assert_allclose(n * (undo @ actual @ undo.T),
                                       expected, atol=TOL, rtol=0)
    print(f"Alice POVM: {n} outcomes, max completeness error {residual:.3g}")


def measured_fi(k):
    """Compute the SLD, then use probabilities in its fixed eigenbasis."""
    rho, drho = moments(k)
    np.testing.assert_allclose([rho.trace(), drho.trace()], [1, 0], atol=TOL)
    values, vectors = np.linalg.eigh(rho)
    sums = values[:, None] + values[None, :]
    deriv = vectors.T @ drho @ vectors
    sld = np.divide(2 * deriv, sums, out=np.zeros_like(deriv), where=sums > TOL)
    sld = vectors @ sld @ vectors.T
    np.testing.assert_allclose((sld @ rho + rho @ sld) / 2, drho, atol=TOL)
    _, basis = np.linalg.eigh(sld)
    p = np.diag(basis.T @ rho @ basis)
    dp = np.diag(basis.T @ drho @ basis)
    keep = p > TOL
    # Zero-probability outcomes have zero derivative. No postselection.
    assert abs(p[keep].sum() - 1) < TOL and np.all(np.abs(dp[~keep]) < TOL)
    fi = np.sum(dp[keep]**2 / p[keep])
    assert abs(fi - np.trace(drho @ sld)) < TOL
    return fi


def exact_fi(x, move=False):
    """Analytic FI for orthogonal seed columns in each occupied sector.

    In units of 1/64, rho has blocks diag(1,0), diag(x,4-x), 2I and 8I.
    Derivative edges between neighboring sectors contribute 4|d_ab|^2
    divided by the sum of the two diagonal entries, in the same units.
    """
    x = Q(x)
    singles = (x / (1 + x) + (4 - x) / (5 - x) + Q(4, 3)) / 4
    other = 4 - x if move else x
    doubles = Q(1, 5) + (x / (8 + x) + other / (8 + other)) / 2
    return singles + doubles


def separate(d):
    """Single-block optimum for a maximally entangled pair of rank d.

    For each refined outcome let a be its vacuum weight and b_i the d
    eigenvalues of its occupied block. Total FI is (2/4) sum a*b_i/(a+b_i).
    The sums of a (repeated d times) and b_i are d and 4. Concavity and
    homogeneity give the bound below, attained at b_i = 4*a/d.
    """
    return Q(2 * d, 4 + d)


def optimize_family():
    """Enclose the unique maximum for fixed support (11,12), 0 <= x <= 4."""
    # F'' = -1/[2(1+x)^3] - 1/[2(5-x)^3] - 16/(8+x)^3 < 0.
    def slope(x):
        return (1 / (1 + x)**2 - 1 / (5 - x)**2) / 4 + 8 / (8 + x)**2

    low, high = Q(0), Q(4)
    assert slope(low) > 0 > slope(high)
    for _ in range(64):
        x = (low + high) / 2
        if slope(x) > 0:
            low = x
        else:
            high = x
    return (low + high) / 2


def main():
    baseline = max(separate(a) + separate(b)
                   for a, b in product((1, 2), repeat=2) if a * b <= 2)
    predicted = exact_fi(X)
    assert (baseline, predicted, predicted - baseline) == (Q(16, 15), Q(353, 315), Q(17, 315))
    print(f"Fixed separate allocation: {baseline}. Seed prediction: {predicted}. "
          f"Gain: {predicted - baseline}.")
    check_twirl(seed(X))
    # In the erased case B=C=4 and D=16 on one common coordinate.
    erased = (Q(32, 5) + (64 + 16 * X) / 20) / 16
    for label, k, expected in [
        ("specified", seed(X), predicted),
        ("balanced", seed(2), exact_fi(2)),
        ("move 12 to 22", seed(X, move=True), exact_fi(X, move=True)),
        ("erase qubit labels", seed(X, erase=True), erased),
    ]:
        fi = measured_fi(k)
        assert abs(fi - float(expected)) < TOL
        print(f"{label:20s} exact {str(expected):>9s}   raw measured FI {fi:.15f}")
    assert exact_fi(2) == baseline and exact_fi(X, move=True) < baseline
    x = optimize_family()
    best = exact_fi(x)
    assert best > predicted and abs(measured_fi(seed(x)) - float(best)) < TOL
    print(f"Within this one-parameter family: x = {float(x):.14f}, "
          f"FI = {float(best):.15f}.")


if __name__ == "__main__":
    main()

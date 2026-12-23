"""Numerical checks for two coherent timestamp receivers. Requires NumPy.

Run with `python verification/timing.py` from the repository root.
Local matrices have axes (output, input bin, resource index), with bin 0
reserved for vacuum. The last axis of each *joint* map is a reference
register ordered as vacuum, all Alice paths, then all Bob paths. Comparing
the resulting complex tensors checks an unnormalized maximally entangled
probe, including every path and reference coherence, for each transcript.
"""

from itertools import product

import numpy as np


def check(actual, expected, context):
    """Fail on shape mismatches, nonfinite values or absolute errors above 1e-12."""
    if actual.shape != expected.shape:
        raise ValueError(f"{context}: shapes {actual.shape} and {expected.shape}")
    error = np.max(np.abs(actual - expected))
    if not np.isfinite(error) or error > 1e-12:
        raise ValueError(f"{context}: maximum absolute error {error:.3g}")


def effect(op):
    matrix = op.reshape(op.shape[0], -1)
    return matrix.conj().T @ matrix


def compose(after, before):
    """Apply two local operators in sequence, preserving both input axes."""
    matrix = after.reshape(after.shape[0], -1) @ before.reshape(before.shape[0], -1)
    return matrix.reshape(after.shape[0], *before.shape[1:])


def weyls(k):
    """Return X^a Z^b in dimension k, including non-real phases for k > 2."""
    phases = np.exp(2j * np.pi * np.arange(k) / k)
    return [np.roll(np.diag(phases**b), a, axis=0)
            for a, b in product(range(k), repeat=2)]


def joint(left, right):
    """Contract the resource indices with |Phi_k> on the promised inputs."""
    k = left.shape[2]
    vacuum = left[:, 0] @ right[:, 0].T
    alice = np.einsum("ajx,bx->abj", left[:, 1:], right[:, 0])
    bob = np.einsum("ax,bjx->abj", left[:, 0], right[:, 1:])
    return np.concatenate((vacuum[:, :, None], alice, bob), axis=2) / np.sqrt(k)


def crossed_local(u, alice):
    """One outcome before the opposite station's message is known."""
    k = len(u)
    op = np.zeros((2 * k, 1 + k * k, k), complex)
    op[:k, 0] = np.eye(k) / k
    for s, t in product(range(k), repeat=2):
        keep, send = (t, s) if alice else (s, t)
        op[k + keep, 1 + k * s + t] = u[:, send] / np.sqrt(k)
    return op


def corrected(op, other):
    """Apply the inverse Weyl only on the flag-zero subspace."""
    k = len(other)
    result = op.copy()
    result[:k] = np.einsum("ij,jbx->ibx", other.conj().T, op[:k])
    return result


def check_crossed(k):
    n = k * k
    basis = weyls(k)
    alice = [crossed_local(u, True) for u in basis]
    bob = [crossed_local(u, False) for u in basis]
    for name, ops in [("Alice", alice), ("Bob", bob)]:
        check(sum(map(effect, ops)), np.eye((n + 1) * k), f"K={k} {name}")
    for p, u in enumerate(basis):
        check(u.conj().T @ u, np.eye(k), f"K={k} Weyl {p}")

    # The split label (t,s) must match on both paths, with flags 10 or 01.
    target = np.zeros((2 * k, 2 * k, 2 * n), complex)
    for j in range(n):
        s, t = divmod(j, k)
        target[k + t, s, j] = target[t, k + s, n + j] = 1 / k**2
    for p, q in product(range(n), repeat=2):
        a = corrected(alice[p], basis[q])
        b = corrected(bob[q], basis[p])
        # Drop the double vacuum, which is outside this receiver's promise.
        check(joint(a, b)[:, :, 1:], target, f"K={k} outcomes {p},{q}")
    print(f"PASS crossed K={k}, bins={n}, outcome pairs={n*n}")


def extension(vacuum, group, rest, n, m):
    """Block-diagonal local operator for bins 0, 1..m, and m+1..n."""
    blocks = [vacuum] + [group] * m + [rest] * (n - m)
    return np.einsum("ij,ixy->ixjy", np.eye(n + 1), np.array(blocks)).reshape(
        (n + 1) * vacuum.shape[0], n + 1, vacuum.shape[1]
    )


def success_maps(u, r, embed, n):
    """Alice decodes the bin. Bob teleports it or emits a coherent dummy.

    The maps need only act on the reachable subspaces after success.
    Their effects are checked against those subspace projectors below.
    """
    m = len(u)
    a = np.zeros((2 * m, n + 1, m + 1), complex)
    b = np.zeros((2, n + 1, m + 1), complex)
    a[:m, 0] = u.conj().T @ embed.T
    a[m:, 1:m + 1, r] = np.eye(m)
    b[0, 0, r] = 1 / m
    b[1, 1:m + 1] = (embed @ u).T / np.sqrt(m)
    return a, b


def check_vacuum(d):
    """Check one induction step with a group of m=d-1 bins.

    The continuation is compared to a fresh smaller instance on *every*
    input. At d=2 this is a rank-one pair with only the vacuum left.
    """
    m = d - 1
    n = d * m // 2
    identity = np.eye(d)
    zero = np.zeros_like(identity)
    full = np.eye((n + 1) * d)
    alice_total = np.zeros_like(full)
    target = np.zeros((2 * m, 2, 1 + 2 * n), complex)
    for j in range(1, m + 1):
        target[m + j - 1, 0, j] = target[j - 1, 1, n + j] = 1 / (m * np.sqrt(d))

    for r in range(d):
        tag = f"d={d} r={r}"
        embed = np.delete(identity, r, axis=1)
        p = np.outer(identity[r], identity[r])
        q = identity - p
        weak = q / np.sqrt(m)
        alice = extension(weak, p, weak, n, m)
        alice_total += effect(alice)
        yes = extension(p, identity, zero, n, m)
        no = extension(q, zero, identity, n, m)
        check(effect(yes) + effect(no), full, f"{tag} Bob's decision")

        # Only |r> survives in the occupied Alice branch. In the occupied
        # Bob branch, the shared index cannot be r. Check both restrictions.
        a_support = extension(q, p, zero, n, m)
        b_support = extension(p, q, zero, n, m)
        accepted = joint(alice, yes)
        check(joint(alice, compose(b_support, yes)), accepted, f"{tag} Bob support")
        check(joint(compose(a_support, alice), yes), accepted, f"{tag} Alice support")
        bob_total = np.zeros_like(full, dtype=complex)
        for h, u in enumerate(weyls(m)):
            a, b = success_maps(u, r, embed, n)
            check(effect(a), a_support.reshape(full.shape), f"{tag} correction {h}")
            bob_total += effect(b)
            leaf = joint(compose(a, alice), compose(b, yes))
            check(leaf, target, f"{tag} Bell outcome {h}")
        check(bob_total, b_support.reshape(full.shape), f"{tag} teleportation completeness")

        # Keep the old bin numbers and embed the rank-m pair in the
        # complement of r. This avoids a convention for renumbering bins.
        expected = np.zeros(((n + 1) * d, (n + 1) * d, 1 + 2 * n))
        pair = (embed @ embed.T) / np.sqrt(m * d)
        expected[:d, :d, 0] = pair
        for j in range(m + 1, n + 1):
            rows = slice(j * d, (j + 1) * d)
            expected[rows, :d, j] = expected[:d, rows, n + j] = pair
        check(joint(alice, no), expected, f"{tag} continuation")
    check(alice_total, full, f"d={d} Alice completeness")
    print(f"PASS vacuum d={d}, bins={n}, success leaves={d*m*m}, continuations={d}")


if __name__ == "__main__":
    for rank in range(1, 5):
        check_crossed(rank)
    for rank in range(2, 6):
        check_vacuum(rank)

# One pair carries a digit in either direction

Suppose exactly one photon arrived in one of $`M\le K^2`$ bins. Write the bin number minus one as $`Ks+t`$, with both digits in $`\{0,\ldots,K-1\}`$. A local vacuum is denoted by $`v`$.

**Goal.** Put the low digit at Alice and the high digit at Bob. Whichever station received the photon already holds both digits. It only needs to send one. Even the records of this operation must leave its direction hidden.

## The local measurement

Alice keeps $`t`$ if occupied and Bob keeps $`s`$ if occupied. They will teleport the other digit using the same entangled pair. For each local outcome use **one** Kraus operator on both sectors. Measuring whether to teleport would lose the path coherence.

Let $`X|x\rangle=|x+1\bmod K\rangle`$ and $`Z|x\rangle=e^{2\pi i x/K}|x\rangle`$. Index the $`K^2`$ matrices $`X^aZ^b`$ by $`p=(a,b)`$ and write them as $`U_p`$. Their entries obey

```math
\sum_p (U_p)_{xs}^*(U_p)_{yr}
=K\delta_{xy}\delta_{sr}.
```

Indeed the sum over phases forces equal input digits, and the shift then fixes the row. The pair is $`K^{-1/2}\sum_x|x,x\rangle`$. Each local output contains a path flag followed by one digit. Alice's instrument is

```math
\begin{aligned}
 A_p|v,x\rangle &= K^{-1}|0,x\rangle,\\
 A_p|s,t,x\rangle &=
 \frac{(U_p)_{xs}}{\sqrt K}|1,t\rangle .
\end{aligned}
```

Bob's outcome is $`q`$. Use the same vacuum rule and set

```math
 B_q|s,t,x\rangle =
 \frac{(U_q)_{xt}}{\sqrt K}|1,s\rangle .
```

The flags make the cross terms in the completeness relation vanish. The vacuum contributes $`K^2/K^2=1`$, and the entry identity gives the identity on the occupied sector, including when only part of the grid is used.

## What the messages do

The stations exchange $`p,q`$ simultaneously. On flag zero Alice applies $`U_q^\dagger`$ and Bob applies $`U_p^\dagger`$ to the digit register. Flag one selects the identity. This control is coherent.

For the Alice-occupied path, before correction the unnormalized output is

```math
 K^{-2}|1,t\rangle_A
 \otimes (|0\rangle\otimes U_p|s\rangle)_B .
```

The three amplitude factors are the pair normalization, the occupied Bell projection and the vacuum amplitude. For the other path it is

```math
 K^{-2}(|0\rangle\otimes U_q|t\rangle)_A
 \otimes |1,s\rangle_B .
```

After correction and regrouping flags first, **every** outcome pair induces the same map

```math
\begin{aligned}
 |j,v\rangle &\mapsto K^{-2}|10\rangle|t,s\rangle,\\
 |v,j\rangle &\mapsto K^{-2}|01\rangle|t,s\rangle .
\end{aligned}
```

Thus the probability of each pair is $`K^{-4}`$. The normalized map is an isometry on the whole one-excitation sector. Linearity preserves off-diagonal path operators and any entanglement with a spectator. Even superpositions of different bins are retained up to this point. Reading and exchanging the two digits now reports the bin, deliberately dephasing different times while leaving each path qubit intact.

## Example and costs

For four bins the second bin has $`(s,t)=(0,1)`$. Alice finishes with 1 and Bob with 0 on **both** paths. The shared pair is one Bell pair. Reading either flag in the computational basis would give away the path. Reading both in the X basis instead distinguishes the two relative signs by parity.

Each station records one of $`K^2`$ Bell outcomes. Communicating those and then both digits costs at most $`2\lceil\log_2 K^2\rceil+2\lceil\log_2 K\rceil`$ classical bits in total. A final binary decision at one site needs one more parity bit if requested. A local coherent buffer can represent the vacuum and all bins in $`\lceil\log_2(M+1)\rceil`$ qubits. This counts the stored input separately from the pair, outcome registers, flags and apparatus. It assumes coherent mode capture. It gives no bound on optical transduction efficiency.

For $`K=2^r`$, tensor products of the four single-qubit Pauli representatives $`I,X,Z,XZ`$ work by the same entry identity. The occupied branch makes $`r`$ Bell measurements. The vacuum branch must generate the same uniform measurement labels **coherently**. One implementation writes all Bell outcomes to a register by a Bell transform on the occupied branch and prepares a uniform superposition there on vacuum. Route the surviving digit to the same port, clear temporary registers, and only then read the outcomes.

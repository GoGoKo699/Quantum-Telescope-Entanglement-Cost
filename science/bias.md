# Exact sign discrimination

For the [uniform sign experiment](model.md) with one rank-$`K`$ pair, the optimal all-trial biases are

```math
\begin{aligned}
 \beta_{\rightarrow}&=\min\{1,\sqrt{K/M}\},\\
 \beta_{\leftrightarrow}&=\min\{1,K/\sqrt M\}.
\end{aligned}
```

The arrow indicates the allowed classical messages before a decision. For $`K=2`$ and $`M=4`$, the best one-way success probability is $`(1+1/\sqrt2)/2`$. Two-way communication gives certainty while additionally allowing the bin to be read.

## A converse for arbitrary interaction

Average the two sign states separately over the time label, obtaining $`\rho_+,\rho_-`$. Write $`\Delta=\rho_+-\rho_-`$. The diagonal terms cancel. Transposing Bob's part in the bin basis gives

```math
\begin{aligned}
 \Delta^\Gamma &=
 (|w\rangle\langle v,v|+|v,v\rangle\langle w|)/M,\\
 |w\rangle&=\sum_{j=1}^M |j,j\rangle .
\end{aligned}
```

The two nonzero eigenvalues are $`\pm1/\sqrt M`$. The double-excitation vectors here are matrix indices of a transposed operator. No physical double-excitation input is required.

Put $`T=E_+-E_-`$ for the difference of the decision effects on signals and resource. Each local protocol gives separable effects by summing positive products over its transcripts. This remains true for limits in finite dimension. Consequently $`T^\Gamma`$ is a contraction, since both transposed effects are positive and sum to the identity. Now transpose both of Bob's registers. The resource projector transposes to swap divided by $`K`$, with trace norm $`K`$. By trace duality,

```math
\begin{aligned}
\beta
&=\tfrac12\mathrm{Tr}[T(\Delta\otimes\Phi_K)]\\
&\le\tfrac12\|\Delta^\Gamma\|_1
     \|\Phi_K^\Gamma\|_1=K/\sqrt M .
\end{aligned}
```

Here $`\Phi_K`$ denotes the pair projector. This upper bound permits every measurement positive under partial transpose. The [two-digit receiver](receiver.md) attains perfect timing when $`M\le K^2`$, hence perfect sign by local X parity.

## A stronger converse for one-way messages

Alice can refine her entire measurement to rank-one effects and send the refined outcome $`r`$. Bob can delay his operations until that message arrives, since his records cannot affect Alice. Denote each effect vector by $`a_r`$ and set

```math
\begin{aligned}
 (w_{rs})_i&=\langle a_r|s,i\rangle/\sqrt K,\\
 W_r&=[w_{r1}\ \cdots\ w_{rM}].
\end{aligned}
```

Here $`s`$ can also be vacuum. With $`w_{rv}`$ the corresponding vector, Bob's subnormalized sign difference has only the two off-diagonal blocks between vacuum and the occupied sector. One block is

```math
 D_r=\tfrac1M
 [w_{r1}w_{rv}^\dagger\ \cdots\
 w_{rM}w_{rv}^\dagger].
```

Since $`D_rD_r^\dagger=\|w_{rv}\|^2W_rW_r^\dagger/M^2`$, the full trace norm is $`2\|w_{rv}\|\|W_r\|_*/M`$, where the star denotes the sum of singular values. The factor two cancels the equal-prior factor in the Holevo–Helstrom formula. Summing the optimal decision contributions and using Cauchy–Schwarz gives

```math
\begin{aligned}
\beta &\le M^{-1}\sum_r\|w_{rv}\|\|W_r\|_*\\
&\le \sqrt{\min(K,M)/M}.
\end{aligned}
```

Indeed completeness gives $`\sum_r\|w_{rv}\|^2=1`$ and $`\sum_r\|W_r\|_F^2=M`$. The squared nuclear norm is at most rank times squared Frobenius norm. For continuous outcomes use integrals against the trace measure.

## A one-way receiver

For $`M\le K`$, code bin $`j`$ by the residue $`l=j-1`$. On occupation Alice adds $`l`$ to her half of the pair modulo $`K`$, while Bob subtracts $`l`$ on his occupied branch. On vacuum each acts as the identity. They retain their local signal registers. The two resulting resource states are identical by reindexing,

```math
 \sum_x |x+l,x\rangle=\sum_y|y,y-l\rangle .
```

Measuring both halves gives outcomes $`a,b`$ with $`a-b=l`$. Alice sends $`a`$ to Bob. For timing alone the signals already carry the undamaged path state in the original modes. For a sign decision Alice must also erase her local time label without first learning it.

Alice writes her local signal as an occupancy flag and an index, assigning index zero to vacuum and $`l`$ to an occupied bin. She measures the index in the Fourier basis of size $`K`$. For outcome $`z`$ the Alice-occupied branch has relative phase $`e^{-2\pi i zl/K}`$ with the usual positive-phase basis kets. She measures the flag in X and sends both records with $`a`$. Bob knows $`l`$, erases his index by a controlled shift and cancels the known relative phase on his vacuum flag before measuring X. The parity recovers the sign. For timing with flag outputs only, Alice omits her X measurement and the same phase correction preserves the flags.

## Exact biases below threshold

Let $`d=K`$ for one direction or $`d=K^2`$ for both, and suppose $`d\lt M`$. Alice uses the $`M`$ cyclic intervals $`S`$ of length $`d`$, with a single filter per interval,

```math
 L_S=\frac{|v\rangle\langle v|}{\sqrt M}
       +\frac{\Pi_S}{\sqrt d}.
```

Each bin belongs to exactly $`d`$ intervals, so these Kraus operators are complete. Bob, given $`S`$, projects onto vacuum plus the interval, guessing fairly on its complement. Run the perfect receiver on the interval and use parity. In the one-way protocol Alice can do her part immediately and send everything at once.

For a fixed true bin, an interval containing it gives unnormalized path amplitudes $`1/\sqrt{2d}`$ and $`\pm1/\sqrt{2M}`$. Each such outcome contributes $`1/\sqrt{dM}`$ to the signed correlation. Other outcomes contribute zero. The total bias $`\sqrt{d/M}`$ counts all trials. This step proves the probability law for **signs**. The filter changes amplitude ratios, so it does not give faithful timing below threshold.

[Arbitrary shared states](entropy.md) · [Empty blocks](vacuum.md) · [Scientific overview](README.md)

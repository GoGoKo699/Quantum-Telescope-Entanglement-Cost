# Entanglement entropy for reading the sign

Two-way classical communication halves the leading entanglement entropy needed for perfect sign discrimination. At nonzero error, the two communication models have different tradeoffs even after allowing arbitrary finite Schmidt rank.

## Model and results

A uniformly chosen hidden bin $`j=1,\ldots,M`$ and an independent fair sign give the input

```math
|\psi_j^\pm\rangle =
\frac{|j,v\rangle\pm|v,j\rangle}{\sqrt 2},
```

where $`v`$ is the local vacuum. The parties report just the sign. They may consume a finite-dimensional shared state independent of the input. Local operations are unrestricted, including coherent control of the vacuum and occupied sectors. Classical communication is free. In the one-way model Alice sends messages and Bob decides. Either direction gives the same optimum by symmetry.

Write $`\beta=2P_{\rm correct}-1`$. Measure entanglement in bits by the entropy $`H(\lambda)`$ of the squared Schmidt coefficients for pure states, and by [entanglement of formation](https://arxiv.org/abs/quant-ph/9604024) $`E_F`$ for mixed states. This is the infimum of average pure-state entropy over all decompositions. The cost here measures the initial resource for a single input. Include every accessible classical label correlated with the shared state in the local registers used to compute this cost. For instance, a known ensemble of Bell pairs is different from its unlabelled average. The direction restriction applies to preprocessing as well as readout.

**Perfect discrimination.** Every successful resource satisfies

```math
\begin{aligned}
E_F &\ge \tfrac12\log_2 M &&\text{two-way},\\
E_F &\ge \log_2 M &&\text{one-way}.
\end{aligned}
```

The first bound holds even for measurements positive under partial transpose (PPT). [Sign discrimination](bias.md) gives a two-way protocol with $`\log_2\lceil\sqrt M\rceil`$ bits, tight for square $`M`$. The one-way bound is tight for every $`M`$.

**Fixed bias.** Let $`E_d(M,b)`$ be the infimum of $`E_F`$ for bias at least $`b\in[0,1]`$ under the indicated communication rule. Then

```math
\begin{aligned}
\lim_{M\to\infty}\frac{E_{\leftrightarrow}(M,b)}{\log_2 M}
&=\frac{1-\sqrt{1-b^2}}{2},\\
\lim_{M\to\infty}\frac{E_{\rightarrow}(M,b)}{\log_2 M}
&=b^2 .
\end{aligned}
```

Both limits are unchanged if only pure resources are allowed. At $`M=1`$ a local X parity measurement suffices for the sign and no resource is needed. Here the number of possible bins grows for a single photon. This limit does not address collective estimation across many inputs.

## Two-way converse

Take a pure resource of Schmidt rank $`K`$ in its Schmidt bases,

```math
|\eta\rangle=\sum_{i=1}^K u_i|i,i\rangle,
\qquad u_i=\sqrt{\lambda_i}.
```

For a binary measurement put $`T=E_+-E_-`$. Both $`T`$ and $`T^\Gamma`$ are contractions, where $`\Gamma`$ transposes Bob's signal and resource. Indeed for PPT measurements both pairs of effects are positive and sum to the identity. This holds for local operations and classical communication (LOCC) because each branch has a product effect, and positivity survives sums and limits.

In the kets below, signal labels precede resource labels. Define

```math
C_{il}=\frac1M\sum_j
\langle v,j;i,i|T|j,v;l,l\rangle .
```

Expanding the decision bias gives $`\beta=\Re\,u^\dagger C u`$. Each summand matrix is a compression between two orthonormal families, so $`\|C\|_{2\to2}\le1`$. Partial transposition gives

```math
C_{il}=\frac1M\sum_j
\langle v,v;i,l|T^\Gamma|j,j;l,i\rangle .
```

The summed input has norm $`\sqrt M`$, hence $`|C_{il}|\le M^{-1/2}`$.

### Perfect bias

If $`\beta=1`$, equality in Cauchy–Schwarz forces $`Cu=u`$. Following the [Maassen–Uffink interpolation argument](https://doi.org/10.1103/PhysRevLett.60.1103), apply [Riesz–Thorin](https://joelshapiro.org/Pubvit/Downloads/joel_opinterp_1.pdf) to the bounds on the $`2\to2`$ and $`1\to\infty`$ norms of $`C`$. For $`0\lt t\lt1`$,

```math
\|u\|_{2/(1-t)}
\le M^{-t/2}\|u\|_{2/(1+t)} .
```

Write the base-two logarithm of the norm on the right as a function of the Schmidt probabilities. Differentiating $`a(t)=\tfrac{1+t}{2}\log_2\sum_i\lambda_i^{1/(1+t)}`$ gives $`a'(0)=H(\lambda)/2`$. Since $`a(t)-a(-t)\ge \tfrac t2\log_2 M`$, the first perfect-bias bound follows.

### A bound uniform in the Schmidt rank

For $`M\gt1`$ put $`h=H(\lambda)/\log_2 M`$ and define the nondecreasing, concave function

```math
f(z)=
\begin{cases}
2\sqrt{z(1-z)} & 0\le z\le 1/2,\\
1 & z\ge 1/2.
\end{cases}
```

We prove $`\beta\le f(h)+1/\ln M`$. For $`t\in[0,1]`$ let $`L_t=\{i:\lambda_i\ge M^{-t}\}`$ and $`q_t=\sum_{i\notin L_t}\lambda_i`$. Integrating the indicator of each tail gives

```math
\int_0^1 q_t\,dt
=\sum_i\lambda_i\min(1,-\log_M\lambda_i)
\le h .
```

Split $`u`$ into its restrictions to $`L_t`$ and its complement on the input side of $`C`$, and similarly at $`1-t`$ on the output side. In the normalized directions of these pieces, $`C`$ compresses to a two-by-two contraction $`B`$. Use zero vectors for vanishing pieces. Write $`x=q_t`$ and $`y=q_{1-t}`$. Then $`\beta`$ is the real part of the entrywise pairing of $`B`$ with

```math
A=\begin{pmatrix}\sqrt{1-y}\\\sqrt y\end{pmatrix}
\begin{pmatrix}\sqrt{1-x}&\sqrt x\end{pmatrix}.
```

For $`x+y\le1`$ set $`c=A_{11}-\sqrt{xy}\ge0`$. With $`e_{11}`$ the first matrix unit and $`\|\cdot\|_*`$ the sum of singular values,

```math
\begin{aligned}
\|A-ce_{11}\|_*
&=\sqrt{x(1-y)}+\sqrt{y(1-x)}\\
&\le f((x+y)/2).
\end{aligned}
```

The equality follows by squaring the norm, which gives the squared Frobenius norm plus twice the absolute determinant. The inequality is Cauchy–Schwarz. This bounds the residual pairing by norm duality. The removed term satisfies

```math
\begin{aligned}
c|B_{11}|&\le g(t)g(1-t),\\
g(t)&=M^{-t/2}\sum_{i\in L_t}\sqrt{\lambda_i},
\end{aligned}
```

by $`c\le A_{11}`$ and the entry bound on $`C`$. For $`x+y\gt1`$ the bound by $`f((x+y)/2)`$ alone is trivial. Finally, weighted Cauchy–Schwarz gives $`g(t)^2\le M^{-t}|L_t|`$. Integrating each index from $`-\log_M\lambda_i`$ to one when present gives

```math
\int_0^1 g(t)g(1-t)\,dt
\le\int_0^1 g(t)^2\,dt\le\frac1{\ln M}.
```

Averaging the pairing bound and applying Jensen's inequality proves the claim.

## One-way converse

Refine Alice's overall measurement to rank-one effects $`|a_r\rangle\langle a_r|`$ and send the outcome $`r`$ to Bob. This can only improve his decision. Write

```math
\begin{aligned}
(w_{rs})_i&=u_i\langle a_r|s,i\rangle,\\
W_r&=[w_{r1}\ \cdots\ w_{rM}],\\
\Lambda&=\mathrm{diag}(\lambda).
\end{aligned}
```

Here $`s`$ includes the vacuum. Completeness gives $`\sum_r\|w_{rv}\|^2=1`$ and $`\sum_r W_rW_r^\dagger=M\Lambda`$. Sums can equally be integrals. Bob's two subnormalized conditional states differ by

```math
\frac1M\sum_j |v\rangle\langle j|
\otimes w_{rj}w_{rv}^\dagger
+\text{adjoint}.
```

Its trace norm is twice that of the off-diagonal block. Multiplying that block by its adjoint gives $`\|w_{rv}\|^2 W_r W_r^\dagger/M^2`$ on the vacuum sector. By the [Holevo–Helstrom theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), Bob's optimal decision therefore gives

```math
\begin{aligned}
\beta_{\rm opt}
&=\frac1M\sum_r\|w_{rv}\|\,\|W_r\|_*\\
&\le\frac1M\sqrt{\sum_r\|W_r\|_*^2}\le1 .
\end{aligned}
```

The last step uses $`\|W_r\|_*^2\le M\|W_r\|_F^2`$, with $`F`$ denoting the Frobenius norm. Perfect bias forces all $`M`$ singular values to be equal for almost every outcome, padding by zeros if needed. Thus $`W_rW_r^\dagger\le(\|W_r\|_F^2/M)I`$. Summing yields $`M\Lambda\le I`$, implying $`H(\lambda)\ge\log_2 M`$.

For general bias split the rows of each $`W_r`$ at $`L_t`$. The two parts have ranks at most $`M^t`$ and $`M`$, and total squared Frobenius norms $`M(1-q_t)`$ and $`Mq_t`$, respectively. Using the triangle inequality and applying the same estimates separately gives

```math
\beta\le M^{-(1-t)/2}+\sqrt{q_t}.
```

Integration and Jensen's inequality yield $`\beta\le\sqrt h+2/\ln M`$.

## Mixed resources and sharpness

For a fixed receiver, bias is affine in the shared state. Perfect bias forces perfect bias on each positive-weight member of every pure-state decomposition. For arbitrary bias both rank-independent upper bounds are concave in entropy. Applying Jensen's inequality to each decomposition and taking the infimum proves the same bounds with $`H(\lambda)`$ replaced by $`E_F`$. Inverting them in the limit gives both claimed lower rates.

### Two-way construction

Use a resource with a distinguished local label $`0`$ orthogonal to labels $`1,\ldots,M`$,

```math
|\eta_p\rangle=\sqrt{1-p}|0,0\rangle
+\sqrt{\frac pM}\sum_{k=1}^M |k,k\rangle .
```

Its entropy is $`h_2(p)+p\log_2 M`$, with $`h_2`$ binary entropy. Each party measures only the XOR of local occupancy and the indicator of a nonzero resource label. Their bits are opposite. Suppose Alice gets one. With local kets ordered signal then resource, the conditional state is

```math
\begin{aligned}
&\sqrt{1-p}|j,0\rangle_A|v,0\rangle_B\\
&\quad\pm\sqrt{p/M}\sum_k|v,k\rangle_A|j,k\rangle_B .
\end{aligned}
```

Bob measures rank-one effects with vectors

```math
\frac{M^{-1}|v,0\rangle+r|B_l\rangle}{\sqrt2},
\qquad r=\pm1 ,
```

where the $`M^2`$ vectors $`B_l`$ form a maximally entangled basis on the occupied, nonzero-label subspace. Summing over $`r`$ cancels cross terms and gives completeness on the support after summing over $`l`$. Write $`|B_l\rangle=M^{-1/2}\sum_a |a\rangle U_l|a\rangle`$ using the cyclic shifts and phase operators for $`U_l`$. The Bell component maps label $`j`$ to $`\overline{U_l}|j\rangle/M`$ including the initial normalization of the entangled pair. Bob sends $`l,r`$. Alice undoes the unitary and sign on the nonzero sector, leaving

```math
\sqrt{1-p}|j,0\rangle\pm\sqrt p|v,j\rangle .
```

She measures in the symmetric and antisymmetric basis for each $`j`$. Opposite XOR outcomes exchange the roles. This gives $`\beta=2\sqrt{p(1-p)}`$. Taking $`p=(1-\sqrt{1-b^2})/2`$ realizes the two-way rate.

### One-way construction

Take $`M`$ Schmidt weights $`\lambda_i=(1-p)\mathbf1_{i=1}+p/M`$. Their entropy is at most $`h_2(p)+p\log_2 M`$ by conditioning on the random choice between a point mass and the uniform distribution.

Index the vacuum by zero. Let $`\omega_n=\exp(2\pi\mathrm i/n)`$. Alice measures in the orthonormal basis indexed by $`0\le a\le M`$ and $`0\le b'\lt M`$ with entries

```math
\langle a,b'|s,i\rangle=
\frac{\omega_{M+1}^{as}\omega_M^{b'i+si}}{\sqrt{M(M+1)}} .
```

This is a product Fourier basis with a common diagonal phase. For each outcome $`r=(a,b')`$, Fourier orthogonality gives $`\|w_{rv}\|^2=1/[M(M+1)]`$ and $`W_r W_r^\dagger=\Lambda/(M+1)`$. Sending the outcome and using Bob's optimal decision gives

```math
\beta=\frac1{\sqrt M}\sum_i\sqrt{\lambda_i}
\ge\sqrt p .
```

Choosing $`p=b^2`$ proves the one-way rate and gives perfect discrimination at $`p=1`$.

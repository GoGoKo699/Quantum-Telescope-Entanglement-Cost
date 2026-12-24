# Estimating one common sign mean

Two one-photon blocks can share a Bell pair more effectively than a fixed allocation to either block. At four bins per block the separate optimum is 16/15 total Fisher information. A qubit instrument gives **353/315**.

## The statistical experiment

In the [sign task](model.md), write the vacuum as 0. Give each independent sign $`s`$ probability $`(1+sv)/2`$, with the same unknown real $`v`$ across $`L`$ blocks. Each bin $`j`$ is independently uniform among $`M`$ bins and hidden. In the basis $`|j,0\rangle,|0,j\rangle`$, each bin contributes the following block to the density.

```math
\frac{1}{2M}
\begin{pmatrix}1&v\\v&1\end{pmatrix}.
```

Use ideal phase references, collective local storage and $`E`$ initial Bell pairs. Only Alice sends messages. Bob records every outcome. At $`v=0`$ the Fisher information is the mean square of the record's log-likelihood derivative. With unrestricted joint access the maximum is $`L`$, the variance of the full score $`\sum_i s_i`$. A record's score is the conditional expectation of that sum. Zero-probability outcomes at zero have zero probability throughout the interior.

For one block the best binary decision bias maximizes the mean **absolute** posterior sign mean. Fisher information maximizes its mean **square**. Squaring the optimal bias can miss information in the reliability of different outcomes.

## Only neighboring patterns contribute

Use the [one-way refinement](bias.md#a-stronger-converse-for-one-way-messages) on all blocks together. Bob can postpone his operations because his outcomes never affect Alice. Refine her measurement into rank-one effects and send their labels $`z`$. Contracting the bra with Alice's half of the entangled state gives a linear map $`A_z`$ from her input to Bob's $`D=2^E`$ dimensional register. In a Schmidt basis its entries are $`\langle a_z|u,k\rangle/\sqrt D`$ in row $`k`$, column $`u`$. Completeness gives $`\sum_z A_z^\dagger A_z=I`$. This refinement can only increase the available information. For general outcomes, sums over $`z`$ mean integrals against a trace measure.

## The label matrices

Let $`T\subseteq [L]`$ be the sites occupied at Alice, $`t=|T|`$, and let $`A_{z,T}`$ denote the columns for that pattern. Suppress $`z`$ temporarily. Put

```math
 W_T=M^{-t/2}A_{z,T},\qquad G_T=W_T^\dagger W_T,\qquad w_T=\mathrm{Tr} G_T.
```

The rank of $`G_T`$ is at most $`D`$ and $`\sum_z w_T=1`$ for each $`T`$. At zero the subnormalized output on pattern $`T`$ is

```math
 2^{-L} W_TW_T^\dagger\otimes I_{\bar T}/M^{L-t}.
```

Bob's remaining photon positions distinguish these subspaces. They must stay coherent. The label matrices $`G_T`$ are mathematical objects used in the proof.

Take $`i\in T`$ and $`S=T\setminus\{i\}`$. One derivative flips the path at exactly one site. After removing the common factor $`2^{-L}`$ and the spectator density on $`\bar T`$, the block from $`S`$ to $`T`$ is the row of matrices

```math
 M^{-1/2}\,[\,W_{T,1}W_S^\dagger\ \cdots\ W_{T,M}W_S^\dagger\,],
```

where $`W_{T,j}`$ restricts the $`i`$th label to $`j`$. This follows by expanding the product of the one-block states, whose path off-diagonals are $`v/(2M)`$ at each bin.

## The exact Fisher contribution

Let $`(\beta_b,|b\rangle)`$ be the positive eigenpairs of $`G_T`$ and $`(\alpha_a,|a\rangle)`$ a full eigenbasis of $`G_S`$, including zeros. Define

```math
 \gamma_{ba}=\frac{\alpha_a}{M\beta_b},\quad
 g_{z,T,i}=\sum_{b,a,j}\beta_b\,|\langle j,a|b\rangle|^2
 \frac{\gamma_{ba}}{1+\gamma_{ba}} .
```

The left singular vectors are $`W_T|b\rangle/\sqrt{\beta_b}`$ and $`W_S|a\rangle/\sqrt{\alpha_a}`$ on positive eigenvalues. Substitution gives the squared derivative entry
$`\beta_b(\alpha_a/M)|\langle j,a|b\rangle|^2`$, with endpoint weights $`\beta_b,\alpha_a/M`$.

For density eigenvalues $`p_k`$ the symmetric logarithmic derivative (SLD) has entries $`2\dot\rho_{kl}/(p_k+p_l)`$ on positive denominators. Its eigenbasis attains the Fisher bound by the SLD equation and Cauchy–Schwarz on each effect. Each unordered off-diagonal pair contributes $`4|\dot\rho_{kl}|^2/(p_k+p_l)`$. Spectators sum to one. Thus for the refined record and optimal Bob measurement,

```math
 F=4\cdot 2^{-L}\sum_{z,T}\sum_{i\in T} g_{z,T,i}.
```

Define the SLD by $`2\dot\rho=J\rho+\rho J`$. One SLD per message suffices, even when the edge operators fail to commute. Explicitly, with SLD $`J`$ and effect $`P`$, $`p'=\Re\mathrm{Tr}(PJ\rho)`$ gives $`(p')^2\le p\mathrm{Tr}(PJ\rho J)`$. Summing gives the bound $`\mathrm{Tr}(\rho J^2)`$, with equality on the spectral projections of $`J`$. Alice's own outcome probabilities are independent of $`v`$ because her reduced state is.

## Two blocks, four bins, one Bell pair

For one block and rank $`d\le M`$, let $`a_z`$ be the squared vacuum column norm and $`\lambda_{zk}`$ the squared singular values of the unscaled occupied map, padded to $`d`$ entries. The edge formula gives

```math
 F=\frac2M\sum_{z,k}\frac{a_z\lambda_{zk}}{a_z+\lambda_{zk}}
 \ \le\ \frac{2d}{M+d}.
```

Indeed $`a_z`$ is counted $`d`$ times, so $`\sum_{z,k} a_z=d`$ and $`\sum_{z,k}\lambda_{zk}=M`$. The function $`xy/(x+y)`$ is concave and homogeneous, with value zero at the origin. Equality follows by averaging a vacuum column of norm one and $`d`$ orthogonal occupied columns of squared norm $`M/d`$ as below. For $`d\ge M`$ the optimum is one.

At four bins and one Bell pair, a fixed separate allocation has ranks $`2,1`$ up to order. Conditional product outputs have additive SLD information even if Bob measures jointly, so the total is at most $`2/3+2/5=16/15`$, attained separately.

## A qubit instrument

Use the columns below in one common qubit space with orthonormal basis $`e_0,e_1`$. Set all other columns to zero.

| Alice's sites | Bins | Columns |
| --- | --- | --- |
| Neither | empty | $`e_0`$ |
| First | 1, 2 | $`\sqrt{x}\,e_0,\sqrt{4-x}\,e_1`$ |
| Second | 1, 2 | $`\sqrt{2}\,e_0,\sqrt{2}\,e_1`$ |
| Both | 11, 12 | $`\sqrt{8}\,e_0,\sqrt{8}\,e_1`$ |

Alice uses the instrument $`KU/\sqrt N`$, where $`U`$ ranges over $`N`$ independent combinations of signed cyclic shifts on the two occupied alphabets, fixing vacuum. Signs cancel cross terms and shifts average the diagonal to one, since the four sector sums are $`1,4,4,16`$. She teleports the output qubit and sends the shift and sign choices. Bob applies the same real $`U`$ to his signals. The input ensemble is invariant under simultaneous application on both arms. Every outcome therefore gives the same corrected experiment. The seed alone would not be trace preserving.

## Where the gain comes from

The two edges from the empty sector give the bracket below. The two remaining edges use the second and first singleton weights respectively. Both double words have first label $`1`$.

```math
 F(x)=\frac14\left[\frac{x}{1+x}+\frac{4-x}{5-x}+\frac43\right]
       +\frac15+\frac{x}{8+x}.
```

At $`x=16/5`$ the total is $`353/315`$, exceeding $`16/15`$ by $`17/315`$. At $`x=2`$ the gain vanishes. Moving word $`12`$ to $`22`$ at the original weights gives $`1013/990`$.

The strictly concave family peaks at $`x\simeq3.2075428854`$, giving $`1.120637895`$ total. This slightly improves the witness. The unrestricted two-block optimum remains undetermined here.

## What scales

At $`M=L`$ and $`E=\lfloor L\log_2 L/8\rfloor`$, fixed separate allocations approach 1/8 per block. Collective one-way processing reaches 2/5. More generally, let $`E/(L\log_2 M)\to r`$ as both sizes grow. The optimal information per block approaches $`\min(1,4r/(1+2r))`$. For the lower bound Alice attenuates each occupied amplitude by $`\sqrt q`$, reporting losses. She packs at most $`\lfloor E/\log_2 M\rfloor`$ retained labels into the teleported register. Hadamard measurement erases the position mask because Bob can undo its phase using the complementary occupancy on unflagged sites. The mean retained count is $`Lq/2`$. Taking $`q`$ just below $`\min(2r,1)`$ makes overflow rare while approaching the target information. Bob keeps even the overflow outcomes.

The [collective analysis](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/one-way.md) bounds the sum above by measuring the label systems in a mathematical purification and charging the resulting information to a single entropy budget. It also shows how the ability to send a register back changes the common-mean experiment. The [entropy proof](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/entropy-bound.md) controls noncommuting Gram matrices via a Sylvester equation. Neither the virtual labels nor the return path is available to the one-way receiver.

[Finite checks](../verification/README.md) · [Science guide](README.md) · [Shared-state entropy](entropy.md)

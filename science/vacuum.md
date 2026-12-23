# When the block can be empty

Now the stations must also recognize $`|v,v\rangle`$ with certainty. For a photon they must [report the bin and preserve its path](model.md). Let $`N(K)`$ be the largest number of bins achievable in this task with two-way messages and one maximally entangled rank-$`K`$ pair. Then

```math
\begin{aligned}
 N(K)&\ge K(K-1)/2,\\
 N(K)&\le \frac{K(K-1)}4
 (1+\sqrt{1-1/K})^2 .
\end{aligned}
```

Both statements count all trials. The upper bound also holds for separable measurements that merely report empty or the correct bin and binary sign. With one-way messages and the report required only at Bob, the exact maximum is $`K-1`$.

| Pair rank | One way | Two-way lower | Two-way upper | Two ways, photon promised |
| --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 1 | 4 |
| 3 | 2 | 3 | 4 | 9 |
| 4 | 3 | 6 | 10 | 16 |
| 8 | 7 | 28 | 52 | 64 |

For the last column see the [two-digit receiver](receiver.md) and its [converse](bias.md). Integer upper bounds are rounded down. The table leaves a real gap in the empty-block problem.

## An exact cost in Bell pairs

If $`M=4^r`$ then the occupied-only minimum is $`r`$ Bell pairs. Allowing vacuum costs **exactly one more Bell pair**. The upper bound on $`N(2^r)`$ rules out the old supply. For sufficiency, locally flip each half of an extra Bell pair controlled by local occupation and read the halves in the computational basis. The results agree on empty and disagree on either occupied path. A flip on either half produces the same Bell state, so this check preserves the relative phase. Use the original receiver if occupied. This also handles $`r=0`$.

Thus 1,024 bins require five pairs with the promise and six with an empty outcome. For general $`M`$, checking parity first still costs at most one additional pair. The next construction uses the resource more efficiently at some ranks. For example, rank four already covers six bins with vacuum, whereas setting aside a Bell pair would leave capacity for four.

## Recycle the remaining rank

At a stage with rank $`d\ge2`$, write $`m=d-1`$. Select a group $`G`$ of $`m`$ bins from the remaining list. The other bins form $`R`$. Short lists can be padded with unused labels. Let $`P_r=|r\rangle\langle r|`$ on the resource share and $`Q_r=I-P_r`$.

1. Alice announces $`r`$ using one Kraus operator per outcome. On bins in $`G`$ it applies $`P_r`$ to her share. On vacuum and on $`R`$ it applies $`Q_r/\sqrt m`$. Completeness follows from $`\sum_r P_r=I`$ and $`\sum_r Q_r=mI`$. Every outcome has probability $`1/d`$ on every promised basis input.
2. Bob tests the **single subspace** consisting of his occupied bins in $`G`$ with any resource index, together with his local vacuum and index $`r`$. He tells Alice the yes/no result without resolving the summands.
3. On no, the global input was empty or in $`R`$. Its path state is untouched. The remaining pair is maximally entangled on the $`m`$ indices excluding $`r`$. Repeat on $`R`$. At rank one there are no labels left, so report empty.

On yes, a bin $`j\in G`$ was occupied. Conditional on $`r`$, the two paths have resource states $`|r,r\rangle`$ when Alice holds the photon and $`|\Phi_m\rangle`$ on the complement when Bob holds it. This difference must be erased before reading out the time.

Index the group and the complement from zero to $`m-1`$. For each Weyl matrix $`U_h`$ in dimension $`m`$, Bob uses the following single map on the reachable subspace, with $`l`$ the index of $`j`$ within the group,

```math
\begin{aligned}
 |v,r\rangle&\mapsto m^{-1}|0\rangle,\\
 |j,x\rangle&\mapsto (U_h)_{xl}|1\rangle/\sqrt m .
\end{aligned}
```

The [entry identity](receiver.md) proves completeness there. Any unused subspace can be completed separately. Bob sends $`h`$. Alice locally maps $`|j,r\rangle`$ to $`|1,l\rangle`$ and maps her vacuum with the remaining share to flag zero and the digit corrected by $`U_h^\dagger`$. These orthogonal sectors fit one local isometry. In either path the output digit is $`l`$ at Alice, with the same amplitude $`1/(m\sqrt d)`$ from the start of this stage. The flags retain the path. Alice reads the digit and sends it to Bob.

The recursion therefore adds $`d-1`$ labels at rank $`d`$. Summing gives the lower bound. In the longest branch there are $`K-1`$ group tests. Each takes a rank index and one return bit. At most one successful stage needs an extra Bell outcome and digit message. The classical delay can exceed that of the parity check.

## Why the vacuum takes up capacity

It suffices to bound exact discrimination of the empty input and the $`2M`$ bin-sign inputs. The timing instrument followed by local X measurements and a parity calculation would give such a measurement.

Refine each separable effect into positive rank-one product terms, absorbing weights into the local bras. At a term that reports bin $`j`$, denote the two bras' coefficient lists on vacuum by $`a,b`$ and on that bin by $`c,d`$, written as columns. These are **bra entries**, so contraction with the pair uses an ordinary transpose. The two amplitudes on the path basis are

```math
 K^{-1/2}c^T b,\qquad K^{-1/2}a^T d .
```

A term reporting a sign cannot click on vacuum or on the opposite sign. Thus $`a^Tb=0`$ and $`c^Tb=\pm a^Td`$. Positivity ensures the zero conditions hold separately at every refined term. For each bin, the two signs span its whole path subspace, so the terms reporting that bin have total probability one on its Alice path. Summing over all occupied reports gives

```math
 \sum_{\rm occ}|c^Tb|\,|a^Td|=MK .
```

**Budget on the vacuum sector.** Put $`T=K^2-K`$. Over all terms, $`\sum\|a\|^2\|b\|^2=K^2`$ by tracing completeness on the two vacuum inputs with arbitrary resource halves. Empty reports have $`\sum |a^Tb|^2=K`$ because they identify the vacuum with the supplied pair. Cauchy–Schwarz leaves

```math
 \sum_{\rm occ}\|a\|^2\|b\|^2\le T .
```

**Budget on each double-occupation sector.** Fix $`j`$ and use its coefficient lists $`c,d`$ for *every* term. Completeness on $`|j,j\rangle`$ with arbitrary resource halves and then with the prescribed pair gives

```math
 \sum\|c\|^2\|d\|^2=K^2,\qquad
 \sum |c^Td|^2=K .
```

The measurement is defined on the full product space, even though this basis input is never sent. Both the product of squared norms and its difference from $`|c^Td|^2`$ are nonnegative. Restricting to the terms reporting $`j`$ can only decrease their respective sums $`K^2,T`$.

**Combining the budgets.** Drop zero contributions. Set $`e=\bar b/\|b\|`$, $`f=a/\|a\|`$, $`x=c`$, $`y=\bar d`$. The empty-input condition makes $`e,f`$ orthonormal. Form the two-by-two matrix of $`x,y`$ projected onto these two vectors. Its diagonal product has modulus

```math
 \frac{|c^Tb|\,|a^Td|}{\|a\|\,\|b\|}.
```

Twice the diagonal product equals the permanent plus the determinant. The permanent has modulus at most $`\|c\|\|d\|`$ by Cauchy–Schwarz on the two projected columns with the second column reversed. The determinant has modulus at most

```math
 \sqrt{\|c\|^2\|d\|^2-|c^Td|^2}.
```

Indeed, extend $`e,f`$ to an orthonormal basis. The squared determinant is one term in the sum of squared two-row minors, which equals the Gram determinant of $`x,y`$. This explains the complex conjugation in the choice of $`y`$.

Apply Cauchy–Schwarz separately to the two contributions summed over occupied reports, using the two budgets. This gives

```math
 MK\le \tfrac12\sqrt{MT}\,(K+\sqrt T).
```

Squaring proves the claimed upper bound. Refinement uses only finite-dimensional separability, so the argument includes limits of local protocols.

## One-way exact threshold

Use the rank-one Alice outcomes of the [one-way proof](bias.md). For each outcome with $`w_{rv}\ne0`$, the empty input at Bob is supported on $`|v\rangle w_{rv}`$. Perfect discrimination from both signs of every bin requires $`w_{rj}\perp w_{rv}`$. The two sign vectors for a given bin must also be orthogonal, forcing $`\|w_{rj}\|=\|w_{rv}\|`$. Distinct labels require mutually orthogonal $`w_{rj}`$, by comparing their Alice-path components. Thus $`K\ge M+1`$. Such outcomes have positive total vacuum weight.

The one-way shift protocol attains equality by assigning residues $`1,\ldots,M`$ and reserving zero for empty. Alice sends her share measurement and Fourier record. Bob tests the resulting modular difference and performs the known phase correction if occupied. No return message is needed for him to report the bin.

[Scientific overview](README.md) · [Finite checks](../verification/README.md)

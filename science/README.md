# How much entanglement does a timestamp cost?

Local detection determines when a photon arrived. It also leaves a record of **where**, which destroys the interference needed for phase measurements. The useful output is a classical time together with a coherent quantum path. The hidden distinction between these two records drives the results below.

## From the receiver to the limits

1. [The photon and the two records](model.md) specifies the input, quantum outputs, message directions and phase reference. It shows how the recovered coherence appears as a measurable correlation.
2. [One pair carries a digit in either direction](receiver.md) constructs an isometry. A shared pair of local dimension $`K`$ splits any one of $`K^2`$ time labels between the stations. The proof follows a single transcript, so the coherence guarantee also holds with a reference.
3. [Exact sign discrimination](bias.md) drops the timestamp requirement altogether. For $`M`$ uniformly possible times the maximum bias is $`\min(1,K/\sqrt M)`$ with interaction and $`\min(1,\sqrt{K/M})`$ with one-way messages. At perfect bias these lower bounds on resources match the timing receivers.
4. [When the block can be empty](vacuum.md) gives a recursive receiver, a converse for all separable measurements and an exact Bell-pair cost for powers of four. One-way timing with a report at the destination has exact rank cost $`M+1`$.
5. [Entanglement entropy for reading the sign](entropy.md) allows any finite shared state and charges its initial entanglement of formation. For fixed sign bias $`b`$ the two-way and one-way minimum costs, divided by $`\log_2 M`$, tend respectively to

```math
 \frac{1-\sqrt{1-b^2}}2
 \quad\text{and}\quad b^2 .
```

## Estimating a common mean

[The many-block calculation](fisher.md) replaces a binary sign decision by local Fisher information. It derives the one-way measurement formula, shows how to share one qubit across two blocks and connects the result to a sharp collective bound. The input has exactly one photon in each block. The time and path may both be consumed.

## What changes with the resource measure?

Perfect timing also costs at least $`\tfrac12\log_2 M`$ entropy bits, since it would solve the sign test. The square-grid receiver meets this bound for square $`M`$. With one-way messages the threshold is exactly $`\log_2 M`$ for every $`M`$ under the one-photon promise.

At nonzero error, a shared state may have many very small Schmidt weights. For example, at 90% sign success the bias is 0.8. The optimal leading entropy coefficients are **0.2** with two-way messages and **0.64** with one-way messages. If only maximally entangled pairs are supplied, the bias formulas instead force leading coefficients **0.5** and **1** at that same success level. This comparison concerns sign decisions. It gives no approximate path fidelity for a noisy timestamp.

Two separate finite questions remain. What is the largest bin count with an empty outcome at general rank? For a nonsquare bin count with a photon guaranteed, can a nonuniform spectrum lower the perfect two-way sign cost below the entropy of the smallest sufficient maximally entangled pair?

[Physical context and prior work](../references/README.md) · [Verification](../verification/README.md) · [Learning route](../learning/README.md)

# The photon and the two records

A clock synchronized across two receiving stations assigns a distinct mode to each of $`M`$ possible arrival times. Each station has local states $`|v\rangle`$ for vacuum and $`|j\rangle`$ for a photon in bin $`j=1,\ldots,M`$. No input tells the receivers which station, if either, holds a photon. They can buffer the input coherently.

## What must survive

For the main experiment exactly one photon is present. A photon in bin $`j`$ can have any state in the span of

```math
 |A_j\rangle=|j,v\rangle,\qquad
 |B_j\rangle=|v,j\rangle .
```

The **timing task** returns $`j`$ classically and returns the path as two local flags. On this subspace the map to flags must be the isometry

```math
 |A_j\rangle\mapsto|10\rangle,\qquad
 |B_j\rangle\mapsto|01\rangle
```

on density operators, including all cross terms. This also preserves entanglement with any inaccessible reference. Recording the time may destroy coherence between different bins. A local conversion back to a photon would require a suitable transducer. The task ends with quantum memory outputs.

The **empty-block task** adds the input $`|v,v\rangle`$, which must give a distinct empty record with certainty. There is no promise to preserve coherence between classical records. Neither task admits failure flags or discarding trials.

The **sign task** deliberately asks for less. The bin is uniform and hidden, the sign is independently fair, and the states are

```math
 |\psi_j^\pm\rangle =
 (|A_j\rangle\pm |B_j\rangle)/\sqrt2 .
```

Only the sign is scored. For each state of the shared resource define the bias $`\beta=2P_{\rm correct}-1`$, averaging every trial. A perfect timing receiver solves this test by measuring both flags in the X basis and multiplying their signs. This reduction needs a shared phase convention. The sign task therefore gives a lower bound on the resources needed for timing even if timing is performed with more restricted local controls.

## Resources and direction

A rank-$`K`$ pair means the pure state

```math
 |\Phi_K\rangle=K^{-1/2}\sum_{x=0}^{K-1}|x,x\rangle .
```

This state has $`\log_2 K`$ ebits. A supply of $`r`$ Bell pairs corresponds to $`K=2^r`$. We count the initial resource per block, with no credit for possible leftovers. The [entropy analysis](entropy.md) separately allows an arbitrary finite shared state. Both the state and any shared classical randomness are independent of the signal.

Local quantum operations, memory, coherent control, ancillary systems prepared locally and classical communication are allowed. Once the experiment begins no quantum system may travel between sites. There is no additional shared entanglement. Classical control and local phase references are idealized. In particular we allow measurements that mix local vacuum and occupation. This places the discrimination problem outside a local photon-number superselection rule.

- **One way.** Alice may send records to Bob. Bob produces the decision. Alice cannot condition a subsequent operation on any information from Bob. Shared randomness and all local rounds are allowed. For a one-way timing comparison, Bob need only know the bin and the two sites retain the two flags.
- **Two ways.** Either site may communicate at any stage. In the main construction one simultaneous exchange suffices to correct the quantum registers, followed by exchange of classical digits if both parties want the label.

The one-way decision definition matters. A verifier who receives two private quantum outputs and makes a joint measurement would change the problem.

## Why a time record matters to an interferometer

For a fixed bin let $`g=2\langle A_j|\rho|B_j\rangle`$ be the complex coherence. For equal arm populations and $`|g|=1`$ this specifies a pure path state. The receiver transfers this matrix element exactly. If Alice measures X and Bob measures in the basis $`(|0\rangle\pm e^{i\delta}|1\rangle)/\sqrt2`$, the product of their signs has mean $`\Re(e^{i\delta}g)`$. Two analyzer phases access both quadratures over repeated trials. The time label can subsequently select the correct calibration.

The input promise describes an ideal one-excitation memory block. A weak thermal source can also emit multiple photons, and loss can change the arrival statistics. No theorem here prices phase synchronization, loss correction, optical capture or an unrestricted thermal-light estimation rate.

[Recover a timestamp](receiver.md) · [Bound the sign bias](bias.md) · [Allow vacuum](vacuum.md)

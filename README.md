# Quantum Telescope Entanglement Cost

**How can two telescopes learn when a photon arrived without learning which telescope received it?** For a block known to contain one photon, a single Bell pair handles four possible arrival times. Five pairs handle 1,024. The stations exchange classical messages while their quantum memories are still coherent.

Split the time label into two digits. The station that received the photon keeps one digit and teleports the other. Both stations run a coherent local operation so the messages reveal no information about the direction. The [receiver proof](science/receiver.md) shows why the path state survives for every message pair, even when entangled with another system.

## What if only the average sign matters?

With two independent four-bin photons and one shared Bell pair, the [joint receiver](science/fisher.md) gives **353/315** total Fisher information about a common sign mean at zero. Giving the pair to one photon and reading the other separately gives at most **16/15**.

The companion project [Stellar Visibility Entanglement Cost](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost) uses the one-way measurement formula derived here to [price a common visibility across many promised blocks](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/one-way.md). When the number of bins equals the block count, a total of $`\lfloor L\log_2 L/8\rfloor`$ Bell pairs over $`L`$ blocks gives **2/5** of the full information in the limit. The analysis there also shows what return messages can buy.

## The cost of a timestamp

The table gives the **minimum number of shared Bell pairs**. In the one-way case Bob receives the time record. With two-way messages both stations can recover it. In both cases the quantum path survives.

| Block promise | 4 bins | 64 bins | 1,024 bins |
| --- | --- | --- | --- |
| One photon, one way | 2 | 6 | 10 |
| One photon, two ways | 1 | 3 | 5 |
| Empty or one photon, one way | 3 | 7 | 11 |
| Empty or one photon, two ways | 2 | 4 | 6 |

For $`M`$ bins and a guaranteed photon the exact minimum rank of a maximally entangled pair is $`M`$ one way and $`\lceil\sqrt M\rceil`$ two ways. With an empty outcome, the exact two-way Bell-pair cost above holds for every power of four. For general bin counts the [empty-block bounds](science/vacuum.md) can differ.

## Why even one bit of phase is hard

Suppose the stations can forget the arrival time and only need to tell a plus sign from a minus sign in the superposition of the two arms. The bin is uniform and the signs are equally likely. With a maximally entangled pair of rank $`K`$, the [optimal biases](science/bias.md) above random guessing, defined by $`\beta=2P_{\rm correct}-1`$, are

```math
\begin{aligned}
\beta_{\rightarrow}&=\min\{1,\sqrt{K/M}\},\\
\beta_{\leftrightarrow}&=\min\{1,K/\sqrt M\}.
\end{aligned}
```

Perfect sign readout therefore needs the same rank as the full one-photon timestamp. With four bins and one Bell pair, the best one-way sign decision succeeds about 85.36% of the time. The two-way receiver succeeds every time and can also give the timestamp.

[Partially entangled resources](science/entropy.md) change the cost at nonzero error. For 90% sign success and many bins the minimum initial entanglement of formation grows as $`0.64\log_2 M`$ bits one way and $`0.20\log_2 M`$ bits two ways, to leading order.

## Reading and reproduction

- [Scientific overview](science/README.md) connects the construction, lower bounds and open questions.
- [Physical model](science/model.md) explains the local memories, phase reference and visibility readout. The results assume ideal coherent control and at most one photon per block. Capture losses and multiphoton light require separate analysis.
- [Learning bridge](learning/README.md) and [30 milestones](learning/MILESTONES.md) develop the argument from teleportation and state discrimination.
- [Prior work](references/README.md) distinguishes nondestructive clock games from protocols with classical communication during the measurement.
- [Verification guide](verification/README.md) explains the expected outputs and scope of the finite checks. [LLM guide](llms.txt) maps queries to proofs.

```bash
python -m pip install -r verification/requirements.txt
python verification/timing.py
python verification/sign.py
python verification/entropy.py
python verification/finite_visibility.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

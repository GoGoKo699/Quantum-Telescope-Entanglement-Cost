# What earlier protocols establish

## Time, memory and communication

[Khabiboulline, Borregaard, De Greve and Lukin](https://arxiv.org/abs/1809.01659v3) encode arrival times using quantum memories and a logarithmic supply of entanglement. Their supplement, Eqs. (30)–(36), obtains a leading half-logarithm per photon from state merging in the asymptotic weak-source regime. This anticipates the scale of the cost. An asymptotic transfer procedure and an exact decision on one unknown occupied bin have different success criteria. The [receiver](../science/receiver.md) and [sign converse](../science/bias.md) address the latter directly.

[Czupryniak, Chitambar, Steinmetz and Jordan](https://arxiv.org/abs/2203.06252v2), Sec. II D, Eq. (28) and Theorem 1, treat a clock game with an empty input and locally generated classical shares of the time. The players must finish their local operations without communicating. The theorem requires at least $`\log_2(M+1)`$ ebits in that model. Here incoming messages **control local quantum corrections** before the time digits are read. This operation is unavailable in their game. The [empty-block protocol](../science/vacuum.md) keeps the vacuum requirement and uses that communication explicitly.

[Czupryniak, Steinmetz, Kwiat and Jordan](https://arxiv.org/abs/2108.01170v2), p. 5, reduce auxiliary qubits and gates by removing intermediate memories. Their timing scheme still uses $`\lceil\log_2(M+1)\rceil`$ entangled qubit pairs. Counting all physical ancillas and counting shared Bell pairs lead to different comparisons.

[Stas and colleagues](https://arxiv.org/abs/2509.09464v2) demonstrate remote heralding and phase readout with networked quantum memories. [Zhang and Jennewein](https://arxiv.org/abs/2501.16670) treat optical reference constraints and superselection. These make the cost of an actual receiver more than a count of shared pairs. Our [model](../science/model.md) assumes coherent local control, capture and phase calibration. The same distinction applies to [Weak-Light Loss Readout](https://github.com/GoGoKo699/Weak-Light-Loss-Readout), which accounts for loss in a fixed-number reference for a single slot.

## A common visibility

[Stellar Visibility Entanglement Cost](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/one-way.md) applies the [one-way Fisher formula](../science/fisher.md) to a common sign mean. Its [entropy argument](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/entropy-bound.md) and [interactive clock](https://github.com/GoGoKo699/Stellar-Visibility-Entanglement-Cost/blob/18000309335a2c7f3245576a9f35f54acb0b790f/science/one-way.md#an-interactive-benchmark-on-the-same-input) compare communication directions on the same promised inputs. The thermal-light result in that project separately treats random occupation and uniform estimation risk. For the optical motivation see [Tsang](https://arxiv.org/abs/1108.1829).

## Mathematical ingredients

- [Bennett et al.](https://doi.org/10.1103/PhysRevLett.70.1895) supply teleportation. The time receiver has to keep the direction of teleportation coherent in every classical transcript.
- [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) develops state discrimination, local measurements and teleportation. The [learning bridge](../learning/README.md) identifies the specific sections.
- [Zhu et al.](https://arxiv.org/abs/2402.18446v2), Propositions 5–6, formulate entanglement-assisted positive-partial-transpose discrimination and its cost. Here the transposed signal difference has rank two, the interactive local protocol achieves the resulting bound, and one-way messages obey a stricter rank inequality.
- [Bennett et al.](https://arxiv.org/abs/quant-ph/9604024) give the mixed-state entanglement-of-formation framework. The perfect-bias argument uses the interpolation idea of [Maassen and Uffink](https://doi.org/10.1103/PhysRevLett.60.1103) and the [Riesz–Thorin theorem](https://joelshapiro.org/Pubvit/Downloads/joel_opinterp_1.pdf), Theorem 1.2. The compressed decision matrix need only be a contraction. The [fixed-bias proof](../science/entropy.md) separately controls the small Schmidt weights by averaging over thresholds.

The [bibliography](sources.bib) records the sources used here. The comparisons specify the overlap under the stated models. They do not certify priority over all possible protocols.

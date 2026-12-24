# Reading the arrival time without revealing the path

Two telescopes share a clock. They want a timestamp and a quantum memory in which the two possible paths of a photon can still interfere. What must they share before the light arrives?

The first ten questions connect the physical signal to the rules for measuring it at a distance. The next twenty follow the receiver and the proofs of its cost. M08, M18, M21, M23 and M30 also trace what changes when the stations estimate one visibility across many blocks. A pair that would cover only one of two separate measurements can help with both.

The background draws on John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). Links to the scientific account lead to the assumptions and derivations specific to the telescopes.

## Phase 1 · Background and preliminaries

### M01 What can one telescope store during a block?

Start with the [local memory](../science/model.md#the-photon-and-the-two-records). Each of M arrival times has a distinct state. Local vacuum is compatible with a photon at the other station, so a local absence alone cannot establish that the block was empty.

### M02 What does a timestamp have to preserve?

In one bin from M01 the two possible locations span a path qubit. Follow the [transfer to two flags](../science/model.md#what-must-survive) on a superposition. Preserving the cross terms between paths protects even correlations with a distant reference. Recording the bin can still erase coherence between times.

### M03 How does interference show up in two local readings?

Connect the cross terms in M02 to the [correlation between analyzer outcomes](../science/model.md#why-a-time-record-matters-to-an-interferometer). Changing the relative analyzer phase samples two components of the complex coherence. With a shared phase convention, the product of two X outcomes distinguishes the sum of the paths from their difference.

### M04 How much entanglement do the stations start with?

Separate the stored signal in M01 from the [independent shared pair](../science/model.md#resources-and-direction). A maximally entangled pair of rank K supplies log₂ K ebits. For [unequal Schmidt weights](../science/entropy.md#model-and-results), the entropy depends on how the weight is distributed across the K terms.

### M05 Who can act on a measurement record?

Combine the flags in M02 with the resource in M04 under [local operations and classical communication](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=23) (Watrous §6.1.3). In the [one-way experiment](../science/model.md#resources-and-direction) Bob must decide using Alice’s messages and his own systems. A reply can change what Alice does in the two-way experiment.

### M06 How can a record reveal the path by accident?

Apply M02 and M05 to [one local measurement outcome](../science/receiver.md#the-local-measurement). A Kraus operator describes the transformation associated with that outcome. Separate records for vacuum and occupation would distinguish the paths even if nobody later read those records.

### M07 What does a teleportation message tell its recipient?

With the pair and communication in M04–M05, a Bell measurement supplies the label of a correction. Trace this role from [Watrous §6.3.1, Scenario 6.46](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=50) to the [digit corrections](../science/receiver.md#what-the-messages-do). Here the sender’s identity itself must stay coherent.

### M08 How should a sign decision be scored?

Use M03 and M05 to define the [fair sign test with a hidden uniform bin](../science/model.md#what-must-survive). Bias β equals twice the probability of a correct answer minus one, counting every trial. [Watrous §3.1.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5) connects Bob’s best decision to the trace norm of a state difference.

Now vary the probability of a plus sign slightly around one half. The [visibility experiment](../science/fisher.md) asks how sensitively Bob’s record responds to the common sign mean. For a single block at zero mean, take the conditional mean of the sign given each possible record. The best decision based on those records has bias equal to the average **absolute value** of that mean. Fisher information averages its **square**. Explain why outcomes of different reliability can matter even when they favor the same guess.

### M09 What restriction survives any exchange of classical messages?

Following M05–M06, sum the product effects of local records for each decision. These [separable effects](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=23) stay [positive under partial transpose](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=44) (Watrous §6.1.3 and Definition 6.39). This gives a [bound that covers arbitrary interaction](../science/bias.md#a-converse-for-arbitrary-interaction).

### M10 Why can a sign test certify the cost of a timestamp?

Combine M02–M03 and M08–M09. A [perfect timing instrument followed by X measurements](../science/model.md#what-must-survive) solves the sign test, so a lower bound on its cost applies to timing too. The challenge for a receiver using M07 is to rule out the path records of M06.

## Phase 2 · Narrative and innovation

### M11 How can one pair handle four arrival times?

Use the pair in M04 to [split the bin into two digits](../science/receiver.md#one-pair-carries-a-digit-in-either-direction). For K = 2, the [second bin](../science/receiver.md#example-and-costs) gives Alice 1 and Bob 0 on either path. In a K by K grid, the occupied station keeps its designated digit and teleports the other as in M07.

### M12 How can both stations act without choosing a sender?

Combine M06 and M11 in [one operation per local outcome](../science/receiver.md#the-local-measurement). The occupied branch makes a Bell projection. The vacuum branch retains the pair index and supplies a uniform outcome amplitude. Orthogonal flags and the shift and phase identity make the measurement complete.

### M13 What rules out a hidden trace of the sender?

Track M12 through the [simultaneous exchange and controlled corrections](../science/receiver.md#what-the-messages-do). For every pair of messages the paths acquire the same amplitude factor and identical digit values. The normalized map therefore preserves the path as required in M10, even when the stations read the digits.

### M14 Why can two-way communication cover at most K² bins perfectly?

Apply M09 to the [difference of the two sign mixtures](../science/bias.md#a-converse-for-arbitrary-interaction). Its partial transpose has just two nonzero eigenvalues, ±1/√M. The pair’s partial transpose contributes a trace norm of K. Thus β ≤ K/√M, matching M13 at the perfect threshold by M10.

### M15 What makes the one-way bound stricter?

Under M05, Alice can send a refined outcome and Bob can wait. Apply M08 to [Bob’s conditional states](../science/bias.md#a-stronger-converse-for-one-way-messages). Their difference involves a matrix with M bin columns and K resource rows. Its rank and measurement completeness bound the bias by √(K/M) when K ≤ M.

### M16 How can Bob recover the bin without replying?

For M ≤ K, follow the [opposite modular shifts](../science/bias.md#a-one-way-receiver) on the two paths of M11. Both produce the same pair state. Alice’s Fourier measurement erases her local time index and lets Bob correct the phase. This attains M15 while preserving the flags if the X measurements are omitted.

### M17 What can the stations recover below the perfect threshold?

Use M13 or M16 on a [cyclic interval of d bins](../science/bias.md#exact-biases-below-threshold) with d equal to K² or K respectively. Summing the signed correlations over the intervals containing the true bin gives √(d/M). Fair guesses elsewhere count too. Unequal path amplitudes prevent this filter from meeting M02.

### M18 How much can a reply improve the sign decision?

Match M14–M15 with M17 to obtain the [two exact bias laws](../science/bias.md#exact-sign-discrimination), each capped at one. For four bins and one Bell pair, a reply raises bias from 1/√2 to one. At certainty the separate constructions in M13 and M16 also certify the timing costs.

Keep the one-way rule and use two independent four-bin blocks with the common mean from M08. Giving the pair to one block yields at most 2/3 + 2/5 = 16/15 total Fisher information at zero. In the [joint receiver](../science/fisher.md), trace how the words 11 and 12 both benefit from extra weight on first bin 1. Its 353/315 total rules out a bound based on splitting the pairs between blocks. The [control with words 11 and 22](../verification/finite_visibility.py) tests that explanation.

### M19 Can many tiny Schmidt weights buy perfect discrimination cheaply?

Return to M04 and extend M14 to a [matrix acting on the square roots of the weights](../science/entropy.md#two-way-converse). Perfect bias forces this vector to be fixed. [Norm interpolation](../science/entropy.md#perfect-bias) then gives at least ½ log₂ M ebits even with two-way messages. Equality is attained for square M.

### M20 How does permitting errors change the two-way entropy bound?

When M19 no longer guarantees a fixed vector, [split the weights at complementary thresholds](../science/entropy.md#a-bound-uniform-in-the-schmidt-rank). Average the probability carried by small weights over those thresholds. Entropy controls that average, giving a bias bound whose error vanishes as M grows independently of the Schmidt rank.

### M21 Why does one-way communication have a different entropy cost?

Repeat M15 with [rows weighted by the resource amplitudes](../science/entropy.md#one-way-converse). At certainty, equal singular values force every Schmidt weight to be at most 1/M. At lower bias, splitting the rows as in M20 bounds what the small weights can contribute to Bob’s decision.

M18 calls for a different bound when several blocks share a register. Each change of one path contributes to the sensitivity. Charging the full memory to each change would count the same resource repeatedly. Use [Watrous, Chapter 5, Eq. (5.185)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) to relate the separate conditional entropies of the bin labels to their joint conditional entropy. The [collective bound](../science/fisher.md) uses one reference register for all labels in each occupation pattern.

### M22 How can two-way messages exploit unequal weights?

To approach M20, give one label weight 1 − p and spread p over M others. The [local parity measurements](../science/entropy.md#two-way-construction) reveal who should send the correction while retaining two interfering alternatives. Their amplitudes yield bias 2√(p(1 − p)).

### M23 How can Alice reach the one-way entropy rate?

Combine M08 and M21 with a [Fourier measurement carrying a common phase pattern](../science/entropy.md#one-way-construction). Mixing a point mass with a uniform weight distribution in proportion p gives bias at least √p. Taking p = b² reaches the leading cost for target bias b.

For visibility, follow [Alice’s packing of the retained labels](../science/fisher.md). The number of slots is fixed by the Bell budget. On success Bob can infer Alice’s occupied positions coherently from his own registers and her loss flags. As in M16, he can correct the phase from an erasure measurement without reading the path. Explain why overflow must still count when computing information per input block.

### M24 Do mixed resources change either leading cost?

Use [affinity of bias and concavity of the bounds](../science/entropy.md#mixed-resources-and-sharpness) to extend M19–M21 to entanglement of formation. By M22–M23, as M grows at fixed bias b, the costs divided by log₂ M tend to (1 − √(1 − b²))/2 with replies and b² without them. At [90% sign success](../science/README.md#what-changes-with-the-resource-measure) these coefficients are 0.2 and 0.64.

### M25 What changes when an entire block can be empty?

Add the empty record in M01 to the task in M10. In the [one-way proof](../science/vacuum.md#one-way-exact-threshold) Bob needs one more orthogonal direction alongside the M bin vectors of M15. Reserving residue zero in M16 achieves exactly K − 1 bins.

### M26 How can the stations rule out some bins and keep testing?

For the two-way task in M25, [test a group of d − 1 bins](../science/vacuum.md#recycle-the-remaining-rank) using a rank-d pair. Bob tests one combined subspace, respecting M06. A negative answer leaves either vacuum or a later bin together with a maximally entangled pair of rank d − 1.

### M27 What must be erased after a positive group test?

In M26 the two paths leave different resource states. Adapt the corrections of M12–M13 to [put the same group index at Alice](../science/vacuum.md#recycle-the-remaining-rank) with equal amplitudes. Adding the groups over successive ranks guarantees K(K − 1)/2 bins while preserving the path.

### M28 Why does recognizing vacuum limit even a fully interactive receiver?

Refine the separable effects of M09 into [product terms for the empty and occupied reports](../science/vacuum.md#why-the-vacuum-takes-up-capacity). Occupied terms must vanish on vacuum. Completeness also constrains the unused double-occupation sector. Together these restrictions force a capacity below K², leaving a gap above M27 in general.

### M29 When does the empty record cost exactly one more Bell pair?

For M = 4ʳ, M28 excludes the r pairs sufficient in M13. An [extra pair checks occupation parity](../science/vacuum.md#an-exact-cost-in-bell-pairs) while preserving both paths. Thus 1,024 bins require six pairs with vacuum and five with a promised photon. At other sizes M27 can save rank over a separate parity check.

### M30 Which cost applies to an interferometer?

Start with the [physical record and input promise](../science/model.md#why-a-time-record-matters-to-an-interferometer). M18 gives exact rank costs for perfect timing and sign decisions with maximally entangled pairs. M24 gives [entropy rates for signs](../science/entropy.md#model-and-results). M25–M29 bound [timing with vacuum](../science/vacuum.md#when-the-block-can-be-empty). The [remaining timing and sign questions](../science/README.md#what-changes-with-the-resource-measure) concern general ranks with vacuum and perfect two-way entropy costs for nonsquare M.

If the target is a common real visibility near zero, combine M18, M21 and M23. Let L independent one-photon blocks and the bin count M both grow. When the number of Bell pairs divided by L log₂ M tends to r, the [optimal one-way Fisher information per block](../science/fisher.md) tends to **min(1, 4r/(1 + 2r))**. At r = 1/8 this gives 2/5, compared with 1/8 for fixed separate assignments. Explain why matching the full information rate at r = 1/2 still leaves the cost of a perfect timestamp unchanged. The idealized results assume coherent storage and local control. Optical loss, multiple photons and the cost of a shared phase reference lie outside the model.

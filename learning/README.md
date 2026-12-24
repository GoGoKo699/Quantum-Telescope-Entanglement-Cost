# From teleporting a qubit to recording an arrival time

Imagine four time bins on a two-by-two grid. A photon occupies the second bin, in a superposition of the left and right telescopes. Someone reading only the final two digits should learn **row 0, column 1**. Someone inspecting the apparatus records, including discarded records, should learn nothing about which arm supplied the digits.

Use the [30 milestones](MILESTONES.md) as a map. The four-bin example comes back when the stations want to estimate a common interference fringe across many blocks. Then they can spend a Bell pair on more than one block at a time.

## A route through Watrous

The single starting text is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. Page numbers below refer to the author's linked chapter PDFs.

| Start here | Translate into the telescope experiment |
| --- | --- |
| [§6.3.1, Scenario 6.46, p. 50](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=50) | The shared registers X and Y become the two resource halves. The input Z becomes one time digit. Here the direction depends on a quantum path. |
| [§6.1.3, p. 23](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=23) | A refined local transcript gives a product effect. Group transcripts by the reported sign to obtain a separable measurement. |
| [Definition 6.39, p. 44](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=44) | Transpose the whole of Bob's side, including his resource. Product effects remain positive. An entangled input need not. |
| [§3.1.1, Theorem 3.4, p. 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5) | The equally likely states are mixtures over a hidden time. After Alice's message, retain the outcome probabilities in Bob's two subnormalized states. |
| [Chapter 5, Eq. (5.185)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Strong subadditivity bounds the joint conditional entropy of the bin labels by the sum of their individual conditional entropies given the same register. This is how the many-block proof counts the shared memory once. |

## 1. Keep the direction out of the record

Start with [M01–M07](MILESTONES.md#m01-what-can-one-telescope-store-during-a-block). In ordinary teleportation a two-bit Bell result tells the receiver which correction to apply. In the telescope the identity of the sender would itself reveal the path.

For the second bin, if Alice has the photon, she keeps 1 and teleports 0. If Bob has it, he keeps 0 and teleports 1. The vacuum arm also announces two bits, retaining its half of the pair for the later correction. A single coherent measurement at each site realizes both instructions. Locally testing for a photon first would make the two paths distinguishable forever.

Suppose Alice announces the X correction and Bob the Z correction. In the Alice-occupied branch Bob holds $`X|0\rangle=|1\rangle`$ before correction. In the Bob-occupied branch Alice holds $`Z|1\rangle=-|1\rangle`$. Applying the appropriate inverse on flag zero at each site removes even the minus sign. The [receiver](../science/receiver.md) proves this for every transcript. Each of the 16 transcripts has amplitude $`1/4`$ and probability $`1/16`$ on either path.

## 2. Ask for less to prove necessity

Continue with [M08–M18](MILESTONES.md#m08-how-should-a-sign-decision-be-scored). Keep only the relative sign of the two paths. A perfect time receiver can read this bit from local X parity, so any limit on reading the bit applies to the original task.

The sign mixtures have the same populations. Subtracting them leaves a pair of cross terms per bin. After partial transposition, each pair connects the same vacuum vector to a different double-occupation vector. Adding four orthogonal unit vectors gives length two. Dividing by four gives eigenvalues $`\pm1/2`$. One Bell pair contributes a factor two to the trace norm and allows unit bias. For five bins the bound drops below one. See the [partial-transpose calculation](../science/bias.md#a-converse-for-arbitrary-interaction).

Now forbid replies. Once Alice gives her record, Bob's decision uses a matrix with only two resource rows for four bin columns. Its rank gives bias at most $`1/\sqrt2`$. The [interval construction](../science/bias.md#exact-biases-below-threshold) reaches this value. The loss arises before Bob's final measurement, so a better detector at Bob alone cannot restore certainty.

## 3. Change one assumption at a time

[Milestones M19–M24](MILESTONES.md#m19-can-many-tiny-schmidt-weights-buy-perfect-discrimination-cheaply) replace a flat resource spectrum by arbitrary Schmidt weights. Rank counts even tiny weights. Entropy discounts them. In the [entropy proof](../science/entropy.md), first locate the matrix whose operator norm is at most one and whose individual entries are at most $`1/\sqrt M`$ in modulus. Perfect bias forces a fixed vector. With errors the vector need no longer be fixed, so the proof tracks the mass of small weights across cutoffs.

[Milestones M25–M29](MILESTONES.md#m25-what-changes-when-an-entire-block-can-be-empty) return to maximally entangled pairs and allow an empty input. The earlier operation assigns two ordinary digits even to vacuum, making its output ambiguous. The [recursive receiver](../science/vacuum.md#recycle-the-remaining-rank) tests groups of bins in succession. A negative result leaves a smaller entangled pair for the next group. This is where the extra classical rounds enter.

## 4. Estimate a common visibility

Return to the four bins of [M18](MILESTONES.md#m18-how-much-can-a-reply-improve-the-sign-decision). Each block again has one photon and an independent hidden uniform bin. Now the independent signs have the same unknown mean $`v`$. A positive mean makes plus signs more frequent. Only Alice can send messages. How sensitive is Bob's complete record to a small change in the mean near zero?

Imagine Bob knew both signs in a two-block trial. Two plus signs give a score of 2, opposite signs give 0 and two minus signs give −2. These scores are the slopes of the natural logarithms of the probabilities at zero. With only a measurement record, Bob averages the possible scores conditional on that record. **Fisher information is the mean square of this conditional score.** A sign guess can discard how strongly the data favor one answer.

With one Bell pair, a fixed assignment gives one block at most 2/3 units of information and the other at most 2/5. The [joint receiver](../science/fisher.md) uses the pair to teleport one qubit encoding both blocks. When both photons are at Alice, the two bin words 11 and 12 share first bin 1. For either word, the alternative path of the second photon leaves just bin 1 at Alice. The receiver gives that bin extra weight when Alice has only the first photon. Changing the two squared weights from 2 and 2 to 16/5 and 4/5 raises the total from **16/15** to **353/315**. Move the second word to 22 and the advantage disappears. [Run the comparison](../verification/finite_visibility.py) on all 64 possible bin and sign inputs.

For [M30](MILESTONES.md#m30-which-cost-applies-to-an-interferometer), ask why the saving can persist. Alice can pack retained bin labels together and erase the record of their positions coherently. Bob keeps even the outcomes where the labels exceed the available space. In the converse, use the same reference register for every label in a given occupation pattern. Equation (5.185) bounds their combined information. The [one-way proof](../science/fisher.md) then relates this entropy bound to the slopes that Bob can measure.

When the number of blocks and the number of bins per block both equal $`L`$, take a total of $`\lfloor L\log_2 L/8\rfloor`$ Bell pairs. In the limit, fixed separate assignments yield **1/8 per block**. Joint one-way processing reaches **2/5 per block**. This comparison concerns local sensitivity at zero. It leaves open which joint measurement works best for two blocks.

Compare the full complex maps in [timing.py](../verification/timing.py), the decision probabilities in [entropy.py](../verification/entropy.py) and the outcome slopes in [finite_visibility.py](../verification/finite_visibility.py). The [verification guide](../verification/README.md) explains what each check establishes.

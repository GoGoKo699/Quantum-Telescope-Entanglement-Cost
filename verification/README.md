# Reproduce the finite checks

Run these from the repository root with Python 3.11 or newer and NumPy. Leave Python assertions enabled. The scripts use synthetic states, require no external data and raise exceptions on failure. For a fresh environment install the tested dependency with `python -m pip install -r verification/requirements.txt`.

```bash
python verification/timing.py
python verification/sign.py
python verification/entropy.py
python verification/finite_visibility.py
```

| File | Calculation | Expected result |
| --- | --- | --- |
| [timing.py](timing.py) | Contract the local instruments with the shared pair. Compare amplitudes on the entire path basis, including a reference index. Test both branches of each recursive measurement. | Four occupied-only passes for ranks 1–4, four vacuum passes for ranks 2–5. At rank four, 256 corrected transcripts and 36 successful leaves at the first recursive step. |
| [sign.py](sign.py) | Diagonalize transposed sign ensembles and pair states. Sum the interval filter probabilities, including random guesses. Check the modular shifts, Fourier correction and complex two-column bound. | Both sign and correction checks pass. Integer vacuum upper bounds at ranks 2, 3, 4, 8, 32 are 1, 4, 10, 52, 976. |
| [entropy.py](entropy.py) | Evaluate local measurement probabilities for two spectra and compare their biases with the formulas. Integrate the entropy proof over constant tail sets on six test contractions. | 30 cases per receiver and six contraction checks pass. |
| [finite_visibility.py](finite_visibility.py) | Construct Alice’s complete measurement and compute Bob’s Fisher information for two four-bin blocks sharing one Bell pair. | The 16,384 effects sum to the identity. Total information is 353/315, exceeding the best fixed separate allocation by 17/315. |

The amplitude checks use absolute tolerance $`10^{-12}`$, the entropy checks $`2\times10^{-11}`$. The two-column experiment uses a fixed random seed. Comparing complex amplitudes tests relative phases that a classical outcome histogram would miss. The filter check starts with the two conditional amplitudes after a corrected interval receiver. The separate timing test checks the underlying isometry.

## Check the joint visibility measurement

The [two-block example](../science/fisher.md) uses one common sign mean and counts every trial at zero mean. The program combines the signed cyclic shifts on both blocks with the four teleportation outcomes. It checks completeness over the full input space and contracts two representative branches with the Bell state. After correction, each branch has the same normalized state and derivative by symmetry.

The program builds that state from the 64 possible bin and sign inputs. For the derivative it weights each input by the sum of the two signs. It constructs the symmetric logarithmic derivative, measures in its eigenbasis and computes the ordinary Fisher information from the resulting probabilities and slopes. The measured totals must agree with the exact fractions to within 2 × 10⁻¹².

| Change to the example | Expected total information | What changes |
| --- | --- | --- |
| Give bins 1 and 2 equal weight when Alice holds only the first photon | 16/15 | The gain over the separate receiver disappears. |
| Replace word 12 with 22 at the original weights | 1013/990 | The two words no longer share the favored first bin. |
| Map both qubit directions onto the same vector in the seed | 19/25 | The qubit no longer distinguishes the two alternatives. |

Varying the first bin’s weight while keeping the two weights at a sum of four gives a peak near 3.207543 with total information about 1.120637895. This search leaves the unrestricted two-block optimum open.

The [proofs](../science/README.md) establish statements for general dimensions. Small matrix tests cannot determine the unrestricted vacuum optimum, validate real optical hardware or demonstrate a limiting theorem.

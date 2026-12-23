# Reproduce the finite checks

Run these from the repository root with Python 3.11 or newer and NumPy. The scripts use synthetic states, require no external data and raise exceptions on failure. For a fresh environment install the tested dependency with `python -m pip install -r verification/requirements.txt`.

```bash
python verification/timing.py
python verification/sign.py
python verification/entropy.py
```

| File | Calculation | Expected result |
| --- | --- | --- |
| [timing.py](timing.py) | Contract the local instruments with the shared pair. Compare amplitudes on the entire path basis, including a reference index. Test both branches of each recursive measurement. | Four occupied-only passes for ranks 1–4, four vacuum passes for ranks 2–5. At rank four, 256 corrected transcripts and 36 successful leaves at the first recursive step. |
| [sign.py](sign.py) | Diagonalize transposed sign ensembles and pair states. Sum the interval filter probabilities, including random guesses. Check the modular shifts, Fourier correction and complex two-column bound. | Both sign and correction checks pass. Integer vacuum upper bounds at ranks 2, 3, 4, 8, 32 are 1, 4, 10, 52, 976. |
| [entropy.py](entropy.py) | Evaluate local measurement probabilities for two spectra and compare their biases with the formulas. Integrate the entropy proof over constant tail sets on six test contractions. | 30 cases per receiver and six contraction checks pass. |

The amplitude checks use absolute tolerance $`10^{-12}`$, the entropy checks $`2\times10^{-11}`$. The two-column experiment uses a fixed random seed. Comparing complex amplitudes tests relative phases that a classical outcome histogram would miss. The filter check starts with the two conditional amplitudes after a corrected interval receiver. The separate timing test checks the underlying isometry.

The [proofs](../science/README.md) establish statements for general dimensions. Small matrix tests cannot determine the unrestricted vacuum optimum, validate real optical hardware or demonstrate a limiting theorem.

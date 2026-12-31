# Reproducing the checks

Run from the repository root with Python 3.10 or later.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script compares the trace reduction with a direct integration of the linear estimator's residual over 32 spin words. It samples 100 posteriors and uses both detector variances. It enumerates sign sums at ten Hamming distances and three gains for the pairwise decoding estimate. Both sets should pass.

The last line compares the trace distance for a finite diagonal readout on an entangled input with the square-root error bound. This example illustrates why the output spin register must be included. It is neither a diamond-norm optimization nor a simulation of the large optical experiment. The [converse](../science/converse.md) and [achievability argument](../science/construction.md) are analytical.

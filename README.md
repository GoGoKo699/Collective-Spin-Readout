# Reading an entire spin register through collective optical modes

One light pulse records a weighted sum of many spins. A single sum generally hides the individual signs. How many fresh optical modes suffice to measure **every** spin while leaving the register in the measured basis state?

In an ideal controlled-displacement model, give the experiment a total squared gain of $`64\ln n`$ for $`n`$ spins. For error tending to zero, the asymptotically optimal mode counts are

| Available weights | Modes to leading order |
| --- | --- |
| Real | $`2(\ln 2)n/\ln\ln n`$ |
| Complex | $`(\ln 2)n/\ln\ln n`$ |

**Two programmable quadratures halve the leading mode cost.** The same limits apply even when a quantum receiver saves every pulse and uses classical feedback to choose new weights. A fixed list of random signs with homodyne or heterodyne detection attains the corresponding bound.

The error tests the entire quantum measurement instrument, including inputs entangled with a reference. Squared gain is a coupling budget. It does not bound the total optical energy radiated by a polarized register. The results concern an ideal linear displacement interface, and the decoder may take exponential time.

## Where to start

- [Physical assumptions and theorem](science/README.md)
- [Why the adaptive receiver cannot do better](science/converse.md)
- [Random masks and a nondemolition readout](science/construction.md)
- [Learning map](learning/README.md) · [Related results](references/README.md) · [Reading guide](llms.txt)

Install `python3 -m pip install -r verification/requirements.txt` and run `python3 verification/check.py`. The [verification guide](verification/README.md) explains the finite tests and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

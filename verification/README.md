# Reproduce the finite checks

With Python 3.12 and NumPy 2.3.5, run

    python3 verification/run_all.py

The checks use the same geometry and assignment model as the proofs.

| Check | What it establishes |
| --- | --- |
| [Cubic fit](asymmetric_cycle_probe.py) | Builds the face and fault traces of a periodic cubic lattice of side four. Convolution gives exact population histograms up to floating-point arithmetic. The specified simultaneous iteration recovers 192 heterogeneous forward and reverse rates. |
| [Profiled Fisher information](asymmetric_cycle_information.py) | Computes the observed multinomial score directly and removes the full parity-supported latent tangent and all other assignment scores by least squares. At small fault rates, halving the rate changes the one-cube and two-cube reverse information by factors near 16 and 4. |
| [Robustness](robustness.py) | Checks the population-law equivalences underlying the parity-leakage and cross-talk examples. |

The optional seeded simulation uses 300,000 ordinary single-round shots on the same synthetic lattice.

    python3 verification/asymmetric_cycle_probe.py --with-sample

At fault scale 0.01, the maximum absolute errors in this simulation were about 0.0011 for the forward rates and 0.033 for the reverse rates. The fixed comparison illustrates the statistical cost of rare activations. See the [precision proof](../science/precision.md) and the [fit guarantee](../science/fit.md) for the general statements.

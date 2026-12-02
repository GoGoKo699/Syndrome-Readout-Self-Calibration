# Sensitivity to crosstalk and extraction faults

The assignment model treats each measured face as a binary channel applied after ideal commuting parity extraction. A violation of either cube identity in the ideal input to that model can imitate an assignment error. The following statements quantify that ambiguity on the same eleven-face patches used by the [fit](fit.md).

## Perturbation of the patch histograms

Fix an ideal reference model at a sparse operating point of the fit, with stable independent assignment channels and latent syndrome support inside the two cube parity checks. Suppose each actual observed patch histogram lies within total variation $`r`$ of its reference histogram. If sampling contributes an additional total variation $`\eta`$ on every patch, the bounds for the inverse-parity fit use $`r+\eta`$ in place of $`\eta`$. For sufficiently sparse operating points with $`(r+\eta)/\epsilon`$ small, the resulting error bounds relative to the reference rates are

```math
\|\Delta u\|_\infty=O(r+\eta),\qquad
\|\Delta v\|_\infty=O((r+\eta)/\epsilon).
```

Here $`\epsilon`$ is the data fault scale. The tensor inverse has bounded coefficients because there are eleven recorded bits and each detector has contrast bounded away from zero. If the true assignment mechanism changes by at most $`r`$ in total variation on each conditional patch output distribution, then the observed histogram obeys the same bound by averaging over the latent bits. An arbitrary change of latent law of total variation at most $`r`$ also obeys this bound by contraction under the readout channel. These bounds compare a fit with a specified reference product model.

## A matching ambiguity

Write $`\lambda_i=P(X_i=1)`$. At the sparse cubic operating points $`\lambda_i=\Theta(\epsilon)`$. An additional stochastic reverse flip of probability $`t`$ on $`X_i`$, followed by the reference channel $`(u_i,v_i)`$, is exactly the single channel $`(u_i,v_i+t d_i)`$, with $`d_i=1-u_i-v_i`$. Two descriptions therefore give the same distribution of the recorded data:

1. Use the parity-supported latent law and detector rates $`(u_i,v_i+t d_i)`$.
2. Apply the extra reverse flip to the latent law before readout, creating an invalid parity pattern with probability $`t\lambda_i`$, and use detector rates $`(u_i,v_i)`$.

This construction can change a single face on the full lattice, leaving all other measurements in place. Because the observations have the same law in the two descriptions, every estimator has expected absolute error at least half the rate gap in at least one of them. This gives an ambiguity of order $`r/\epsilon`$ in the reverse detector rate when unmodelled latent parity violations of probability $`r`$ are allowed. The construction takes $`t`$ small enough to keep both rate pairs in the interior and yields $``\Omega(\min\{r/\epsilon,1\})``$ over this contamination class.

There is a related local lower bound for an arbitrary conditional readout perturbation with total variation at most $`r`$ per input. Keep the same sparse latent law and vary a single reverse detector rate by $`\Delta`$, giving product reference matrices $`A,A'`$ on the fixed patch and observed laws $`q,q'`$. Their total variation difference is $`|\Delta|\lambda_i`$ because the only changed conditional output column at the target detector is the one used for $`X_i=1`$. Add the same zero-sum vector $`q-q'`$ to every conditional output column of $`A'`$. Every product readout probability is bounded below by a positive constant on the fixed patch, so for sufficiently small $`|\Delta|\lambda_i`$ the perturbed columns remain nonnegative and normalized. The resulting observed histogram is exactly $`q`$, with conditional perturbation size $`r=|\Delta|\lambda_i`$. This lower bound treats each patch output channel as an arbitrary conditional probability law.

## A circuit timing example

Measure each $`Z`$ face check by initializing a readout ancilla in $`\lvert0\rangle`$, applying CNOTs from its four edge data qubits to the ancilla, and reading the ancilla. Let a data edge $`e`$ lie on the shared face $`i`$ of the two cubes and choose a gate order that applies the CNOT from $`e`$ to $`i`$ before the CNOTs from $`e`$ to its other incident faces. An $`X`$ fault on $`e`$ before these gates flips the four adjacent face labels. A fault just after the gate to $`i`$ flips the remaining three labels. In the eleven-face patch, these two events leave traces $``\{i,a,b\}``$ and $``\{a,b\}``$, respectively, with $`a,b`$ on opposite sides of the shared face.

Start with a trivial face syndrome and use an edge fault occurring with probability $`\epsilon`$. An extraction with all such faults before the gates, followed by the extra reverse flip of probability $`t`$ at $`i`$, yields the same recorded law as an extraction with early faults of probability $`\epsilon(1-t)`$ and between-gate faults of probability $`\epsilon t`$, followed by the reference readout. These timing alternatives are disjoint per shot. This equality holds even for the full set of measured face labels. A between-gate fault probability comparable to the desired calibration accuracy times $`\epsilon`$ can therefore account for a discrepancy of that size in the inferred reverse rate.

The exact [robustness verifier](../verification/robustness.py) checks the circuit parity traces and both equal-law constructions with rational arithmetic.

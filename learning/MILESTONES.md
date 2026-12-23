# Project understanding map

This map connects the physical syndrome measurement to the calibration method and its precision. It has **30 milestones**. The **12 background/preliminaries milestones** connect the code geometry to a classical inverse problem. The **18 narrative/innovation milestones** follow the lower bound, the two-cube estimator, and the consequences of departing from the model. The [Preskill bridge](PRESKILL_BRIDGE.md) starts with John Preskill’s [*Quantum Information*, Chapter 7, *Quantum Error Correction*](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf) (March 2026). Section 7.18.1 provides the two-dimensional toric code example. Extending the face checks to a cubic lattice supplies the local parity relations used here.

The bridge also gives [supplementary statistical background](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics) for the inverse and precision calculations. The final comparison uses the [four-row proof](../science/four-row-calibration.md) to show how a change of geometry affects the calibration target.

| Route | Milestones | Main connection |
|---|---|---|
| Measurement and geometry | [M01](#m01-data-edges-and-check-faces)–[M04](#m04-the-neighboring-patch) | From data edges to the two cube parities |
| Model and statistical resources | [M05](#m05-asymmetric-assignment)–[M12](#m12-the-calibration-experiment) | From assignment matrices to a profiled calibration experiment |
| Information in the two patches | [M13](#m13-forbidden-coordinates)–[M20](#m20-from-information-to-local-shot-cost) | From forbidden coordinates to the sharp local precision laws |
| Constructive estimation | [M21](#m21-an-observable-initializer)–[M24](#m24-finite-sample-stability) | From raw moments to the simultaneous fit |
| Robustness and synthesis | [M25](#m25-correlated-output-faults)–[M30](#m30-the-whole-argument) | From systematic ambiguity to the scope of the result |

## Phase I — Background/preliminaries

### M01 Data edges and check faces

**Central question.** What lives on an edge and what lives on a face?

**Understanding target.** Identify the data qubits on lattice edges and the face check that applies Pauli $`Z`$ along four edge qubits. A check label refers to a detector output, while an edge label refers to a possible data-fault location.

**Prerequisites.** None within this map.

**Conceptual connection.** An edge fault can change more than one face outcome because several face operators share its qubit.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.18.1](PRESKILL_BRIDGE.md#reading-chapter-7).

### M02 Commuting outcomes

**Central question.** How does a single extraction produce an ideal bit string?

**Understanding target.** Associate each joint eigenvalue with a bit and its projector with an effect in one quantum-to-classical measurement. Interpret the outcome probability given by the measurement effects.

**Prerequisites.** [M01](#m01-data-edges-and-check-faces).

**Conceptual connection.** A joint probability law can have correlated bits even though every face check commutes with the others.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.1](PRESKILL_BRIDGE.md#reading-chapter-7).

### M03 Cube parity

**Central question.** Why do the six ideal face bits obey an exact relation?

**Understanding target.** Multiply the six face operators. Each boundary edge appears twice, the product is identity, and the ideal signs multiply to one.

**Prerequisites.** [M01](#m01-data-edges-and-check-faces), [M02](#m02-commuting-outcomes).

**Conceptual connection.** Parity follows from the physical measurement operators and survives a data error before the measurement.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.18.1](PRESKILL_BRIDGE.md#reading-chapter-7).

### M04 The neighboring patch

**Central question.** What changes in the union of two adjacent cubes?

**Understanding target.** Count eleven distinct faces in the union. Label a face by the subset of the two cube parity checks it touches. The common face touches both.

**Prerequisites.** [M03](#m03-cube-parity).

**Conceptual connection.** A local change can be classified by the parity pattern it toggles, which depends on the incidence geometry.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.18.1](PRESKILL_BRIDGE.md#reading-chapter-7).

### M05 Asymmetric assignment

**Central question.** What does it mean to calibrate a syndrome detector?

**Understanding target.** Read each column of a binary assignment matrix as a conditional distribution. Identify the forward error $`u_i`$, reverse error $`v_i`$, and contrast $`d_i=1-u_i-v_i`$.

**Prerequisites.** [M02](#m02-commuting-outcomes).

**Conceptual connection.** The unseen prevalence of ideal one-bits is different from the chance that a detector reports zero when the ideal bit was one.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.5.2](PRESKILL_BRIDGE.md#reading-chapter-7).

### M06 A conditional product model

**Central question.** Which distributions factorize?

**Understanding target.** Write the report law as a tensor product transition acting on the ideal law. Conditional detector independence allows correlated ideal outcomes and correlated marginal reports.

**Prerequisites.** [M03](#m03-cube-parity), [M05](#m05-asymmetric-assignment).

**Conceptual connection.** Separately identify the source of correlation and the apparatus that distorts it.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.5.2](PRESKILL_BRIDGE.md#reading-chapter-7).

### M07 Classical inversion

**Central question.** What is inverted by a candidate set of detector rates?

**Understanding target.** Invert the tensor transition under a positive-contrast assumption. Interpret the output as a signed probability reconstruction until its constraints have been verified.

**Prerequisites.** [M05](#m05-asymmetric-assignment), [M06](#m06-a-conditional-product-model).

**Conceptual connection.** Inversion acts on accumulated shot statistics. It leaves the quantum experiment and its records untouched.

**Source pointers.** [Supplementary statistics](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics), [Estimator and guarantee](../science/fit.md).

### M08 Sparse pre-extraction faults

**Central question.** Why does a single physical fault imply a hierarchy of pattern probabilities?

**Understanding target.** Trace an edge $`X`$ error to the adjacent face checks. Compare an event possible with one active edge to one requiring two, at small rate $`\epsilon`$.

**Prerequisites.** [M01](#m01-data-edges-and-check-faces), [M03](#m03-cube-parity), [M04](#m04-the-neighboring-patch).

**Conceptual connection.** Use the independent edge-fault law to analyze an operating point while leaving the ideal word distribution unknown in the fit.

**Source pointers.** [Preskill §7.5.2](PRESKILL_BRIDGE.md#reading-chapter-7), [Model and assumptions](../science/model.md), [Precision and proof](../science/precision.md).

### M09 One round and many shots

**Central question.** What is a shot and what is counted?

**Understanding target.** One shot contributes one vector of detector outcomes from an ordinary extraction round. Empirical word frequencies pool independent shots and can be formed for many overlapping patches from each vector.

**Prerequisites.** [M02](#m02-commuting-outcomes), [M04](#m04-the-neighboring-patch), [M06](#m06-a-conditional-product-model).

**Conceptual connection.** Reusing recorded bits changes the statistic without adding an extraction or claiming independence among face estimates.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.1](PRESKILL_BRIDGE.md#reading-chapter-7), [Estimator and guarantee](../science/fit.md).

### M10 Local probability changes

**Central question.** What determines Fisher information for a direction in a discrete law?

**Understanding target.** Expand relative entropy for a small mass-preserving perturbation. Its quadratic term weights each squared probability derivative by the inverse observed probability.

**Prerequisites.** [M06](#m06-a-conditional-product-model), [M09](#m09-one-round-and-many-shots).

**Conceptual connection.** With observed probabilities bounded below, comparing derivative norms reveals which perturbation is harder to resolve.

**Source pointers.** [Precision and proof](../science/precision.md), [Supplementary statistics](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics).

### M11 Unknown rates as nuisance

**Central question.** What does it mean to profile out information?

**Understanding target.** Approximate a target derivative by derivatives produced by other unknowns, including the ideal syndrome probabilities. The residual determines the efficient information.

**Prerequisites.** [M07](#m07-classical-inversion), [M10](#m10-local-probability-changes).

**Conceptual connection.** A detector rate can affect observations strongly on its own while most of that effect can be imitated by changing nuisance parameters.

**Source pointers.** [Precision and proof](../science/precision.md), [Supplementary statistics](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics).

### M12 The calibration experiment

**Central question.** What is supplied, and what does the protocol return?

**Understanding target.** Summarize the one-round shot records, exact underlying cube parity, stationary detector model, sparse fault regime, unknown ideal distribution, and directional rate estimates.

**Prerequisites.** [M03](#m03-cube-parity), [M04](#m04-the-neighboring-patch), [M08](#m08-sparse-pre-extraction-faults), [M09](#m09-one-round-and-many-shots), [M11](#m11-unknown-rates-as-nuisance).

**Conceptual connection.** State the operational question before comparing patch sizes. Both patches draw their input from the same experiment.

**Source pointers.** [Model and assumptions](../science/model.md), [Preskill §7.10.4](PRESKILL_BRIDGE.md#reading-chapter-7).

## Phase II — Narrative/innovation

### M13 Forbidden coordinates

**Central question.** What equations test a candidate calibration?

**Understanding target.** Form the inverse reconstruction and set its entries for parity-forbidden ideal words to zero. Understand the distinction between an ideal forbidden word and a physically possible erroneous report.

**Prerequisites.** [M03](#m03-cube-parity), [M07](#m07-classical-inversion), [M12](#m12-the-calibration-experiment).

**Conceptual connection.** A change of hidden probabilities with fixed allowed support leaves those inverse-coordinate equations unchanged at the true apparatus.

**Source pointers.** [Precision and proof](../science/precision.md), [Preskill bridge](PRESKILL_BRIDGE.md).

### M14 Single-bit repair derivatives

**Central question.** How does one wrong rate reach a forbidden word at first order?

**Understanding target.** Differentiate the inverse transition at the true calibration. A single-site directional error contributes only when the opposite word at that site is allowed, with magnitude proportional to its ideal mass.

**Prerequisites.** [M05](#m05-asymmetric-assignment), [M07](#m07-classical-inversion), [M13](#m13-forbidden-coordinates).

**Conceptual connection.** One-bit repairs turn a local derivative calculation into a problem about check incidence and predecessor weights.

**Source pointers.** [Precision and proof](../science/precision.md).

### M15 One-cube confounding

**Central question.** Why can the leading reverse response disappear?

**Understanding target.** Identify the weight-one forbidden coordinates. Their dependence on the high-probability zero word permits changes of the forward rates to cancel leading reverse effects.

**Prerequisites.** [M08](#m08-sparse-pre-extraction-faults), [M11](#m11-unknown-rates-as-nuisance), [M14](#m14-single-bit-repair-derivatives).

**Conceptual connection.** The second-order bottleneck is a property of the joint estimation model, so a calculation with the forward rates held fixed answers a different question.

**Source pointers.** [Precision and proof](../science/precision.md).

### M16 Independent fault pairings

**Central question.** Why do some second-order terms also cancel?

**Understanding target.** Read order-$`\epsilon^2`$ four-face probabilities as sums over pairings of distinct single-edge traces. Recognize how those terms match products already removed by eliminating the forward columns.

**Prerequisites.** [M08](#m08-sparse-pre-extraction-faults), [M15](#m15-one-cube-confounding).

**Conceptual connection.** Using the physical sparse law is what controls the coefficient after nuisance elimination.

**Source pointers.** [Precision and proof](../science/precision.md).

### M17 Opposite-face triples

**Central question.** Which surviving terms make the one-cube law sharp?

**Understanding target.** For each target face, identify a forbidden triple containing it and an opposite pair. A single edge cannot touch the two opposite faces, so the leading residual singles out the target reverse rate.

**Prerequisites.** [M03](#m03-cube-parity), [M16](#m16-independent-fault-pairings).

**Conceptual connection.** An explicit geometric separator certifies a surviving response of order $`\epsilon^2`$ instead of relying on a rank count alone.

**Source pointers.** [Precision and proof](../science/precision.md).

### M18 Two-cube unique repair

**Central question.** How does the shared face leave a first-order signal?

**Understanding target.** Follow a physical edge fault to its three-face trace. Removing the common face produces a forbidden word that violates both parities. The common face is its only allowed one-bit repair.

**Prerequisites.** [M04](#m04-the-neighboring-patch), [M08](#m08-sparse-pre-extraction-faults), [M14](#m14-single-bit-repair-derivatives).

**Conceptual connection.** The same argument applied to the shared face alone isolates its forward direction through the high-probability all-zero word.

**Source pointers.** [Precision and proof](../science/precision.md), [Preskill §7.18.1](PRESKILL_BRIDGE.md#reading-chapter-7).

### M19 The metric after profiling

**Central question.** Why do first- and second-order sensitivities give those Fisher powers?

**Understanding target.** Compare the profiled score norm with the inverse-coordinate forbidden residual. Contrast and observed-probability bounds keep the two fixed-dimensional metrics equivalent in the sparse limit.

**Prerequisites.** [M10](#m10-local-probability-changes), [M11](#m11-unknown-rates-as-nuisance), [M17](#m17-opposite-face-triples), [M18](#m18-two-cube-unique-repair).

**Conceptual connection.** Squaring the separated amplitudes gives $`\Theta(\epsilon^4)`$ for one cube and $`\Theta(\epsilon^2)`$ for the adjacent pair.

**Source pointers.** [Precision and proof](../science/precision.md), [Supplementary statistics](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics).

### M20 From information to local shot cost

**Central question.** Which statistical limit does the comparison describe?

**Understanding target.** Translate the efficient information into regular local precision. Take the local statistical limit at each positive $`\epsilon`$ before sending $`\epsilon`$ to zero.

**Prerequisites.** [M09](#m09-one-round-and-many-shots), [M12](#m12-the-calibration-experiment), [M19](#m19-the-metric-after-profiling).

**Conceptual connection.** Differentiate the local information law from a uniform guarantee at finite sample size or under a changing detector model.

**Source pointers.** [Precision and proof](../science/precision.md), [Estimator and guarantee](../science/fit.md).

### M21 An observable initializer

**Central question.** How can fitting begin without knowing any reference syndrome?

**Understanding target.** Use a local mean to begin estimating the forward rate. Compare a three-report centered moment with a two-report covariance to infer the contrast to leading order at the sparse physical operating points.

**Prerequisites.** [M06](#m06-a-conditional-product-model), [M08](#m08-sparse-pre-extraction-faults), [M18](#m18-two-cube-unique-repair).

**Conceptual connection.** A shared rare edge event creates both moments. Their ratio removes its leading rate and retains the contrast of the common detector.

**Source pointers.** [Estimator and guarantee](../science/fit.md).

### M22 Updating two directions

**Central question.** Which probability normalizes each residual?

**Understanding target.** Use the forbidden common-face pattern to correct the forward rate, and the two outside faces to correct the reverse rate. Normalize by the reconstructed all-zero mass and the reconstructed three-face mass, respectively.

**Prerequisites.** [M07](#m07-classical-inversion), [M13](#m13-forbidden-coordinates), [M18](#m18-two-cube-unique-repair), [M21](#m21-an-observable-initializer).

**Conceptual connection.** Order-one and order-$`\epsilon`$ denominators explain why the two directional estimates respond differently to histogram error.

**Source pointers.** [Estimator and guarantee](../science/fit.md), [Preskill bridge](PRESKILL_BRIDGE.md).

### M23 Overlapping patches

**Central question.** How can all detectors be fitted when neighbors are also unknown?

**Understanding target.** For each common face, use its two incident cubes and current neighboring rate estimates. Update directional estimates using the shared round records and distinguish a forward initialization pass from the ensuing joint iterations.

**Prerequisites.** [M04](#m04-the-neighboring-patch), [M09](#m09-one-round-and-many-shots), [M22](#m22-updating-two-directions).

**Conceptual connection.** The local update has a diagonal first-order response in the chosen constraints. Overlap permits one pass over detector sites.

**Source pointers.** [Estimator and guarantee](../science/fit.md).

### M24 Finite-sample stability

**Central question.** What controls the accuracy of the implemented estimator?

**Understanding target.** Connect empirical probability error to the shared-face rate error through the inverse and the rare-event denominator. Track any basin and sparsity assumptions alongside the shot count.

**Prerequisites.** [M09](#m09-one-round-and-many-shots), [M20](#m20-from-information-to-local-shot-cost), [M21](#m21-an-observable-initializer), [M23](#m23-overlapping-patches).

**Conceptual connection.** A lower-bound precision law and a constructive fit are complementary pieces of evidence.

**Source pointers.** [Estimator and guarantee](../science/fit.md), [Supplementary statistics](PRESKILL_BRIDGE.md#supplementary-probability-and-statistics).

### M25 Correlated output faults

**Central question.** How can detector cross-talk alter the fitted rates?

**Understanding target.** Interpret a departure from the product response as a change in the local observed distribution. Follow this perturbation through inversion and the reverse-rate denominator.

**Prerequisites.** [M06](#m06-a-conditional-product-model), [M22](#m22-updating-two-directions), [M24](#m24-finite-sample-stability).

**Conceptual connection.** A signal that occurs with probability of order $`\epsilon`$ cannot reliably resolve a comparable systematic mismatch with a larger sample alone.

**Source pointers.** [Model departures](../science/crosstalk.md), [Estimator and guarantee](../science/fit.md).

### M26 Ambiguous error location

**Central question.** Why can parity leakage imitate an assignment error?

**Understanding target.** Compare a reverse flip before assigning the ideal syndrome with a change in the reverse assignment probability. Understand how different models can produce the same observed law when latent parity violations are permitted.

**Prerequisites.** [M13](#m13-forbidden-coordinates), [M18](#m18-two-cube-unique-repair), [M25](#m25-correlated-output-faults).

**Conceptual connection.** The ambiguity places a limit on what the ordinary records can say about whether an error arose inside the extraction or at a detector.

**Source pointers.** [Model departures](../science/crosstalk.md).

### M27 Scope of the stability result

**Central question.** Which assumptions make the precision gain operational?

**Understanding target.** Combine stable independent detectors, sufficiently frequent physical activations, bounded contrasts, and exact or near-exact underlying parity. Distinguish the proven small-contamination rate from unrestricted circuit-level noise.

**Prerequisites.** [M12](#m12-the-calibration-experiment), [M20](#m20-from-information-to-local-shot-cost), [M24](#m24-finite-sample-stability), [M26](#m26-ambiguous-error-location).

**Conceptual connection.** A useful calibration can coexist with unresolved error propagation and device-specific validation.

**Source pointers.** [Model and assumptions](../science/model.md), [Estimator and guarantee](../science/fit.md), [Model departures](../science/crosstalk.md).

### M28 Finite verification

**Central question.** What can the reproducible calculations establish?

**Understanding target.** Trace the checks of local geometry, information after nuisance elimination, and population or empirical fits to their scientific claims. Read their fixed parameter and synthetic-data scopes.

**Prerequisites.** [M17](#m17-opposite-face-triples), [M19](#m19-the-metric-after-profiling), [M23](#m23-overlapping-patches), [M27](#m27-scope-of-the-stability-result).

**Conceptual connection.** Simulations can test implementation, conditioning, and failure cases. The asymptotic exponents rely on the proof.

**Source pointers.** [Verification guide](../verification/README.md), [Precision and proof](../science/precision.md), [Estimator and guarantee](../science/fit.md), [Model departures](../science/crosstalk.md).

### M29 Place among calibration models

**Central question.** How does this result connect to syndrome-based learning?

**Understanding target.** Compare learning directional readout rates with learning physical Pauli fault rates. On the two-cube patch, identify the unique repair at the shared face. On four rows, explain why the two violated triangles identify any single changed comparison. State what can be learned if one sign never occurs.

**Prerequisites.** [M12](#m12-the-calibration-experiment), [M20](#m20-from-information-to-local-shot-cost), [M27](#m27-scope-of-the-stability-result), [M28](#m28-finite-verification).

**Conceptual connection.** A detector column for an unused input cannot be learned. Weighting errors by the frequency of each input still controls the effect of fitting on a logical probability. Reversing every row sign preserves all comparisons, so the logical estimator needs separate information about one row.

**Source pointers.** [Related work](../references/RELATED_WORK.md), [Model and assumptions](../science/model.md), [Four-row calibration](../science/four-row-calibration.md), [Preskill bridge and Exercise 7.5](PRESKILL_BRIDGE.md#the-same-repair-idea-on-four-rows).

### M30 The whole argument

**Central question.** How do the measurement geometry, proof, estimator, and limits fit together?

**Understanding target.** Start from one stored syndrome vector per shot. Explain the parity relation, how the inverse exposes it, what first-order information survives nuisance fitting, how to recover the rates, and where systematic ambiguity enters.

**Prerequisites.** [M20](#m20-from-information-to-local-shot-cost), [M24](#m24-finite-sample-stability), [M26](#m26-ambiguous-error-location), [M28](#m28-finite-verification), [M29](#m29-place-among-calibration-models).

**Conceptual connection.** Give the one-cube versus adjacent-cube information laws with their resources and order of limits. Explain why the four-row result concerns weighted calibration at small detector noise and does not change the cube exponents.

**Source pointers.** [Model and assumptions](../science/model.md), [Precision and proof](../science/precision.md), [Estimator and guarantee](../science/fit.md), [Model departures](../science/crosstalk.md), [Four-row calibration](../science/four-row-calibration.md).

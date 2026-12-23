# Related work

## Redundant syndrome extraction

Kubica and Vasmer, [Single-shot quantum error correction with the three-dimensional subsystem toric code](https://doi.org/10.1038/s41467-022-33923-4), *Nature Communications* **13**, 6272 (2022), explain how redundant three-dimensional checks constrain noisy syndrome records. Their comparison with the stabilizer toric code gives the underlying cube parity. The present work uses that relation to calibrate the measurement apparatus. It neither assumes nor studies the performance of a single-shot decoder.

## Learning from ordinary syndrome records

Wagner, Kampermann, Bruß and Kliesch, [Pauli channels can be estimated from syndrome measurements in quantum error correction](https://doi.org/10.22331/q-2022-09-19-809), *Quantum* **6**, 809 (2022), give identifiability for specified Pauli channels and extend it to measurement errors in quantum data-syndrome codes. Their additive model assigns a fixed probability to toggling a given detector bit. Here each toggle probability depends on the true bit, and the latent law is profiled over all allowed syndromes. The extra unknown column of each channel creates the sparse reverse-error precision law.

Spitz, Tarasinski, Beenakker and O'Brien, [Adaptive weight estimator for quantum error correction in a time-dependent environment](https://doi.org/10.1002/qute.201800012), *Advanced Quantum Technologies* **1**, 1800012 (2018), use correlations of syndrome events to estimate noise weights for a matching decoder. Takou and Brown, [Estimating decoding graphs and hypergraphs of memory QEC experiments](https://arxiv.org/abs/2504.20212) (2025), extend such inversion to multipoint correlators for Pauli detector models. This project also extracts information from correlations, with a different use for them. A three-bit cumulant initializes the asymmetric rate fit, and forbidden-pattern tangents control its sharp local information.

Wimmer, Szangolies and Epping, [Calibration of syndrome measurements in a single experiment](https://doi.org/10.1088/1367-2630/ad9828), *New Journal of Physics* **26**, 123010 (2024), infer calibrated stabilizer expectation values in a circuit Pauli-noise model using an additional calibration experiment with two consecutive syndrome rounds. The interface here estimates two assignment probabilities per detector from ordinary records with one syndrome round per shot.

## Asymmetric assignment and blind estimation

Smith, Khosla, Self and Kim, [Qubit readout error mitigation with bit-flip averaging](https://doi.org/10.1126/sciadv.abi8009), *Science Advances* **7**, eabi8009 (2021), treat asymmetry in detector response and randomize the basis-state labels to simplify calibrated mitigation. In the present model the unmodified detector has two rates, both estimated from the same passive record.

Wiriya and Kurkoski, [EM algorithm for DMC channel estimation in NAND flash memory](https://nvmw.ucsd.edu/nvmw2020-program/unzip/current3/nvmw2020-final10.pdf) (2020), use an LDPC decoder to aid channel estimation on coded data in a binary asymmetric memory channel. The comparison illustrates the established idea that redundancy can support blind channel estimation. The result here is detector-specific, uses an arbitrary latent distribution on each exact parity support, and identifies the change in efficient information between two local geometries.

## Related research projects

[Coherent-Syndrome-Calibration](https://github.com/GoGoKo699/Coherent-Syndrome-Calibration) learns coherent drift signs using trusted phase biases. [Quantum-Local-Syndrome-Compression](https://github.com/GoGoKo699/Quantum-Local-Syndrome-Compression) reduces the number of ideal reports required to reconstruct a particular sparse syndrome. The task here is to estimate the classical apparatus response from an ensemble of ordinary reported syndromes.

## From four-row calibration to logical inference

The [four-row result](../science/four-row-calibration.md) identifies contrasts by cancelling overlapping cycle products for unbiased inputs. For arbitrary biases it controls input-weighted error by uniqueness of every one-bit repair. These statements use small assignment error and exact parity constraints. They do not follow by inserting a new sparsity parameter into the local Fisher comparison for two cubes.

[Logical Error Calibration Threshold](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/581ced86a4057db6a92f390a2095cca279bfab5d/science/noisy-comparisons.md) uses that guarantee in a separate minimax problem. It owns the dependent-vote correction, the row-sign estimator and the matching shot bounds for the majority event. The erasure comparison there is related to [Polyanskiy, Suresh and Wu](https://proceedings.mlr.press/v65/polyanskiy17a.html), who study estimation of individual string probabilities from lossy or noisy samples.

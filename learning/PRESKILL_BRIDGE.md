# From Preskill’s toric code to syndrome-readout self-calibration

The educational anchor is John Preskill’s [*Quantum Information*, Chapter 7, *Quantum Error Correction*](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf), updated March 2026. Start with §7.18.1. A square face of the two-dimensional toric code carries a check built from the four qubits around its boundary. This project keeps that local check and arranges the faces on a **three-dimensional cubic lattice**. That change makes a new local test possible. The six ideal signs on a cube must multiply to one.

Each shot records one ordinary syndrome extraction. A hidden face bit describes the sign of a commuting check. The detector can misreport either bit value, at rates that can differ. We want to learn both rates from repeated records without knowing the correct answers on individual shots. The [30 milestones](MILESTONES.md) follow this question from the individual checks through the precision and limits of the fit.

## Reading Chapter 7

| Start in Preskill | Carry into the project | Where to apply it |
|---|---|---|
| [§7.1](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=7) | A parity comparison can reveal an error while leaving the encoded information unmeasured. | Separate the ideal syndrome from the detector report in [M02](MILESTONES.md#m02-commuting-outcomes). |
| [§7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=39) | Stabilizer checks and encoded observables have different roles. | Specify what a calibration shot reveals in [M12](MILESTONES.md#m12-the-calibration-experiment). |
| [§7.18.1](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=58) | Put qubits on edges and multiply Pauli $`Z`$ around each square. | Extend to cubes in [M01–M04](MILESTONES.md#m01-data-edges-and-check-faces) and locate the shared face in [M18](MILESTONES.md#m18-two-cube-unique-repair). |
| [§7.5.2](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=23) | Independent physical errors give a product channel. | In [M06](MILESTONES.md#m06-a-conditional-product-model) and [M08](MILESTONES.md#m08-sparse-pre-extraction-faults) separate the assumption on detector reports from the one on physical data faults. |
| [Exercise 7.5](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=87) | Generalized Shor blocks organize physical qubits into groups. | Compare the cube assay with the separate [four-row experiment](../science/four-row-calibration.md) in [M29](MILESTONES.md#m29-place-among-calibration-models). |

## What changes in three dimensions

In the square lattice, an edge borders two faces. On the cubic lattice used here, four faces meet along an edge. A Pauli $`X`$ fault there reverses the sign of each incident face check because $`X`$ and $`Z`$ anticommute on that qubit. On one cube the fault touches two faces. On two cubes sharing a face through that edge, the visible trace has three faces. Count the shared face once.

These are geometric statements about the [project model](../science/model.md). The assumption that independent detectors subsequently corrupt the true signs is a separate part of the experiment. The statistical precision comparison and the fit below use both parts.

## Supplementary probability and statistics

John Watrous’s [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (2018) supplies optional background for the classical calculations. The section numbers use the author’s January 2018 prepublication manuscript.

| What the project needs | Watrous manuscript | How it enters |
|---|---|---|
| A classical label stored after a quantum measurement | [Sections 2.1.1 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), especially Theorem 2.37 | Encode each ideal joint measurement outcome as a bit string with an ordinary probability vector. |
| A tensor product of independent conditional transitions | [Sections 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Factor the conditional report mechanism and control its inverse on a fixed-size patch. |
| Estimation from repeated records | [Section 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), especially Theorem 1.16 | Control the empirical probabilities or bounded scores from independent shots. |
| Local distinguishability of distributions | [Section 5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), especially Definition 5.3 | Expand classical relative entropy to second order, then minimize the resulting quadratic form over nuisance directions as shown below. |

## From measurement operators to classical probabilities

For a cube, each of its six faces has a stabilizer that multiplies Pauli $`Z`$ around the face boundary. The face operators commute. Their product is the identity because each cube edge occurs twice. If $`X_i`$ is zero for eigenvalue $`+1`$ and one for eigenvalue $`-1`$, the product identity requires even parity on the six ideal bits. This is an identity of operators, so it holds for any input to the joint measurement. A data fault can change which even pattern occurs.

Watrous's measurement effects $`\mu(x)`$ are the simultaneous eigenspace projectors here. The state of the classical output register is diagonal, with entries $`p(x)=\mathrm{Tr}(\mu(x)\rho)`$. In the project, $`p`$ is left unknown on its allowed support. The noisy report $`Y`$ has a separate distribution $`q`$.

For face $`i`$, write $`u_i=\Pr(Y_i=1\mid X_i=0)`$, $`v_i=\Pr(Y_i=0\mid X_i=1)`$, and $`d_i=1-u_i-v_i`$. With input columns and output rows, the transition matrix and its action on a patch are

```math
A_i=\begin{pmatrix}1-u_i&v_i\\u_i&1-v_i\end{pmatrix},
\qquad A=\bigotimes_i A_i,
\qquad q=Ap.
```

Tensor factorization applies to the detector distribution conditional on the whole ideal word. The ideal distribution $`p`$ can have correlations, including the exact cube parities. If the detector contrasts are separated from zero, candidate inversion produces $`\widetilde p=B^{-1}q`$. This is arithmetic on probability vectors or empirical frequencies. It can produce signed entries and represents no inverse physical readout operation.

## Why the second parity identifies a detector

Let $`i`$ be the face shared by two adjacent cubes. Choose an edge of that face. An $`X`$ fault on the edge introduces a projected three-face syndrome $`\{i,a,b\}`$, with $`a`$ and $`b`$ on the outside of different cubes. The word $`\{a,b\}`$ is odd in both cubes. Restoring both parities by flipping one reported bit is possible only at $`i`$. The resulting valid word is $`\{i,a,b\}`$.

For a single cube, every face touches the same parity check. A one-bit repair can be assigned to several different detectors and several different hidden patterns. In the full proof the unknown ideal law and the forward error rates absorb the leading reverse-error variation. For two cubes, the shared face has its own pattern of parity violations, leaving a linear response proportional to the probability of the three-face event. This event has probability of order $`\epsilon`$ under sparse pre-extraction edge faults. See the [precision proof](../science/precision.md).

### A worked three-bit restriction

Use bits in order $`(i,a,b)`$, set the other ideal bits to zero, and retain only two ideal words, $`000`$ with probability $`0.95`$ and $`111`$ with probability $`0.05`$. This is a toy distribution on the parity-compatible patterns. Set $`u_i=0.1`$ and $`v_i=0.2`$. Suppose the two outer detectors have already been calibrated with flip probabilities $`0.2`$ in both directions. The population record is

| Reported outer bits | $`q(0,y_a,y_b)`$ | $`q(1,y_a,y_b)`$ |
|---|---:|---:|
| 00 | 0.5476 | 0.0624 |
| 01 | 0.1384 | 0.0216 |
| 10 | 0.1384 | 0.0216 |
| 11 | 0.0406 | 0.0294 |

Invert the two known outer response matrices. The mixed distribution of $`Y_i,X_a,X_b`$ has masses $`(0.855,0.095)`$ at outer word $`00`$, masses $`(0.010,0.040)`$ at outer word $`11`$, and zero at the other two words. Under the exact parities, $`X_i=0`$ at the first word and $`X_i=1`$ at the second. The ratio $`0.095/(0.855+0.095)`$ gives $`u_i=0.1`$, and $`0.010/(0.010+0.040)`$ gives $`v_i=0.2`$. The true masses $`0.95`$ and $`0.05`$ were recovered as the two denominators.

The toy calculation uses known outer responses to show what one update can learn. In the [full estimator](../science/fit.md), the neighboring rates are also unknown. Population ratios are replaced by inverse residuals evaluated at current rates, starting with moments from the ordinary records. The two-parity constraint supplies the update for the common face, and overlapping patches can supply updates for other faces.

## From local distinguishability to a precision comparison

Suppose a normalized observed law varies as $`q+t h`$, where $`\sum_y h_y=0`$ and $`q_y\gt 0`$. Expand the logarithm in Watrous's relative entropy. With natural logarithms the expansion is

```math
D_{\mathrm{KL}}(q\Vert q+t h)
=\frac{t^2}{2}\sum_y\frac{h_y^2}{q_y}+o(t^2).
```

Watrous uses bits, so his relative entropy is this expression divided by $`\ln 2`$. The quadratic form is the Fisher metric for a classical probability vector. When a detector error varies, the observed derivative can also be shifted by locally changing the unknown law and the other detector rates. The efficient information is the squared Fisher length of the target derivative after its best approximation by those nuisance directions.

Inverting the true response maps the nuisance from the hidden law back onto parity-allowed coordinates. The derivative on the forbidden coordinates is therefore a convenient way to see which features of detector error cannot be imitated. In this fixed-size model and for interior detector rates, it gives the same orders as the Fisher metric after profiling. The one-cube reverse direction first appears at order $`\epsilon^2`$ after profiling. The corresponding two-cube direction appears at order $`\epsilon`$. Fisher information squares those orders, giving $`\Theta(\epsilon^4)`$ and $`\Theta(\epsilon^2)`$ per shot. Take the regular local statistical limit at each positive $`\epsilon`$ before comparing small-$`\epsilon`$ laws.

Finite samples have variable frequencies. Use the concentration result in Watrous §1.2.2 for bounded per-shot quantities, then track their amplification through the inverse response and the small rare-event denominator. [Model departures](../science/crosstalk.md) add a separate error that more samples need not remove. The [verification guide](../verification/README.md) documents finite checks of these distinctions.

## The same repair idea on four rows

Preskill’s Exercise 7.5 studies a square generalized Shor code. In the [related experiment](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/main/science/noisy-comparisons.md), the row dimensions and observation rules are specified separately. Write the fault parity of a row as a sign. Multiplying two row signs tells whether the parities agree. Around a triangle each row occurs twice, so the product of all three comparisons must be positive.

On four rows, changing a single comparison violates exactly the two triangles containing that edge. Their common edge identifies the change. In the cube assay only the shared face touches both local constraints. In the six-comparison assay every edge has its own pair of triangles. The [four-row proof](../science/four-row-calibration.md) shows why this distinction controls the average error of a fitted detector even when one input sign is rare. Reversing all row signs leaves the comparisons unchanged, so the logical estimator also needs evidence about the sign of one row.

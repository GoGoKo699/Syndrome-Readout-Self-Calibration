# From Watrous to syndrome-readout self-calibration

Each run records the noisy outcomes of one ordinary syndrome extraction. A hidden face bit describes the eigenvalue of a commuting check. The detector can misreport either bit value, at rates that need not agree. The calibration task is to learn these two rates from the repeated records, using exact parity relations among the underlying face outcomes.

The educational anchor is **John Watrous, *The Theory of Quantum Information*** (Cambridge University Press, 2018). Section numbers below refer to the January 2018 prepublication manuscript linked by the author. The [author's page](https://cs.uwaterloo.ca/~watrous/TQI/) provides the source and the [front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf) locates its sections.

Watrous supplies the framework for a measurement with a classical register, tensor products, empirical frequencies, and relative entropy. The geometry of cubical checks and the calibration argument are built here and in the [scientific account](../science/model.md). Read this bridge alongside the [30 milestones](MILESTONES.md).

## Targeted reading

| What the project needs | Watrous manuscript | How it enters |
|---|---|---|
| A classical label stored after a quantum measurement | [Sections 2.1.1 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), especially Theorem 2.37 | Encode each ideal joint measurement outcome as a bit string with an ordinary probability vector. |
| A tensor product of independent conditional transitions | [Sections 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Factor the conditional report mechanism and control its inverse on a fixed-size patch. |
| Estimation from repeated records | [Section 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), especially Theorem 1.16 | Control the empirical probabilities or bounded scores from independent shots. |
| Local distinguishability of distributions | [Section 5.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), especially Definition 5.3 | Expand classical relative entropy to second order, then minimize the resulting quadratic form over nuisance directions as shown below. |

## From measurement operators to classical probabilities

For a cube, each of its six faces has a stabilizer that multiplies Pauli $`Z`$ around the face boundary. The face operators commute. Their product is the identity because each cube edge occurs twice. If $`X_i`$ is zero for eigenvalue $`+1`$ and one for eigenvalue $`-1`$, the product identity requires even parity on the six ideal bits. This is an identity of operators, so it holds for any input to the joint measurement. A data fault can change which even pattern occurs.

Watrous's measurement effects $`\mu(x)`$ are the simultaneous eigenspace projectors here. The state of the classical output register is diagonal, with entries $`p(x)=\operatorname{Tr}(\mu(x)\rho)`$. In the project, $`p`$ is left unknown on its allowed support. The noisy report $`Y`$ has a separate distribution $`q`$.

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

Suppose a normalized observed law varies as $`q+t h`$, where $`\sum_y h_y=0`$ and $`q_y>0`$. Expand the logarithm in Watrous's relative entropy. With natural logarithms the expansion is

```math
D_{\mathrm{KL}}(q\Vert q+t h)
=\frac{t^2}{2}\sum_y\frac{h_y^2}{q_y}+o(t^2).
```

Watrous uses bits, so his relative entropy is this expression divided by $`\ln 2`$. The quadratic form is the Fisher metric for a classical probability vector. When a detector error varies, the observed derivative can also be shifted by locally changing the unknown law and the other detector rates. The efficient information is the squared Fisher length of the target derivative after its best approximation by those nuisance directions.

Inverting the true response maps the nuisance from the hidden law back onto parity-allowed coordinates. The derivative on the forbidden coordinates is therefore a convenient way to see which features of detector error cannot be imitated. In this fixed-size model and for interior detector rates, it gives the same orders as the Fisher metric after profiling. The one-cube reverse direction first appears at order $`\epsilon^2`$ after profiling. The corresponding two-cube direction appears at order $`\epsilon`$. Fisher information squares those orders, giving $`\Theta(\epsilon^4)`$ and $`\Theta(\epsilon^2)`$ per shot. Take the regular local statistical limit at each positive $`\epsilon`$ before comparing small-$`\epsilon`$ laws.

Finite samples have variable frequencies. Use the concentration result in §1.2.2 for bounded per-shot quantities, then track their amplification through the inverse response and the small rare-event denominator. [Model departures](../science/crosstalk.md) add a separate error that more samples need not remove. The [verification guide](../verification/README.md) documents finite checks of these distinctions.

# Calibrating six comparisons on four rows

Four consecutive rows give six noisy comparisons. The ideal comparisons multiply to one around each triangle. These exact relations let us learn asymmetric detector rates from repeated reports, even though the experiment supplies no reference value for an individual comparison.

This calculation uses a different geometry from the [two adjacent cubes](model.md). On two cubes the shared face has a unique pattern of parity violations. On four rows **every** single comparison error has a unique repair. This stronger property lets us control the effect of detector errors even when some true signs are rare.

## What the detector sees

A shot draws a fresh array of faults from a fixed law. Each row has a sign $`Y_i`$ equal to $`+1`$ for an even number of faults and $`-1`$ for an odd number. Among $`B\ge 7`$ cyclically ordered rows the experiment compares pairs at distances one, two and three. Every pair in a block of four consecutive rows is therefore checked. Each checked pair belongs to at least one such block.

For an edge $`e=\{i,j\}`$ the ideal comparison is $`x_e=Y_i Y_j`$ and the report is $`R_e\in\{+1,-1\}`$. Conditional on the full array, reports are independent and the law of each report depends only on its comparison. Write $`a_e`$ for the flip rate on $`+1`$ and $`b_e`$ for the flip rate on $`-1`$. Both rates are fixed across shots in $`[\rho/2,\rho]`$, with $`\rho\ge 0`$ sufficiently small. In sign order $`(+1,-1)`$, columns give the laws of reports at fixed inputs.

```math
A_e=\begin{pmatrix}
1-a_e & b_e\\
a_e & 1-b_e
\end{pmatrix}
```

The mean report has offset $`m_e=b_e-a_e`$ and contrast $`d_e=1-a_e-b_e`$.

```math
\mathbb E[R_e\mid x_e]=m_e+d_e x_e
```

## Direct calibration when both signs are equally likely

Suppose $`\mathbb E x_e=0`$ for every checked pair. Then $`m_e=\mathbb E R_e`$. For any simple cycle $`C`$, each row sign occurs twice in the product of ideal comparisons. Thus $`\prod_{e\in C}x_e=1`$ on every shot. Center each report before taking the product. Conditional independence given the array gives

```math
\begin{aligned}
c_C&=\mathbb E\prod_{e\in C}(R_e-m_e)\\
   &=\mathbb E\prod_{e\in C}d_e x_e\\
   &=\prod_{e\in C}d_e .
\end{aligned}
```

For example, take triangles $`123`$ and $`124`$. Their common edge $`12`$ appears twice. The other four edges form the cycle $`13241`$. Dividing by its moment cancels their contrasts.

```math
d_{12}=\sqrt{\frac{c_{123}c_{124}}{c_{13241}}}
```

The positive root is forced by $`d_e\ge 1-2\rho\gt 0`$. Relabeling the rows gives each contrast. The two rates follow separately.

```math
a_e=\frac{1-d_e-m_e}{2},
\qquad
b_e=\frac{1-d_e+m_e}{2}
```

All moments here are polynomials in the 64 report probabilities. The denominator is at least $`(1-2\rho)^4`$ and the argument of the square root stays away from zero. A small error $`\eta`$ in total variation therefore produces rate errors of order $`\eta`$. Clip each estimate to the allowed interval and use any admissible fallback if a sample ratio or root is undefined.

## Weighted calibration for arbitrary row signs

When a comparison has nonzero mean, its report mean mixes the offset and the frequency of the two inputs. A constant comparison makes one detector column completely unobservable. For estimating logical failure we can weight each column error by the probability of seeing its input. The following argument gives a uniform bound on this weighted error.

### Fit the allowed six-sign words

Write $`\mathcal C`$ for the set of possible comparison words on the complete graph $`K_4`$. A simultaneous reversal of all four row signs preserves every comparison. Fixing the first sign then lets the three comparisons with that row determine the other signs. There are eight words. Reversing a proper nonempty subset of $`k`$ rows changes precisely the $`k(4-k)`$ edges crossing the subset. Distinct words therefore differ in at least three coordinates. A word one flip away from a valid word has exactly one valid predecessor.

Let $`p`$ be the ideal distribution supported on $`\mathcal C`$ and $`A=\bigotimes_e A_e`$. The report distribution is $`Ap`$. Write $`\mathrm{TV}(v,w)=\|v-w\|_1/2`$. Fit a probability vector $`p'`$ on the eight words and admissible detector matrices $`A'_e`$ by minimizing the total variation between $`A'p'`$ and the empirical histogram, where $`A'=\bigotimes_e A'_e`$. The parameter set is compact and the objective continuous. A finite grid giving additive error $`O(\eta)`$ suffices as well.

If the histogram is within $`\eta`$ of the truth, the true parameters are feasible. The triangle inequality gives $`\|Ap-A'p'\|_1\le 4\eta`$ for an exact minimizer.

### Bound the effect of an incorrect fit

Set $`(A'_e)^{-1}A_e=I+H_e`$ and $`h_e(s)=|H_e(-s,s)|`$. The inverse acts on probability vectors and can have signed entries. Each inverse has bounded induced $`\ell^1`$ norm because its determinant before inversion is $`d'_e\ge 1-2\rho`$. The patch has just six edges. It follows that

```math
\left\|\left(\bigotimes_e(I+H_e)\right)p-p'\right\|_1
=O(\eta).
```

In particular, the sum of the absolute entries outside $`\mathcal C`$ is $`O(\eta)`$. Each column of $`H_e`$ sums to zero. Its norm is $`2h_e(s)`$. Since $`A'_e`$ scales a zero-sum vector by $`d'_e`$, the identity $`A_e-A'_e=A'_e H_e`$ gives

```math
\mathrm{TV}(A_e(\cdot\mid s),A'_e(\cdot\mid s))
=d'_e h_e(s).
```

The two admissible flip rates for a fixed input differ by at most $`\rho/2`$. Hence $`\kappa=\max_{e,s}2h_e(s)\le\rho/(1-2\rho)`$.

Expand the tensor product by the set of factors contributing $`H_e`$. The constant term lies on the code. For a single factor, only its off-diagonal entry reaches a forbidden word. All these destinations are distinct because every one-flip repair is unique. The total absolute contribution outside the code at first order is exactly

```math
D=\sum_{x\in\mathcal C}p(x)\sum_e h_e(x_e).
```

To bound the remaining terms, mark one changed edge $`e`$. For a fixed word this costs $`2h_e(x_e)`$ in column norm. At least one of the other five factors must also change. Summing over those nonempty subsets costs at most $`(1+\kappa)^5-1`$. Summing over marked edges overcounts higher orders, giving an upper bound on their full norm of

```math
2D\big[(1+\kappa)^5-1\big]=O(\rho D).
```

Consequently $`D\le O(\eta)+O(\rho D)`$. For sufficiently small $`\rho`$ the last term is at most $`D/2`$. With $`p_e(s)=\Pr(x_e=s)`$, this proves

```math
\sum_{e,s}p_e(s)
\mathrm{TV}\big(A_e(\cdot\mid s),A'_e(\cdot\mid s)\big)
\le D=O(\eta).
```

An unused column receives weight zero. An exact population fit identifies every column with positive weight.

## From local fits to a logical probability

Estimate each of the 64 histogram cells on all $`B`$ overlapping blocks from the same independent shots. Hoeffding's inequality for cell indicators and a union bound give simultaneous total variation error at most $`\eta`$ with probability at least $`11/12`$ using $`O(\eta^{-2}\log B)`$ shots. Overlap within a shot requires no independence between blocks.

Keep one fitted channel per edge. On a fresh array compare the real reports with hypothetical reports from the fitted channels. Couple each pair of reports to disagree with probability equal to its column error. Averaging over the array and summing over the $`3B`$ edges bounds the probability of any disagreement by $`O(B\eta)`$. If the reports agree, the same random choices and the same array give identical adaptive site queries and answers.

For example, use the fitted parameters to independently randomize each report into a sign with conditional mean

```math
(1-4\rho)\frac{R_e-m'_e}{d'_e}.
```

Its magnitude is at most one since $`|m'_e|\le\rho/2`$ and $`d'_e\ge1-2\rho`$. Under the fitted channels the resulting signs have independent symmetric flip probability $`2\rho`$. The same randomization preserves the preceding coupling bound under the real channels. A score bounded in magnitude by $`M`$ therefore changes in expectation by at most $`O(MB\eta)`$. Choosing $`\eta=c/(BM)`$ for a small constant $`c`$ keeps this contribution small.

The [logical-error analysis](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/main/science/noisy-comparisons.md) uses this bound to estimate $`\Pr(\sum_iY_i\lt0)`$. The comparisons alone are unchanged by reversing every row. Actual fault labels from the first row supply the missing orientation. For rows of $`u^2`$ sites, at most $`6u`$ such labels per shot, and the least odd $`B\ge e^{5u}`$, that analysis assumes every specified set of $`k`$ sites is simultaneously faulty with probability at most $`u^{-k}`$. It gives the same minimax shot order with known or fitted rates for additive error $`1/8`$ and success probability at least $`2/3`$.

```math
\log N=\Theta(u\log u+B\rho^3)
```

This conclusion uses the logical estimator and lower bounds in the linked analysis. The four-row fit supplies the calibration step. The [cube precision laws](precision.md) concern a separate experiment with interior detector rates and a sparse physical fault model.

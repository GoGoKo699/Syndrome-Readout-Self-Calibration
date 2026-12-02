# Local Fisher information for asymmetric syndrome readout

## Model and statement

Consider the three-dimensional cubic toric code with qubits on edges and $Z$ checks on faces. Write $X_f=1$ for a negative true face check and $Y_f=1$ for a negative recorded check. Every cube has an even number of negative true face checks. Use a periodic cubic lattice of side at least four, so the two cubes incident to a face form an eleven-face patch. Let $C$ be the set of binary words obeying the cube parities of the patch under consideration, and $F$ its complement. The patch is either one six-face cube or two incident cubes.

Given the true syndrome on a shot, the detectors act independently. The probabilities $u_j=\Pr(Y_j=1\mid X_j=0)$ and $v_j=\Pr(Y_j=0\mid X_j=1)$ are respectively the forward and reverse assignment errors of face $j$. Its channel and contrast are

```math
A_j=\begin{pmatrix}1-u_j&v_j\\ u_j&1-v_j\end{pmatrix},
\qquad d_j=1-u_j-v_j .
```

All $u_j,v_j,d_j$ stay fixed in the interior and bounded below by positive constants. Each one-round patch record has law $q=Ap$, with $A=\bigotimes_j A_j$. The statistical model treats every probability law $p$ on $C$ as a possible parameter.

The operating points $p(\epsilon)$ are the patch marginals produced by independent pre-extraction edge $X$ faults at probabilities $\epsilon w_e$ on an initially trivial syndrome. The weights $w_e$ are positive, fixed, and bounded. A set of faulty edges produces the bitwise sum, modulo two, of the associated face-check patterns. Only finitely many edges intersect either fixed patch. We consider independent shots with one extraction round per shot.

### Precision theorem

For every face $i$ of one cube, the per-shot efficient Fisher information for $v_i$, profiling over $p$ and every other detector parameter, satisfies

```math
\mathcal I_{v_i}^{\mathrm{one}}(\epsilon)=\Theta(\epsilon^4).
```

For the shared face $i$ of its two incident cubes, the per-shot efficient Fisher informations, with all other parameters profiled in each case, satisfy

```math
\mathcal I_{u_i}^{\mathrm{two}}(\epsilon)=\Theta(1),
\qquad
\mathcal I_{v_i}^{\mathrm{two}}(\epsilon)=\Theta(\epsilon^2).
```

The adjacent-cube bounds also hold jointly. For a target detector displacement $(\delta_u,\delta_v)$ in $(u_i,v_i)$, after profiling the other parameters the Fisher quadratic form is bounded above and below by positive constants times $\delta_u^2+\epsilon^2\delta_v^2$. Constants can depend on the detector rates and edge weights. Both experiments use the same type of ordinary syndrome shot. The comparison uses six or eleven recorded bits from each shot.

## Profiling out the true syndrome law

First, $p(\epsilon)$ is strictly positive on $C$ at each sufficiently small $\epsilon>0$. On one cube, a fault on any boundary edge flips precisely its two incident faces. The resulting two-face patterns form the edges of the connected octahedral graph on the six faces, so their binary span is the even-weight space. On two cubes, pairs of outer faces meeting along edges off the shared face span even weight separately on the two groups of five outer faces. Each group has a connected adjacency graph because its face opposite the shared face meets all four side faces. An edge of the shared face adds a pattern on that face and one side face from each cube. The resulting span equals $C$, since every word of $C$ with the shared bit set can subtract this pattern to leave even words on each outer group. Any prescribed subset of the finitely many relevant faults has positive probability. Thus the nuisance tangent for the latent law consists of all signed centered vectors supported on $C$.

For a probability derivative $As$, the Fisher norm is

```math
\|s\|_{A,q}^2=\sum_y\frac{(As)_y^2}{q_y}.
```

This is uniformly equivalent to the squared Euclidean norm of $s$ as $\epsilon\to0$. The fixed tensor channel $A$ is invertible and every entry is positive. In particular $q_y\ge \min_x A_{yx}>0$.

Let $P_F$ restrict a vector to the forbidden words. For any centered $s$, the squared Fisher distance to the nuisance tangent for $p$ is bounded above and below by constants times $`\|P_Fs\|_2^2`$. The lower bound follows because that tangent vanishes on $F$. For the upper bound, change the allowed part by the centered nuisance vector

```math
-s|_C-\left(\sum_{z\in F}s_z\right)p .
```

Only $P_Fs$ and its total mass times $p$ remain. Their joint Euclidean norm is bounded by a fixed multiple of $`\|P_Fs\|_2`$ since the patch size is fixed and $`\|p\|_2\le1`$. These bounds hold for arbitrary coefficients on the detector displacements, so profiling over the other detector rates preserves the equivalence.

For clarity, use $z+j$ or $z-j$ to add or delete face $j$ in the subset denoted by $z$. Direct differentiation gives $A_j^{-1}(\partial_{u_j}A_j)|0\rangle=(|1\rangle-|0\rangle)/d_j$ and $A_j^{-1}(\partial_{v_j}A_j)|1\rangle=(|0\rangle-|1\rangle)/d_j$, with the unused column zero in each case. A single bit change violates at least one parity, so the forbidden parts of the two latent probability derivatives are $U_j/d_j$ and $V_j/d_j$, where

```math
U_j(z)=\mathbf 1_{\{j\in z\}}p(z-j),\qquad
V_j(z)=\mathbf 1_{\{j\notin z\}}p(z+j),\quad z\in F .
```

Here $p$ is zero on forbidden words. Thus, for example, the efficient information for $v_i$ is uniformly equivalent to the squared Euclidean distance of $V_i/d_i$ to the span of the $U_j/d_j$ and the $V_j/d_j$ with $j\ne i$. This reduction profiles the actual observed likelihood and permits nuisance coefficients that grow as $\epsilon$ tends to zero.

## One cube

Write $p_z=p(z)$, and let $w_{jk}$ denote the weight of the edge shared by adjacent faces $j,k$, with $w_{jk}=0$ for opposite faces. All nonzero projected single-edge patterns have weight two. To first order $p_\varnothing=1+O(\epsilon)$ and $`p_{\{j,k\}}=\epsilon w_{jk}+O(\epsilon^2)`$. For a four-face word $W$,

```math
p_W=\epsilon^2
\sum_{\{\{a,b\},\{c,d\}\}\,\text{partition of }W}
w_{ab}w_{cd}+O(\epsilon^3).
```

This is a sum over unordered pairings. Two fault patterns can cover four distinct faces only if their two-face supports are disjoint. The six-face word has probability $O(\epsilon^3)$.

The six weight-one rows of the forward columns form $p_\varnothing I$. Eliminate the weight-one rows from every reverse column by defining

```math
R_i=V_i-\sum_{t\ne i}\frac{p_{\{i,t\}}}{p_\varnothing}U_t .
```

For a weight-three word $`z=\{i,j,k\}`$ containing $i$, the entry of this column is

```math
R_i(z)=-\frac{2p_{\{i,j\}}p_{\{i,k\}}}{p_\varnothing}.
```

For a weight-three word $z$ omitting $i$, its entry is

```math
R_i(z)=p_{z+i}
-\frac{1}{p_\varnothing}\sum_{t\in z}p_{z-t}p_{\{i,t\}}
=O(\epsilon^3).
```

The last equality follows because the three products in the sum account for all pairings of $z+i$ to order $\epsilon^2$, once each. On weight-five rows, the direct reverse contribution is at most $O(\epsilon^3)$. Each subtracted term is also $O(\epsilon^3)$, since its factors use a two-face and a four-face probability. Therefore $`\|R_i\|_2=O(\epsilon^2)`$. Taking the forward displacement in the definition of $R_i$ gives the required efficient-information upper bound.

For a lower bound that profiles the other reverse rates as well, choose for each $i$ a weight-three row $`z_i=\{i,j,k\}`$ where $j,k$ are opposite faces on an axis different from that of $i$. These six rows are distinct because the opposite pair is the unique opposite pair in each chosen triple. At its designated row, $R_i(z_i)/\epsilon^2\to -2w_{ij}w_{ik}\ne0$. In either column indexed by the opposite pair, a required adjacent-pair weight vanishes. Every column indexed outside that triple contributes $O(\epsilon^3)$ by the four-face pairing identity. Thus the six selected rows of the rescaled reverse matrix converge to a nonsingular diagonal matrix.

To rule out a further cancellation using large forward nuisance coefficients, define a row operator $L$ on forbidden vectors $s$ by

```math
(Ls)(z)=s(z)-\sum_t\frac{U_t(z)}{p_\varnothing}s(\{t\}),
\qquad |z|\ge3 .
```

Its operator norm remains bounded at small $\epsilon$. It annihilates all $U_t$ and maps $V_i$ to the higher-weight part of $R_i$. On the selected rows the rescaled matrix has smallest singular value bounded below. It follows that, for all coefficients $\alpha,\beta$,

```math
\left\|\sum_j \alpha_j U_j + \sum_j \beta_j V_j\right\|_2
\ \ge\ c\,\epsilon^2 \|\beta\|_2
```

for a fixed $c>0$. To compute the efficient information for $v_i$, fix $\beta_i=1/d_i$, let the other coefficients vary, and apply the profiling equivalence. This proves the lower bound for every target face individually.

## Two incident cubes

Let $i$ be the shared face, and let $a,b$ be the side faces of the two cubes that meet one chosen edge of $i$. Let $`\pi=\{i,a,b\}`$. This is a projected single-edge fault pattern, so $p_\pi=\epsilon w_e+O(\epsilon^2)$ with $w_e>0$. The words $`\{i\}`$ and $`\{a,b\}`$ each violate both cube parities. Among the eleven face bits, only $i$ changes both parity checks at once. It is thus the only bit that can repair either of these words in one change.

The row $`\{i\}`$ has entry $p_\varnothing$ in $U_i$ and zero in every other column. The row $`\{a,b\}`$ has entry $p_\pi$ in $V_i$ and zero in every other column. These two rows alone lower-bound the profiled Fisher quadratic form for target displacement $(\delta_u,\delta_v)$ by a fixed multiple of $\delta_u^2+\epsilon^2\delta_v^2$, with the detector contrast absorbed into the constants.

For the upper bound, take no nuisance detector displacement. The forward column has bounded norm. The reverse column has norm $O(\epsilon)$ since the total probability of any true activation at $i$ is $O(\epsilon)$. This plus the profiling equivalence gives the matching joint upper bound and the two scalar information laws.

## Comparators and order of limits

The one-cube reverse loss concerns joint assignment calibration from an unknown syndrome law. If the entire latent law is supplied, the one-cube reverse information is $\Theta(\epsilon^2)$ even when the other detector rates are unknown. To see this, use the full probability derivatives in latent coordinates before restricting to forbidden words. The forward columns at $\epsilon=0$ are differences of the weight-one and empty-word coordinate vectors. The reverse columns divided by $\epsilon$ have finite limits. On a weight-two row $`\{j,k\}`$ for adjacent faces, their linear combination with contrast-scaled coefficients $\beta_j$ has limit $-w_{jk}(\beta_j+\beta_k)$. This weighted signless incidence map has full column rank: the sum of the two coefficients at each adjacent pair must vanish, and connectivity and a triangle force all coefficients to vanish. The limiting forward columns have no weight-two component and are linearly independent. The full matrix with rescaled reverse columns therefore has smallest singular value bounded away from zero at small $\epsilon$, which gives the claimed lower bound. The direct reverse derivative gives the upper bound. With only the target reverse rate unknown, one adjacent weight-one repair already gives the same order even with an unknown latent law.

At each fixed sufficiently small $\epsilon>0$, the local experiment is regular. In the one-cube model the eliminated reverse columns and the forward weight-one block have full column rank. In the two-cube model, any cancellation of a detector displacement by a latent tangent would also cancel each constituent cube marginal. Their full rank forces the detector displacement to vanish. In either experiment invertibility of $A$ then forces the latent displacement to vanish as well.

Take the usual local many-shot limit at each such $\epsilon$, then consider $\epsilon\to0$. With $M$ iid shots, efficient asymptotic variance for the reverse rate scales as $\Theta(1/(M\epsilon^4))$ for one cube and $\Theta(1/(M\epsilon^2))$ for the incident pair. This is a local information comparison for the stated nuisance model. A finite-shot guarantee in a joint limit requires control of the estimator's neighborhood and is a separate statement. At $\epsilon=0$ the reverse rates are absent from the observed law.

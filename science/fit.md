# Fitting the readout rates from one syndrome round per shot

Let $`X`$ be the ideal face syndrome and $`Y`$ the recorded bits. For each face $`i`$, write $`u_i=P(Y_i=1\mid X_i=0)`$, $`v_i=P(Y_i=0\mid X_i=1)`$ and $`d_i=1-u_i-v_i`$. The readout channels act independently conditional on $`X`$. Their matrices, with outputs indexing the rows, are

```math
T_i=\begin{pmatrix}1-u_i&v_i\\ u_i&1-v_i\end{pmatrix}.
```

The detector rates stay fixed across the shots and lie in the interior of the region $`d_i\ge d_0>0`$. Each shot measures the usual face checks once. The fit uses empirical histograms of the eleven faces in each pair of cubes incident on a target face.

## Patterns and initialization

On the dual cubic lattice, let $`i`$ be the edge joining the centers of the two cubes. Choose one elementary square through $`i`$. Its trace on the patch is $``\pi_i=\{i,a,b\}``$, with one outer face $`a`$ and $`b`$ on either side. Use $`0`$ for the empty pattern and $``z_{i,0}=\{i\}``$, $``z_{i,1}=\{a,b\}``$ for the two forbidden patterns. Both forbidden patterns have odd parity in both cubes. The only single-face flip that restores both parities is $`i`$, which gives $`0`$ and $`\pi_i`$, respectively.

Consider data faults that flip independent elementary dual squares with probabilities $`\epsilon`$ times weights bounded above and below by positive constants. The latent law $`p_i`$ on the patch has

```math
p_i(0)=1-O(\epsilon),\qquad p_i(\pi_i)=\Theta(\epsilon).
```

The fit enforces parity without specifying the latent probabilities. The square-fault model supplies the sparse operating points and a way to initialize the fit. In that model, a single square that includes both $`a`$ and $`b`$ also includes $`i`$. Hence the covariance of $`X_a,X_b`$ and the third centered moment of $`X_i,X_a,X_b`$ agree to first order in $`\epsilon`$. Their common first-order coefficient is positive. Conditional independence and the affine conditional means $`E[Y_j\mid X_j]=u_j+d_jX_j`$ give

```math
E[Y_i]=u_i+O(\epsilon),\qquad
\frac{E[(Y_i-EY_i)(Y_a-EY_a)(Y_b-EY_b)]}
     {\operatorname{Cov}(Y_a,Y_b)}
=d_i+O(\epsilon).
```

Use empirical versions of these formulas to initialize $`u_i`$ and $`d_i`$, then initialize $`v_i=1-d_i-u_i`$. If $`\widehat q_i`$ is within total variation $`\eta`$ of the population histogram $`q_i`$ on every patch, the resulting errors are $`O(\epsilon+\eta)`$ for $`u`$ and $`O(\epsilon+\eta/\epsilon)`$ for $`v`$, uniformly in the number of faces. The covariance denominator is bounded below by a constant times $`\epsilon`$ when $`\eta/\epsilon`$ and $`\epsilon`$ are sufficiently small.

## Inverse-parity iteration

For candidate rates indexed by $`\theta`$, form the signed patch histogram

```math
\widetilde p_i^\theta=\bigotimes_{j\text{ in patch }i}T_j(\theta)^{-1}\widehat q_i.
```

At the population truth, the inferred masses of $`z_{i,0}`$ and $`z_{i,1}`$ vanish. From the same candidate rates in every patch, compute the simultaneous updates

```math
\begin{aligned}
u_i^+&=u_i+d_i\,\frac{\widetilde p_i^\theta(z_{i,0})}{\widetilde p_i^\theta(0)},\\
v_i^+&=v_i+d_i\,\frac{\widetilde p_i^\theta(z_{i,1})}{\widetilde p_i^\theta(\pi_i)}.
\end{aligned}
```

Run one forward-only pass before updating both rates together. Each pass uses local tensor transforms on eleven-bit histograms. The updates depend only on recorded histograms and candidate rates. The convergence claim concerns the small-error regime in which the covariance and inverse-histogram denominators above are positive.

## Local convergence and shot count

Write $`\Delta u=u-u_*`$, $`\Delta v=v-v_*`$ for errors relative to the true rates and set $`W=\max(\|\Delta u\|_\infty/\epsilon,\|\Delta v\|_\infty)`$. In one coordinate, the exact change of inverse model has off-diagonal entries

```math
[T_j(\theta)^{-1}T_j(\theta_*)]_{1,0}=-\Delta u_j/d_j,\qquad
[T_j(\theta)^{-1}T_j(\theta_*)]_{0,1}=-\Delta v_j/d_j.
```

Its two diagonal entries are one minus the corresponding off-diagonal entry. For $`W`$ sufficiently small, expanding the product over the patch gives

```math
\begin{aligned}
\widetilde p_i^\theta(z_{i,0})&=-p_i(0)\Delta u_i/d_i+O(\epsilon W^2+\eta),\\
\widetilde p_i^\theta(z_{i,1})&=-p_i(\pi_i)\Delta v_i/d_i+O(\epsilon W^2+\eta),\\
\widetilde p_i^\theta(0)&=p_i(0)+O(\epsilon W+\eta),\\
\widetilde p_i^\theta(\pi_i)&=p_i(\pi_i)+O(\epsilon W+\eta).
\end{aligned}
```

For the first two lines, the unique one-bit predecessors give the linear terms. Any other nonempty true pattern differs from the forbidden pattern in at least two positions and these patterns have total mass $`O(\epsilon)`$. The empty pattern contributes to $`z_{i,1}`$ through two forward flips of size $`O(\epsilon W)`$. For the last two lines, the contribution from the empty pattern changes through forward factors of size $`O(\epsilon W)`$. The nonempty patterns again have total mass $`O(\epsilon)`$. The bounded patch size and detector contrasts bound every constant in these expansions independently of the size of the lattice.

Substitution gives $`W^+\le C(W^2+\eta/\epsilon)`$ with $`\widetilde p_i^\theta(0)`$ of order one and $`\widetilde p_i^\theta(\pi_i)`$ of order $`\epsilon`$. To place the initializer within this weighted neighborhood, use the forward-only pass. For an unweighted rate error $`M=\max(\|\Delta u\|_\infty,\|\Delta v\|_\infty)`$, near the truth the forward update leaves error $`O(\|\Delta u\|_\infty^2+\epsilon M^2+\eta)`$. This follows from the same unique predecessor expansion, with the empty-pattern term depending on forward rates only. It makes the initial weighted error small when $`\epsilon`$ and $`\eta/\epsilon`$ are small. Differentiating the same finite products and quotients in the scaled coordinates bounds the derivative of the update map by $`O(W+\eta/\epsilon)`$ in the maximum norm. Each row involves only the rates on its own patch. The update is a contraction on a fixed sufficiently small scaled ball when $`\eta/\epsilon`$ is small. The rate errors at the fitted fixed point are $`O(\eta)`$ for forward rates and $`O(\eta/\epsilon)`$ for reverse rates. The convergence and identification statement is local to this sparse regime.

For $`n`$ detector faces and $`m`$ independent shots, a bounded-outcome concentration bound and a union bound over the constant-size patch histograms give $`\eta=O(\sqrt{\log(n/\alpha)/m})`$ at confidence $`1-\alpha`$. The same shots can enter overlapping histograms. In particular, $`O(\epsilon^{-2}\delta^{-2}\log(n/\alpha))`$ shots suffice for simultaneous error $`\delta`$ at all detector faces when the sparsity and local-precision conditions hold. With a fixed patch size, forming the histograms costs $`O(nm)`$ and every fitting pass costs $`O(n)`$. Constants depend on the detector contrasts and the local fault-weight bounds. The [verifiers](../verification/README.md) use simulated rates and explicit cubic geometry.

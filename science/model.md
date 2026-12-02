# Syndrome and detector model

## Ideal extraction

Use a cubic toric lattice of side at least four with periodic boundaries. There is a qubit on each primal edge. The $Z$ check on a square face $f$ is the product of Pauli $Z$ on its four boundary edges. The product of the six face checks of a cube is the identity, since each edge of the cube occurs twice. All face checks commute. Encode a minus sign in the outcome as a bit $X_f=1$. Each true syndrome has even parity around every cube.

A face check can be measured with a meter initialized in $\lvert0\rangle$, four CNOTs controlled by its incident data qubits, and computational-basis readout of the meter. All the face checks can be scheduled with bounded local gates per lattice site. The noise-free extraction produces one bit per face. Neither the method nor the ordinary syndrome measurement needs to read a logical observable. On a general pre-extraction state, ideal extraction still gives a distribution supported on the exact cube parities.

## Assignment channels and supplied observations

For face $i$ define $u_i=\Pr(Y_i=1\mid X_i=0)$, $v_i=\Pr(Y_i=0\mid X_i=1)$ and contrast $d_i=1-u_i-v_i$. Conditional on the ideal syndrome, the detectors act independently. The response at a face, with columns indexed by the true bit, is

```math
A_i=\begin{pmatrix}1-u_i&v_i\\u_i&1-v_i\end{pmatrix}.
```

Work with both assignment error rates bounded away from zero and with positive contrasts bounded away from zero. The detector rates are stable between independent shots. For any fixed patch the recorded probability vector is $q=A p$, where $A=\bigotimes_i A_i$ and $p$ is the unknown distribution of true patch syndromes. The calibration targets the rates of the reports, with the unknown $p$ as a nuisance distribution on the set of allowed parities. No individual true bit is supplied as training data.

## Sparse fault operating points

The precision comparison evaluates the experiment on independent pre-extraction $X$ faults on primal edges, starting with an ideal state of trivial syndrome. Each edge fault has probability $\epsilon\lambda_e$, with positive $\lambda_e$ bounded above and below, uniformly over the lattice. A fault toggles the four surrounding face checks. In the dual lattice it produces a square of toggled edges. Take the symmetric difference of all fault traces to obtain the full syndrome.

On one cube an incident edge fault toggles a pair of perpendicular faces. The twelve such pairs form a connected octahedral graph on the six face labels. For the union of two adjacent cubes, the eleven face bits satisfy two parities. Each side's five outer faces have a connected graph of allowed pair faults that avoid the shared face. A fault along the shared face adds a three-face trace on the union. The two graphs span the even patterns on the outer face sets, and the three-face trace toggles the shared face. All patterns satisfying the corresponding patch constraints therefore have positive probability at any fixed small positive $\epsilon$.

The fault model sets the operating points and supplies the sparse geometry used by the estimator. At any such point, the statistical model still allows local nuisance variation of every probability on the patch's parity support. In particular the [information comparison](precision.md) neither fits edge rates nor assumes they are known. The fitted readout rates are local effective assignment probabilities under the stated detector model.

## Shared-face geometry

Let $i$ be the shared face, and choose one of its four edges. Let $a$ and $b$ be the outer faces containing that edge, on opposite sides of $i$. Write patterns as sets of faces with bit one. The fault along this edge has local trace $`\pi=\{i,a,b\}`$ and is the only individual edge fault that hits both $a$ and $b$. The empty pattern has mass $1-O(\epsilon)$ and the trace $\pi$ has mass $\Theta(\epsilon)$.

| Forbidden pattern | Violated cube checks | Unique one-bit repair | Sensitive to |
| --- | --- | --- | --- |
| $`\{i\}`$ | Both incident cubes | $\varnothing$ | $u_i$ |
| $`\{a,b\}`$ | Both incident cubes | $`\{i,a,b\}`$ | $v_i$ |

The other ten faces are incident to only one check within the patch. This geometric distinction is the basis of both the [statistical comparison](precision.md) and the [fit](fit.md). The two-cube assay applies at each face in parallel using the same full syndrome records. Spatial independence between the resulting estimates is unnecessary.

## Physical boundary

The ideal extraction followed by independent classical assignment models terminal readout. Faults during the CNOT schedule may produce a record that no single pre-extraction error could produce under ideal extraction. Cross-talk can also correlate reports conditional on the true syndrome. The [robustness analysis](crosstalk.md) gives an exact confounding example and a local stability bound for these departures.

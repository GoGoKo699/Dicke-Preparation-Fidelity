# The last rounds on a line

[Definitions](README.md) · [Sublinear-depth asymptotics](strips.md)

Suppose $`p=k/n`$ lies in $`[\epsilon,1-\epsilon]`$. Constants on this page may depend on $`\epsilon`$. Write $`g=\max(0,n-2d)`$. We prove upper and lower bounds of order $`(1+g)^{-1/2}`$ on the optimal squared fidelity.

## An endpoint experiment

For the upper bound it suffices to treat large $`g`$. Take $`m=\lfloor g/4\rfloor`$ consecutive spins at either end. The two endpoint blocks have disjoint backward cones. Any prepared state gives independent measurement records on these two blocks after fixing the initial common coins.

Let $`\sigma`$ denote the reduced **target** on those blocks. With $`u_\theta`$ and $`\mu`$ as on the [strip page](strips.md), one has the positive-operator inequality

```math
\sigma \le C \int
(|u_\theta\rangle\langle u_\theta|)^{\otimes 2m}\,d\mu .
```

Indeed both operators are diagonal on the Dicke vectors of the combined blocks, and zero on their orthogonal complement. At weight $`j`$ the ratio of the hypergeometric and binomial probabilities is

```math
\frac{\Pr(\mathrm{Bin}(n-2m,p)=k-j)}
{\Pr(\mathrm{Bin}(n,p)=k)} .
```

The denominator is at least a constant times $`1/\sqrt n`$, and the numerator at most a constant times $`1/\sqrt{n-2m}`$. Since $`2m\le n/2`$, the claimed constant is uniform. This domination is sufficient even when the two states are far apart in trace distance.

On each block measure Pauli X on half the sites and Pauli Y on the remainder. Use the angle of the vector of sample means, choosing any angle for a zero vector. Divide the circle into $`K=\lfloor\sqrt m\rfloor`$ equal bins. The conditional mean vector for a spin product has length $`2\sqrt{p(1-p)}`$ bounded below and angle $`\theta`$. An angular error of at least $`u\in[0,\pi]`$ requires Euclidean error at least a constant times $`u`$ by the chord bound, including estimates in the opposite half-plane. The independent bounded sample means therefore give a tail at most $`C e^{-c m u^2}`$ by Hoeffding's inequality.

Let $`\ell`$ be the bin of the true phase and let $`d_K`$ denote circular bin distance. Reporting bin $`i`$ requires angular error at least $`2\pi(d_K(i,\ell)-1)_+/K`$. Adjusting constants, its probability is at most $`C e^{-c d_K(i,\ell)^2}`$. The two reports are independent conditional on phase in the dominating mixture. Integrate and use the operator inequality to bound the target distribution by

```math
P_{ij}\le\frac C K\sum_\ell
 e^{-c[d_K(i,\ell)^2+d_K(j,\ell)^2]}
\le\frac{C'}K e^{-c' d_K(i,j)^2}.
```

For the second bound use half the exponent for the triangle inequality and sum the rest using the convergent Gaussian series.

## The fidelity test

Take the entrywise square root matrix $`B_{ij}=\sqrt{P_{ij}}`$. Every row and column sum is $`O(K^{-1/2})`$, hence its spectral norm is of this order or smaller. For any product distribution $`a_i b_j`$ the classical root fidelity is $`(\sqrt a)^{\mathsf T}B\sqrt b`$, at most that norm. Measuring can only increase fidelity, so the original squared overlap is $`O(1/K)`$. The endpoint experiment is a proof device. It need not be implemented by the preparing circuit.

## Preparing two neighboring blocks

The independent-spin construction suffices when $`d\lt n/4`$. For $`d\ge\lfloor n/2\rfloor`$, prepare the entire target at a central site and route each output to its site in parallel. Messages assemble every qubit traveling in the same direction into a single register and release qubits at their destinations.

In the remaining range take adjacent blocks of sizes $`a=2d+1`$ and $`b=n-a`$. Each has radius at most $`d`$. Give the second block a weight $`j`$ maximizing

```math
\frac{\binom bj\binom a{k-j}}{\binom nk}.
```

Prepare those two Dicke states independently, each at its center, and route as before. The displayed probability equals the squared target overlap by the decomposition across the cut. The hypergeometric variance is at most $`b/4`$ for $`b\ge1`$. Chebyshev places at least three quarters of its mass within $`\sqrt b`$ of the mean, so the largest atom is at least a constant times $`1/\sqrt{1+b}`$. Here $`b=g-1`$. This proves the lower bound.

For example, a split into eight and four sites with six excitations has maximum squared overlap $`5/11`$ at two excitations in the smaller block. It illustrates the weight allocation without presupposing that this particular split is optimal at a given round budget.

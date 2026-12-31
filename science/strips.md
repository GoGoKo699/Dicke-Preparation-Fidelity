# Why the product constant survives

[Definitions](README.md) · [Crossover on the line](chain.md)

Interchanging zero and one reduces the problem to $`k\le n/2`$. The vacuum case is exact. We separate a diverging minority count from a fixed positive one.

## A phase integral turns independence into a bound

Suppose $`k\to\infty`$. Choose an even number $`m\to\infty`$ of identical strips perpendicular to the long side. Leave $`2d`$ unobserved layers between consecutive strips and use equal integer widths, discarding any remainder. Take $`m`$ so slowly growing that $`m(d+1)=o(L)`$ and $`m=o(k)`$. Their individual volume $`b`$ satisfies $`mb/n\to1`$, and $`v=bp(1-p)\to\infty`$.

Write $`u_\theta=\sqrt{1-p}|0\rangle+e^{i\theta}\sqrt p |1\rangle`$ and integrate on the circle with probability measure $`d\mu=d\theta/(2\pi)`$. Extracting the coefficient of weight $`k`$ gives

```math
\sqrt{P_{n,k}}|D_n^k\rangle
=\int e^{-ik\theta}u_\theta^{\otimes n}\,d\mu .
```

Apply $`\sqrt{\rho}`$ and take norms. At any phase the projection onto the full spin product is dominated by the projection on just the chosen strips tensored with the identity elsewhere. Their joint state is a product with the shared coins fixed. Setting $`h_j(\theta)=\langle u_\theta^{\otimes b}|\rho_j|u_\theta^{\otimes b}\rangle`$, triangle inequality and Hölder give

```math
\sqrt{P_{n,k} F_\rho}
\le\int\prod_{j=1}^m h_j^{1/2}\,d\mu
\le\prod_{j=1}^m
\left(\int h_j^{m/2}\,d\mu\right)^{1/m}.
```

Here $`F_\rho`$ denotes the achieved fidelity. The point is that an individual strip may contain arbitrary entanglement. No product assumption within a strip is needed.

## A uniform estimate on one strip

For every density operator on a strip, as both $`v,m\to\infty`$,

```math
\int h^{m/2}\,d\mu\le\frac{1+o(1)}{\sqrt{2\pi m v}} .
```

We give the details because a bound on the first moment alone would miss the leading constant.

**First moment.** Integrating the projectors removes all cross terms of unequal weight. The nonzero eigenvalues are the binomial probabilities for $`b`$ trials at parameter $`p`$. Their maximum is $`O(v^{-1/2})`$, by the ratio of successive terms and Stirling's formula. Thus the same bound holds for the integral of $`h`$. If its maximum does not exceed $`1-m^{-1/2}`$, pulling out all but one power makes the integral $`o((mv)^{-1/2})`$.

**A tall peak fixes its curvature.** Otherwise shift a maximizing angle to zero, absorbing the rotation into the state. Its trace norm distance to the coherent projector at zero is at most $`2m^{-1/4}`$ by the pure-state trace-distance bound. Use the coordinate $`x=\theta\sqrt v`$. The coherent comparison profile is

```math
h_0(x)=\left(1-4p(1-p)\sin^2\frac{x}{2\sqrt v}\right)^b .
```

In this paragraph $`h`$ also uses the rescaled coordinate. The state vector of the orbit, with its mean phase removed, has first derivative of norm one and second derivative of squared norm

```math
\frac{\mathbb E(N-bp)^4}{v^2}
=3+\frac{1-6p(1-p)}{v},\qquad N\sim\mathrm{Bin}(b,p).
```

The identity follows by expanding the fourth power of a sum of centered independent Bernoulli variables. Thus the second derivative of the moving projector has uniformly bounded operator norm, by differentiating its outer product twice. The trace norm estimate implies $`h''=h_0''+O(m^{-1/4})`$ uniformly. Also $`h_0''(0)=-2`$. To see uniformity nearby, write $`h_0`$ as the characteristic function of $`(N-N')/\sqrt v`$ with an independent copy. Its fourth moment is bounded, and $`1-\cos z\le z^2/2`$ gives $`h_0''(x)=-2+O(x^2)`$.

**Integrate the peak.** Use radius $`r=m^{-1/16}`$. Since $`h'(0)=0`$ and $`h(0)\le1`$, on that neighborhood

```math
h(x)\le 1-(1-o(1))x^2 .
```

Raising to power $`m/2`$ and integrating the resulting Gaussian over the real line with measure $`dx/(2\pi\sqrt v)`$ gives the claimed upper constant. On the rest of the period $`r\le |x|\le\pi\sqrt v`$, the sine chord bound gives $`h_0(x)\le \exp(-4x^2/\pi^2)`$. The state error is $`o(r^2)`$, so $`h\le1-c r^2`$ there for an absolute positive $`c`$. Pull out all but one power and use the first moment again. This tail is negligible even if the strip size grows much faster than the number of strips.

## Recover the constant

The strip estimate and Hölder give $`\sqrt{P_{n,k} F_\rho}\le (1+o(1))/\sqrt{2\pi m v}`$. Stirling gives $`P_{n,k}\sim(2\pi n p(1-p))^{-1/2}`$, and $`mv\sim np(1-p)`$. Dividing and squaring yields $`F_\rho\le(1+o(1))P_{n,k}`$. Independent spins attain the lower bound.

## A bounded number of excitations

Now fix $`k\ge1`$. Choose strips with $`m\to\infty`$ and $`m(d+1)=o(L)`$. In a uniform placement of the excitations the chance of entering a gap is at most $`k(1-mb/n)`$. The chance that some pair occupies the same strip is at most $`\binom k2 b/(n-1)`$. Both vanish. Restrict the target vector to configurations avoiding these events and normalize. Its squared overlap with the original is the probability of the retained event, so their projectors differ by $`o(1)`$ in operator norm.

The restricted target is vacuum in the gaps and a weight-$`k`$ Dicke vector of $`m`$ logical sites. Each site uses the vacuum and uniform single-excitation mode of a strip. Drop the gap projection. The remaining state is a product across strips, and local projections onto the two logical levels can only reduce its trace. Its overlap is at most the best product overlap on the logical sites.

For completeness that maximum is $`P_{m,k}`$. By linearity take pure factors and by positivity take nonnegative amplitudes $`(\cos a_i,\sin a_i)`$ with angles in the first quadrant. Holding all but two fixed, the overlap amplitude is

```math
A\cos a_i\cos a_j+B\sin(a_i+a_j)+C\sin a_i\sin a_j
```

with nonnegative coefficients. Replacing the two angles by their mean leaves the middle term fixed and increases or preserves both remaining products. Repeated averaging of the smallest and largest angles converges to equal angles by decreasing their sum of squared deviations. Maximizing the resulting binomial mass gives the stated value. Both $`P_{m,k}`$ and $`P_{n,k}`$ tend to $`e^{-k}k^k/k!`$, a positive constant, so the additive approximation suffices. Every weight sequence has a subsequence with a fixed minority count or one diverging. Applying this argument to any hypothetical violating subsequence proves the full statement.

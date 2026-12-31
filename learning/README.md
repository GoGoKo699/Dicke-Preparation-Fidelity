# From independent spins to a finite propagation time

## Start here

[Martin Aulbach, Classification of Entanglement in Symmetric States (2011)](https://arxiv.org/pdf/1110.5200), Sections 1.3 and 2.1.1, is the educational starting point. The symmetric Dicke basis and the closest product vector identify the overlap that a shallow local circuit must beat.

Aulbach writes symmetric basis vectors as S with system-size and weight indices. Here D denotes the normalized sum of all binary words of that weight. The geometric measure uses a logarithm of a best product overlap. Our observable is the squared overlap itself. For example, one excitation among three sites has squared overlap 4/9 with the product whose one-site excitation probability is one third.

The step beyond a product optimization is to allow entanglement within and across neighboring regions. Locality still makes a suitable subset of regions independent. A common spin phase, invisible in a single fixed-weight state, turns that remnant of independence into a constraint on the whole output.

The first eleven milestones build the benchmark and causal model. Nineteen more are needed to connect two different proofs, one for the leading constant and one for the end-to-end crossover. The map organizes the ideas needed to follow the [scientific account](../science/README.md). The linked proofs give the technical details.

## Background and preliminaries

### M01 What does a fixed excitation count specify?

Count the binary strings with exactly k ones. Equal amplitudes on these strings give a normalized symmetric vector after dividing by the square root of their count.

[Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M02 How does a coherent sum differ from a random placement?

Compare a mixture of weight-k strings to the pure Dicke vector. The two give the same counts but different overlaps with the coherent target.

Builds on M01. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M03 Which convention measures success?

Track the distinction between an overlap amplitude and its square. For a mixed output, average the target projection probability over all branches.

Builds on M02. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M04 Which independent rotation is most promising?

Compute the binomial probability of weight k and match the mean count to the target. All strings in that sector already have equal phase.

Builds on M01, M03. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M05 Could unequal one-spin angles help?

Average the extreme angles pairwise. The positivity of the target amplitudes makes this smoothing preserve or improve the overlap.

Builds on M04. [Strip argument](../science/strips.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M06 Why do sparse and dense counts differ?

Contrast a fixed minority count with a growing count. In one case the benchmark has a positive limit and in the other it can vanish.

Builds on M04, M05. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M07 What is a coherent phase orbit?

Vary a common azimuthal angle at fixed excitation probability. Each weight sector acquires a different integer harmonic.

Builds on M01, M04. [Strip argument](../science/strips.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M08 How can an integral isolate one weight?

Apply Fourier orthogonality to the orbit. The surviving amplitude includes the square root of the binomial probability.

Builds on M07. [Strip argument](../science/strips.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M09 What travels in one round?

Separate propagation speed from the size of a message. A large quantum register can move one lattice edge but cannot skip a site.

Builds on M03. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M10 Which blocks remain independent?

Trace backward through the local operations of well-separated output regions. Condition on any initial common coins before factoring their state.

Builds on M09. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

### M11 Why is an exact-preparation lower bound insufficient?

A weak long-distance correlation can already rule out exact preparation. To compare vanishing overlaps one needs a bound relative to the binomial scale.

Builds on M06, M08, M10. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.5200)

## The argument and its consequences

### M12 How can strips capture almost all sites?

Choose their count to grow slowly enough for discarded gaps to occupy a vanishing fraction. For increasing minority weight, keep many excitations per strip.

Builds on M10, M11. [Strip argument](../science/strips.md)

### M13 How does the phase integral constrain a mixed state?

Apply the square root of the output density matrix before taking a norm. Dropping the projection in the gaps can only enlarge the integrand.

Builds on M08, M12. [Strip argument](../science/strips.md)

### M14 What replaces one global optimization?

Use independence on the strips and Hölder's inequality. A high moment of a single strip profile now controls the product.

Builds on M13. [Strip argument](../science/strips.md)

### M15 How large can the average profile be?

Integrate the strip projectors first. Their largest eigenvalue is the maximal binomial atom at that strip size.

Builds on M07, M14. [Strip argument](../science/strips.md)

### M16 Which profiles can contribute to a high moment?

If the best phase is not very close to unit overlap, all but one power suppress the integral. The first moment controls the remaining power.

Builds on M14, M15. [Strip argument](../science/strips.md)

### M17 Why does a tall peak determine the state locally?

Use the trace-distance bound to compare the strip state with one coherent projector at a maximizing phase.

Builds on M16. [Strip argument](../science/strips.md)

### M18 Which width makes nearby phases comparable?

Center the number operator and measure angle in inverse units of its standard deviation. The rescaled orbit has bounded first and second vector derivatives.

Builds on M07, M17. [Strip argument](../science/strips.md)

### M19 How does the fourth moment control curvature?

Relate derivatives of the orbit to centered binomial moments and the coherent profile to a difference of two independent counts.

Builds on M18. [Strip argument](../science/strips.md)

### M20 Why is the Gaussian peak coefficient universal?

The maximizing derivative vanishes, and the second derivative approaches minus two in the rescaled coordinate. This fixes the integral to leading order.

Builds on M17, M19. [Strip argument](../science/strips.md)

### M21 Can wide tails spoil the constant?

Combine the sine bound outside the peak with the first-moment estimate. The error remains small even when individual strips are enormous.

Builds on M15, M20. [Strip argument](../science/strips.md)

### M22 How does the benchmark reappear?

Insert the high-moment bound and use the retained volume fraction. Track both square roots to recover relative accuracy for the squared fidelity.

Builds on M06, M14, M21. [Strip argument](../science/strips.md)

### M23 What replaces curvature when k stays fixed?

A random finite set of excitations rarely hits the gaps or uses one strip twice. Projecting out those events costs vanishing overlap.

Builds on M06, M12. [Strip argument](../science/strips.md)

### M24 Why is the restricted target itself Dicke?

Map each strip's vacuum and uniform single excitation to a logical spin. The product bound on the logical sites has the right positive limit.

Builds on M05, M23. [Strip argument](../science/strips.md)

### M25 What remains independent close to half a crossing time?

Place small blocks at opposite ends of the line. Their usable volume is controlled by the uncovered distance between the two cones.

Builds on M10, M22. [Chain argument](../science/chain.md)

### M26 Why does an ensemble of phases dominate the endpoint target?

Compare hypergeometric and binomial weights in the common symmetric basis. The large discarded middle gives a uniform ratio bound.

Builds on M07, M25. [Chain argument](../science/chain.md)

### M27 What can distant spin measurements agree about?

Estimate a transverse angle from X and Y samples in each block. Their typical angular separation under the target shrinks with block size.

Builds on M26. [Chain argument](../science/chain.md)

### M28 Which statistic detects the required agreement?

Bound the row and column sums of the square roots of joint angle probabilities. Their operator norm controls overlap with any independent records.

Builds on M25, M27. [Chain argument](../science/chain.md)

### M29 How can a protocol approach the causal boundary?

Prepare two blocks from their centers and choose their counts by a hypergeometric mode. Check the five-elevenths example for twelve sites.

Builds on M01, M09, M25. [Chain argument](../science/chain.md)

### M30 When is spreading coherence useful?

Combine the sharp sublinear-depth product benchmark with the all-depth order on a line. Explain why a limit on register width or global conditioning could change the conclusion.

Builds on M22, M24, M28, M29. [Model](../science/README.md)

### Applying M30 to two holes

Use equations (1.16) and (2.13) of [Aulbach’s 2011 thesis](https://arxiv.org/pdf/1110.5200v1) to normalize the pair vector and recover the squared product overlap from its logarithmic measure. In [the two-click comparison](../science/two-click-comparison.md), count pairs within either sign class at eight sites. Which signal paths in this preparation can cross the entire grid before the state is returned?

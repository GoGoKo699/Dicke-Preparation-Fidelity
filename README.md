# Can shallow circuits improve Dicke fidelity?

A Dicke state spreads exactly $`k`$ excitations coherently over $`n`$ sites. An elementary preparation rotates every spin independently so that the expected count is right. Its squared overlap with the desired state is the chance of hitting that count in a binomial experiment.

**Until signals have time to cross a fixed fraction of a rectangular grid's long side, this simple benchmark has the optimal leading constant.** More precisely, for any depth $`d=o(L)`$ on a grid of long side $`L`$, the optimal squared fidelity is

```math
(1+o(1))\binom nk (k/n)^k(1-k/n)^{n-k}.
```

The weight may vary arbitrarily. At half filling the benchmark is about $`\sqrt{2/(\pi n)}`$. With one excitation it tends to $`1/e`$. In either case, a growing number of local rounds can fail to improve even the prefactor.

## One qubit per edge is enough

Sending the farthest outputs first prepares an exact Dicke state in floor(n/2) rounds on a line with one qubit per directed edge per round and preserves the entire near-threshold fidelity law.

[Read the argument](science/one-wire.md) · [Check the example](verification/check_one_wire.py)

Run `python3 verification/check_one_wire.py` from the repository root.

## What changes near the middle of a chain?

On a line, at a density bounded away from zero and one, the optimum at **any depth** is of order

```math
\frac{1}{\sqrt{1+\max(0,n-2d)}} .
```

A protocol can generate large Dicke blocks by sending quantum registers outward from their centers. The converse uses the phase that two distant groups of spins can infer about each other.

Depth counts rounds of nearest-neighbor communication. Local computation and finite message dimension are unrestricted, the sites start independent given shared random coins, and the preparation is unconditional. The [model](science/README.md) specifies the costs.

## Two holes with a global detector

When every two-click record counts, a fixed optical network achieves limiting squared fidelity **1/2**, above the local sublinear-depth limit of about 0.271. The [comparison](science/two-click-comparison.md) explains the resource difference. [Dicke-Heralding-Limit](https://github.com/GoGoKo699/Dicke-Heralding-Limit) proves that adapting the second interferometer cannot increase this limit along powers of two.

## Read and reproduce

- [Leading constant](science/strips.md) and [the chain crossover](science/chain.md)
- [30 learning milestones](learning/README.md) and [prior work](references/README.md)
- [Reading guide](llms.txt) and [finite checks](verification/README.md)

Run `python3 verification/check.py` from the repository root with Python 3.10 or newer. No extra packages are required.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

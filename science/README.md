# Local preparation with a deadline

For $`0\le k\le n`$ define

```math
|D_n^k\rangle=\binom nk^{-1/2}
\sum_{x\in\{0,1\}^n,\ |x|=k}|x\rangle ,
```

where the weight counts the ones. We maximize the overlap $`\langle D_n^k|\rho|D_n^k\rangle`$ of the unconditional output. Throughout, fidelity to a pure target is this **squared** quantity.

## One qubit per edge is enough

Sending the farthest outputs first prepares an exact Dicke state in floor(n/2) rounds on a line with one qubit per directed edge per round and preserves the entire near-threshold fidelity law.

[Read the argument](one-wire.md) · [Check the example](../verification/check_one_wire.py)

## Communication model

Take an open rectangular lattice of $`n`$ sites, including a line as a special case. Write $`L`$ for its longest side, in sites. Conditional on any common random seed, sites start in a product state. Within a site finite ancillas, local computations and measurements are free. A round allows each site to send finite-dimensional registers one hop along incident edges, in parallel. New arrivals can influence outbound messages in the next round. Classical information has the same speed limit. At the end each site returns one qubit. Discarding other systems is allowed. No conditioning the output on success, prior entanglement between sites or external broadcast of intermediate results is allowed.

This model includes local circuits with bounded-speed feedforward. We count time for propagation and allow very wide messages. In particular the chain construction near the light-cone threshold does not imply the same upper limit on preparation time with one two-qubit gate per edge per round.

## Two laws

Let $`F(n,k,d)`$ denote the optimal fidelity at depth at most $`d`$ on the specified lattice. Put $`p=k/n`$ and use the usual endpoint convention for zero powers. The spin product $`(\sqrt{1-p}|0\rangle+\sqrt p|1\rangle)^{\otimes n}`$ has fidelity

```math
P_{n,k}=\binom nk p^k(1-p)^{n-k}.
```

1. On any sequence with $`L\to\infty`$ and $`d=o(L)`$, the ratio $`F(n,k,d)/P_{n,k}`$ tends to one for every sequence of weights. See [separated strips](strips.md).
2. On an open line, for $`p\in[\epsilon,1-\epsilon]`$ with fixed positive $`\epsilon`$, the product $`F(n,k,d)\sqrt{1+(n-2d)_+}`$ stays between positive constants depending only on $`\epsilon`$. See [phase comparison](chain.md). Exact preparation is possible from depth $`\lfloor n/2\rfloor`$ onward.

The first statement has relative accuracy even for vanishing overlap. The second describes the approach to the propagation threshold up to constants. Both hold for the supremum over all finite local spaces, with no common dimension cap.

## Independence after conditioning

Fix the common coins first. For output blocks whose pairwise distances exceed $`2d`$, their joint reduced state is a tensor product. To see this, trace out everything outside their backward cones. Trace-preserving operations there disappear. The remaining cones never share an input or an operation, so independent initial registers suffice. Shared classical coins can make the unconditional reduced state correlated, but the target overlap is linear. Every upper bound proved with the coins fixed survives averaging.

## Comparing preparation resources

For two holes, [the optical comparison](two-click-comparison.md) scores every record but changes which sites may influence each other.

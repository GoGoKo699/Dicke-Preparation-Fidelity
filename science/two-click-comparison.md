# Two holes with and without a global detector

Use the same score in both experiments. Mark a hole by a one, and let D be the normalized sum over all unordered pairs of hole sites. For output ρ the score is the expectation of the projector onto D. A random classical record therefore contributes its probability times its conditional squared overlap. Every record counts.

## The local benchmark

In the [grid model](README.md), put k = 2 in the [sublinear-depth theorem](strips.md). As the long side L grows with d = o(L), the optimal score is

```math
(1+o(1))\binom n2(2/n)^2(1-2/n)^{n-2}
\longrightarrow 2e^{-2}.
```

Here the fixed-weight part of the proof matters. The fixed-density chain estimate does not cover two holes. At n = 8 the product itself gives about 0.31146. The asymptotic theorem supplies no finite-depth equality at that size.

## What changes with two optical clicks?

Start n independent, equally excited two-level emitters with identical independent decay rates. Mix all their emission channels in a complete balanced interferometer. Resolve both ports, stop after the second photon and apply site phases from the record. Use n a power of two at least eight. The [joint optical analysis](https://github.com/GoGoKo699/Dicke-Heralding-Limit/blob/main/science/mean-fidelity.md) bounds arbitrary adaptive second optics. Here a fixed device already gives the limiting score.

Take the normalized Walsh matrix, formed by tensoring the two-site Hadamard. Correct the phases of the first row at the sites. The second row then has relative signs w, either all positive or split equally. Each pair amplitude is proportional to the sum of its two signs.

- The repeated row occurs with probability 2/n and gives D exactly.
- For every different row, cross-sign pairs vanish. Give each negative site a phase i. Both negative signs in a surviving pair then acquire a compensating minus sign. The corrected vector is uniform on the pairs internal to either half.

The fraction of all pairs retained in the second case is also the conditional squared overlap. Consequently

```math
F_{\rm different}=\frac{2\binom{n/2}{2}}{\binom n2}
=\frac{n-2}{2(n-1)} ,
```

```math
F_{\rm fixed}=\frac{2}{n}+
\left(1-\frac{2}{n}\right)F_{\rm different}
=\frac{n}{2(n-1)}.
```

At eight sites this is 4/7. Averaging the ports uniformly would give 1/2. Adaptive mixing raises the attainable value to about 0.62215 there, but even the optimum tends to 1/2.

The limiting gap above the local benchmark is about 0.22933. A global optical mode can erase which-site information before either port is announced, and the record can control phases anywhere. Both resources escape the local propagation rule. This comparison gives no time bound for building that interferometer and distributing the record on a grid.

[Counting check](../verification/check_mean_fidelity.py) · [Learning route](../learning/README.md)

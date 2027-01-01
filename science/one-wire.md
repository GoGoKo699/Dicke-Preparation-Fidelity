# One qubit per edge is enough

Use the [local preparation model](README.md) with free finite local workspaces and computation, but cap each oriented edge at one qubit per round, or one classical bit instead. No intersite entanglement is supplied. The [two-block proof](chain.md) permits whole registers in flight. A different schedule attains its guarantees under the cap, even with no classical messages.

## A path of length L

At a central site prepare all L output qubits locally in their final joint state. This uses L temporary output slots and can use more local workspace. For a Dicke state of weight k one option uses a coherent counter. With j sites still to fill and h excitations left, emit a qubit with amplitudes √((j−h)/j) and √(h/j) for zero and one. Subtract the emitted bit from h reversibly. The squared amplitude telescopes to the reciprocal binomial coefficient on every permitted word and the counter ends at zero.

In each direction let D be the number of sites strictly on that side. Dispatch the output for distance s in round D−s+1. Every intermediate site forwards it one hop in each subsequent round until delivery. At distance i the edge from i−1 to i carries that output in round D−s+i. Distinct s give distinct rounds. The last hop occurs in round D for every output on this side. A site may forward its previous arrival while the next is on the way. The two sides use disjoint directed edges. No measurement or copying occurs, so reference correlations survive intact.

The required time is floor(L/2). The schedule works for arbitrary states given unrestricted central synthesis, and needs only a single travelling register per edge. It says nothing about depth with bounded local gates or a single physical qubit per processor.

## A sharp timing consequence

Apply the schedule separately to the adjacent blocks of sizes 2d+1 and n−2d−1 in [the chain construction](chain.md) whenever both radii fit and d is below floor(n/2). Use the original product preparation at smaller depths. The endpoint independence upper bound survives the cap. Hence at filling bounded away from zero and one the squared fidelity remains of order (1+max(0,n−2d))^(−1/2).

For exact preparation the earliest time is floor(n/2) for every 0 < k < n. With disjoint endpoint cones and fixed initial coins the two endpoints are independent. A pure average target requires the same pure state for almost every coin, but the two end occupations have covariance −k(n−k)/(n²(n−1)). The cones are disjoint for every integer depth below floor(n/2). This lower bound on exact service leaves constant-error prefactors open.

[Run the finite check](../verification/check_one_wire.py) · [Project home](../README.md)

# Checking the finite identities

From the root run `python3 verification/check.py` with Python 3.10 or newer. There are no external dependencies.

- The endpoint calculation uses exact fractions for all weights between vacuum and full occupation, sizes four through 24, and end blocks at most a quarter of the line. It checks the ratio giving the operator bound in the [chain proof](../science/chain.md).
- The eight-plus-four split gives maximum squared overlap `5/11` with six total excitations.
- The program integrates the [strip profile](../science/strips.md) at two densities for a coherent input, and separately sums squared binomial masses by Parseval. The normalized numbers approach one as the number of strips increases.

The moment check uses an exactly band-limited integrand and floating-point arithmetic. It is an example at a coherent state, without an optimization over arbitrary strip states. The uniform bound and depth statements rely on the proofs.

## Keeping both records

Run `python3 verification/check_mean_fidelity.py` from the root. The [script](check_mean_fidelity.py) counts equal-sign pairs and weights their overlaps by exact jump probabilities for 8 to 64 sites. At eight sites the fixed mean is 4/7. The [argument](../science/two-click-comparison.md) gives the general result.

# Numerical verification

Install with `python -m pip install -r requirements.txt`, then run `python verification/verify.py` from the repository root. The verifier uses seed `20261201` and asserts the identities and inequalities below. If your NumPy installation starts many BLAS threads, `OPENBLAS_NUM_THREADS=1 python verification/verify.py` can reduce the runtime.

| Check | What the verifier computes |
| --- | --- |
| Static block | For 96 sampled projectors over six rank and dimension pairs, compare direct bare-oracle and Bell-reflection iterations with the rejection probability $`\sin^2(2b\theta)`$, where $`\theta=\arcsin\sqrt{r/d}`$. Check the exact-threshold routine including the reversed final iterate and the rank-half one-query case. |
| Persistent qubit | For 80 projector trajectories, propagate both label amplitudes through each echo and compare the Bell-return amplitude with $`1-p+p e^{\pm i\phi}`$. Check the final label under both hypotheses. Every block lies below the static exact threshold. Unequal profiles include odd, even and singleton blocks. |
| Fresh Bell tests | For the same trajectories, independently simulate each complete static block and multiply the probabilities of returning to the Bell state. Compare with $`\prod_j\cos^2(2b_j\theta)`$. This evaluates the strategy that attains the classical-memory bound. |
| Adaptive-block bounds | On four finite projector ensembles with exact mean $`(r/d) I`$, use interleaved coherent controls on the input and a qubit spectator. Compare direct operator multiplication with the earliest-and-latest factor expansion and check the mean-operator, trace-distance and one-sided rejection bounds. |

The simulation uses matrices for ideal known controls and floating-point arithmetic. Echo miss probabilities are unconditional probabilities of passing all Bell projections and then obtaining the identity label. An odd block uses a separate scratch query in the protocol. The simulation factors its common normalized output out of the label calculation. Values at the level of rounding reflect finite numerical accuracy. The analytical arguments establish the general claims, including the converse for arbitrary classical or quantum histories.

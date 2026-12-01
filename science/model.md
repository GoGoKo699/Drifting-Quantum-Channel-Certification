# Model and guarantees

A tester controls the input, output and surrounding operations of one $`d`$-dimensional query port. It must decide whether the port supplies the identity or a reflection fault. Call $`t`$ acts on the port and trivially on any idler or memory. Under the fault hypothesis the channel is conjugation by $`R_{P_j}=I-2P_j`$ in block $`j`$, where $`P_j`$ is an unknown orthogonal projector of known rank $`r`$. We use $`1\le r\le d/2`$, $`a=r/d`$ and $`\theta=\arcsin\sqrt a`$. A larger nontrivial rank reduces to $`d-r`$ by replacing the projector with its complement. The bare channel is unchanged by the overall sign. Rank zero and full rank are both the identity channel.

## Access, schedules and decisions

The tester can choose arbitrary input states, allow them to be entangled with private memory, apply known operations and adapt to measurements. Every supplied call applies the physical port to one register. A controlled extension of that port and access to the device's internal environment are outside the model. The reflection is its own inverse, so a reversed sequence of reflections still uses ordinary forward calls.

The exogenous schedule is in call count. In the announced model, the tester knows all block lengths ahead of time. Fault orientations can follow any fixed sequence. The main upper bounds are pointwise in that sequence, and the matching lower bounds choose independent isotropic projectors. Isotropy means $`\mathbb E P_j=aI`$ and holds both for Haar projectors and for uniformly random coordinate projectors of rank $`r`$.

In the hidden geometric model, the first projector is drawn from an isotropic law. Before each subsequent call there is a fresh independent opportunity to redraw from that law with probability $`p`$. Refresh times are hidden. Both hypotheses use the same external timing law, though it makes no difference to an identity call. All counted budgets are worst-case caps. Sending dummy calls through an uncorrelated register advances the clock and counts. A tester can stop once its decision is final.

A false alarm rejects the identity and a miss accepts the identity when the fault hypothesis holds. Constant error means at most one third under each hypothesis. Perfect certification requires both errors to vanish. One-sided testing sets the false alarm probability to zero and optimizes the miss probability. Memory comparisons permit arbitrary coherent controls inside each block in both cases. The restricted tester keeps only classical records across boundaries. The other tester can carry a single qubit over a boundary.

## Results

Let $`b_*=\lceil\pi/(4\theta)\rceil`$. For one fixed block and at most $`b`$ calls, the optimal one-sided rejection probability is $`\sin^2(\min\{2b\theta,\pi/2\})`$. A tester can reach zero miss in a single block as soon as it has $`b_*`$ calls. [Static test and converse](query-bounds.md#one-fixed-block)

For an announced profile of used block lengths $`b_j`$, including any partial final block, write

```math
S=\sum_j\min\{1,ab_j^2\},
\qquad
S_{\ge2}=\sum_{j:b_j\ge2}\min\{1,ab_j^2\}.
```

- **Constant error.** The transcript advantage of an arbitrary adaptive tester is at most $`\min(1,4S)`$ in total variation under independent isotropic draws. Fresh one-sided tests have miss probability at most $`e^{-S}`$ on every fault sequence. [Adaptive block bound](query-bounds.md#an-averaged-adaptive-block-bound) · [Profile proof](query-bounds.md#announced-blocks)
- **Perfect certification with one persistent qubit.** A block with at least $`b_*`$ calls suffices by itself. For shorter blocks, perfect certification is possible whenever $`S_{\ge2}`$ reaches a universal constant. For $`a\lt 1/2`$, if $`S_{\ge2}\lt 1/2`$, perfect certification is impossible even with arbitrary memory. The half-rank case is already exact with one call. [Echo and profile proof](phase-echo.md#exact-test-on-a-known-schedule) · [Singleton obstruction](phase-echo.md#when-singletons-cannot-make-the-test-exact)
- **Exact classical-record benchmark.** If every block is shorter than $`b_*`$, the best one-sided tester with only classical records across blocks has miss probability $`\prod_j\cos^2(2b_j\theta)`$ under independent isotropic draws. The attaining test has this miss probability on every fixed sequence, so the same value is minimax. [Classical-record proof](phase-echo.md#the-classical-record-benchmark)

For equal announced blocks of length $`B`$, these bounds give optimal constant-error order $`\Theta(\max\{a^{-1/2},(aB)^{-1}\})`$. Perfect certification has the same query order for $`B\ge2`$. With hidden geometric refresh the constant-error order is $`\Theta(\max\{a^{-1/2},p/a\})`$. Exact certification then fails when $`p\gt 0`$ and $`a\lt 1/2`$ because the schedule can refresh on every gap in a finite run. [Hidden-refresh law](query-bounds.md#hidden-geometric-refresh) · [Independent endpoint](query-bounds.md#exact-independent-refresh-endpoint)

The exact statements assume ideal known control operations and a supplied reflection channel obeying the promise. The query law does not model an imperfect implementation of the black box, arbitrary dephasing of private memory or an inferred block schedule. [Circuit and precision costs](resources.md)

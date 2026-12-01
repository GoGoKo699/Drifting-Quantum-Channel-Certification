# Related work

The tester distinguishes identity from a device that applies a rank-$`r`$
reflection $`I-2P_j`$ throughout each announced query block $`j`$. Each physical
call is an ordinary use of the device. Local controls can act coherently in both
memory classes during a block. The resource comparison concerns which registers
survive from one block to the next. The exact protocol retains one qubit and
works for every projector trajectory fixed independently of the tester. The
classical-memory converse uses iid isotropic projectors and assumes zero false
positives.

## Unitary and channel certification

Jeon and Oh study a fixed unknown **unitary** against a known target, with a
diamond-distance promise. They obtain $`\Theta(d/\varepsilon^2)`$ queries for
incoherent algorithms and $`\Theta(\sqrt d/\varepsilon)`$ for coherent algorithms
using forward and inverse calls. Their rank-one phase-rotation hard instance
and rotation-based amplification motivate our single-block construction. A
maximally entangled probe gives a fixed overlap $`1-2r/d`$ for every rank-$`r`$
projector, and the reflection promise lets the same bare call implement the
inverse within the block. The inter-block protocol uses this to accumulate a
known postselected phase on a qubit while discarding the probe register at each
boundary. [Jeon and Oh, npj Quantum Information 12, 2 (2026)](https://arxiv.org/abs/2507.17254)

Chen, Wang and Zhang study a fixed unknown **general channel** against a target
unitary. They show tight complexities $`\Theta(d/\varepsilon^2)`$ with measurements
after every query, $`\Theta(d/\varepsilon)`$ with coherent bare channel access, and
$`\Theta(\sqrt d/\varepsilon)`$ with access to a unitary implementation and its
inverse. Their bare-access lower bound uses the faulty search-oracle instance
of Regev and Schiff. Fawzi, Flammarion, Garivier and Oufkir establish the
incoherent lower bound for the general-channel problem. In our setting even a
classical-memory tester can run a coherent subroutine for several calls on
one fixed reflection. Fresh reflections appear at the specified boundaries.
The result is a query law in the block profile and an exact separation by
retained memory under the reflection promise.
[Chen, Wang and Zhang, arXiv:2604.26900](https://arxiv.org/abs/2604.26900) ·
[Fawzi et al., COLT 2023](https://proceedings.mlr.press/v195/fawzi23a.html)

## Exact discrimination and memory

Duan, Feng and Ying give an optimal sequential scheme for perfect discrimination
of two fixed candidate unitaries. The problem here supplies an entire family of
possible reflections and permits a different member of the family in each
block. Their later general-channel characterization also gives the singleton
obstruction for iid isotropic projectors when $`r\lt d/2`$. The averaged reflection
channel has the identity in its Kraus span since $`\mathbb E(I-2P)=(1-2r/d)I`$.
The same calculation gives an explicit positive identity-channel component
of weight $`(1-2r/d)^2`$. For hidden geometric refresh with positive hazard, the
all-singleton trajectory has positive probability at every finite budget, so
this obstruction also precludes exact certification there. The block theorem
adds a bare-call construction with one persistent qubit and the exact positive
miss probability for classical retention across subthreshold blocks.
[Duan, Feng and Ying, Physical Review Letters 98, 100503 (2007)](https://arxiv.org/abs/quant-ph/0601150) ·
[Duan, Feng and Ying, Physical Review Letters 103, 210501 (2009)](https://arxiv.org/abs/0908.0119)

Quantum strategies and combs represent adaptive channel interactions with
quantum and classical memory. Bisio et al. treat the minimum retained quantum
dimension of a prescribed strategy with classical assistance as a global
resource. The present certification task provides an explicit resource
separation within this framework. At subthreshold blocks, the unrestricted
classical record has optimal one-sided miss $`\prod_j\cos^2(2b_j\theta)`$ with iid
isotropic draws and $`\theta=\arcsin\sqrt{r/d}`$. A retained register of dimension
two can instead reach zero miss when the multi-query blocks supply sufficient
phase. The temporary probe workspace is available to both strategies.
[Gutoski and Watrous, STOC 2007](https://arxiv.org/abs/quant-ph/0611234) ·
[Chiribella, D'Ariano and Perinotti, Physical Review A 80, 022339 (2009)](https://arxiv.org/abs/0904.4483) ·
[Bisio et al., Physical Review A 85, 032333 (2012)](https://arxiv.org/abs/1112.3853)

## Search with faulty oracles

Regev and Schiff show a linear lower bound at constant fault rate in
unstructured search when each call to the oracle for a fixed marked target
can silently act as the identity. Rosmanis studies a fixed marked target with
query-register depolarization or dephasing, giving a lower bound of order
$`\max\{np,\sqrt n\}`$ even with a noise flag. Agarwal, Rao and Song develop
fractional-block-sensitivity bounds for negligent oracles, hybrid query access
and index dephasing, including a variational bound for a time-varying dephasing
schedule. These are precedents for accounting for lost coherent progress in
query bounds. In the reflection
model the black-box call inside each block is clean and the hidden projector
itself changes across blocks. Its geometric-refresh crossover has analogous
scaling with $`d/r`$ in place of search size, alongside a distinct exact-error
question. [Regev and Schiff, ICALP 2008](https://arxiv.org/abs/1202.1027) ·
[Rosmanis, arXiv:2309.14944](https://arxiv.org/abs/2309.14944) ·
[Agarwal, Rao and Song, arXiv:2610.00506](https://arxiv.org/abs/2610.00506)

## Related projects

- Quantum-Search-Noise-Clocks derives a truncated second-moment resource law
  for coherent search intervals with flagged index dephasing and a fixed marked
  item. The corresponding statistic here uses intervals on which a drifting
  subspace is held fixed. [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/8b5abd1e73de8950a31db4d2bd7b142ae89b0911/science/renewal-law.md)
- Quantum-Search-Memory-Laws and Quantum-Parity-Correlated-Search each hold
  the marked address fixed while correlating which physical calls are omitted.
  Their phase-only certificates give zero false positives with bounded overall
  error. The exact memory separation here concerns eliminating false negatives
  as well, for a changing reflecting subspace.
  [Quantum-Search-Memory-Laws](https://github.com/GoGoKo699/Quantum-Search-Memory-Laws/blob/cb9cffdffbdf18bf6e2c75ff52236a09e4557c34/science/paired-comparison.md) ·
  [Quantum-Parity-Correlated-Search](https://github.com/GoGoKo699/Quantum-Parity-Correlated-Search/blob/2f496e9a2c93cc698aa90c1c571628ee98fd0c96/README.md)
- Quantum-Learning-Under-Drift compares quantum and classical retention when a
  hidden pure state refreshes and the learner receives specimens for online
  classification. Its performance criterion is mean classification accuracy.
  This project supplies a callable unitary channel and studies fixed-budget,
  exact hypothesis discrimination.
  [Quantum-Learning-Under-Drift](https://github.com/GoGoKo699/Quantum-Learning-Under-Drift/blob/2c0131e308fec54358bd5b646b69b444f4413905/README.md)

[Structured bibliography](references.bib)

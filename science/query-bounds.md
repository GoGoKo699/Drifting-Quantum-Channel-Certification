# Query bounds for drifting reflections

An experimenter has one bare $`d`$-dimensional query port. Under the null hypothesis, each call applies the identity channel. Under the fault hypothesis, a call applies the channel of the reflection $`R_P=I-2P`$, where $`P`$ is an unknown rank-$`r`$ orthogonal projector. The rank and dimension are supplied, with $`1\le r\le d/2`$. The projector stays fixed within each block. The block lengths count physical calls. Known operations, intermediate measurements and arbitrary retained quantum memory are allowed. The constructions below use a single forward query at a time.

Set $`a=r/d`$ and $`\theta=\arcsin\sqrt a`$. An isotropic law on the projectors satisfies $`\mathbb E P=aI`$. Haar-distributed rank-$`r`$ projectors and uniformly chosen coordinate projectors of rank $`r`$ both satisfy this property. In announced blocks, upper bounds hold for every exogenous projector sequence. The lower bounds use independent isotropic draws as a hard prior. For a hidden geometric refresh, the replacement draws have one fixed isotropic law.

## One fixed block

The optimal worst-case probability of declaring a fault with zero false positives under identity, using at most $`b`$ calls in one block, is

```math
\sin^2\!\left(\min\{2b\theta,\pi/2\}\right).
```

In particular, perfect discrimination first becomes possible at

```math
b_*=\left\lceil\frac{\pi}{4\theta}\right\rceil.
```

### A probe with the same overlap for every orientation

Prepare $`|\Phi\rangle=d^{-1/2}\sum_{j=1}^d|j\rangle|j\rangle`$ and apply the query to the first register. The known reflection $`K=2|\Phi\rangle\!\langle\Phi|-I`$ acts on both registers. Since $`\langle\Phi|(P\otimes I)|\Phi\rangle=a`$, each orientation defines an invariant plane spanned by $`|\Phi\rangle`$ and

```math
|v_P\rangle=\frac{(P\otimes I)|\Phi\rangle-a|\Phi\rangle}{\sqrt{a(1-a)}}.
```

In this ordered basis the two operations are

```math
R_P\otimes I=
\begin{pmatrix}
\cos(2\theta)&-\sin(2\theta)\\
-\sin(2\theta)&-\cos(2\theta)
\end{pmatrix},
\qquad
K=
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

One forward query followed by $`K`$ therefore rotates the probe by $`2\theta`$. Under the null each step is $`K`$, which fixes $`|\Phi\rangle`$. After $`b`$ steps, projection onto the complement of $`|\Phi\rangle`$ identifies the fault with probability $`\sin^2(2b\theta)`$ for every $`P`$.

At $`b_*`$ the rotation may reach or pass a right angle. If $`b_*=1`$, the direct probe has zero overlap with the null output. For $`b_*\ge2`$, prepare a label qubit in $`\sqrt w|0\rangle+\sqrt{1-w}|1\rangle`$. The first branch applies $`b_*`$ positive rotations. The second branch applies $`b_*-1`$ positive rotations and one negative rotation, for a net angle $`2(b_*-2)\theta`$. One negative rotation uses $`K`$ followed by the bare query. The label controls only the placement of this known operation. Both branches use the same bare query port once per step, and both fix the probe under the null. Write $`x=\cos(2b_*\theta)\le0`$ and $`y=\cos(2(b_*-2)\theta)\gt 0`$. The choice $`w=y/(y-x)`$ makes the overlap with the joint null output equal to $`wx+(1-w)y=0`$ for every projector. Measuring the projector onto that joint null output gives a perfect decision.

### Optimality against arbitrary adaptive controls

Purify the tester's input and dilate all known controls to unitaries, including controls chosen from stored outcomes. Any tester that stops before its allotted calls can send the unused calls through fresh registers and ignore them. This embeds a strategy using at most $`b`$ calls in the fixed-$`b`$ analysis.

For the lower bound use an isotropic prior on $`P`$. Under this prior, represent a family of unit output vectors as a single unit vector in the space of square-integrable functions of $`P`$. Equivalently, use an orthogonal hidden label with amplitude given by the square root of the prior. Let $`u_j`$ be the vector for the hybrid with the first $`j`$ calls replaced by identity and the rest kept as reflections. Consecutive hybrids differ only at call $`j+1`$. Their common reflection suffix cancels from the inner product. The common prefix gives a unit vector $`e_j`$ independent of $`P`$ just before that call, so their inner product is

```math
\mathbb E\langle e_j|(R_P\otimes I)|e_j\rangle=1-2a=\cos(2\theta).
```

The angle $`\arccos(\operatorname{Re}\langle u,v\rangle)`$ between unit vectors obeys the triangle inequality on the real unit sphere. If $`|\psi_0\rangle`$ is the null output and $`|\psi_P\rangle`$ is the fault output of the tester, this gives

```math
\operatorname{Re}\mathbb E\langle\psi_0|\psi_P\rangle\ge\cos(2b\theta)
\quad\text{when }2b\theta\le\pi/2.
```

The effect declaring a fault annihilates the pure null output, so it is bounded above by $`I-|\psi_0\rangle\!\langle\psi_0|`$. Consequently its average success is at most $`1-\mathbb E|\langle\psi_0|\psi_P\rangle|^2`$. Jensen's inequality and the angle bound give the claimed $`\sin^2(2b\theta)`$ upper bound on average success and hence on worst-case success. The same proof gives the bound for the average under any isotropic prior, which matters when a block tester is chosen from a classical history independent of that block's projector.

The two-dimensional rotation is the amplitude-amplification mechanism behind [Zalka's optimal Grover search](https://doi.org/10.1103/PhysRevA.60.2746) and the static unitary-certification algorithm of [Jeon and Oh](https://arxiv.org/abs/2507.17254). The calculation here gives the exact one-sided optimum for a prescribed rank and an unknown orientation by fixing the overlap of the query input with every projector.

## An averaged adaptive block bound

Let the block contain $`b`$ calls. For any adaptive tester, any incoming state including a reference system, and an isotropic projector independent of that state, the trace distance between the averaged fault and null outputs satisfies

```math
D(\mathbb E\rho_P,\rho_0)\le\min\{1,4ab^2\},
\qquad D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1.
```

Keep a purification of the input and all control records. Let $`e_j`$ be the unit vector immediately before call $`j`$ in the identity run. Let $`S_j(P)`$ be the unitary suffix after that call in the fault run, and let $`S_j^0`$ be the corresponding identity suffix. Write $`D_P=R_P\otimes I-I=-2(P\otimes I)`$. Telescoping over identity prefixes gives

```math
\Delta_P=|\psi_P\rangle-|\psi_0\rangle=\sum_{j=1}^b S_j(P)D_P e_j,
\qquad
\mathbb E\|\Delta_P\|^2\le4ab^2.
```

For the second inequality, use $`\mathbb E\|D_Pe_j\|^2=4a`$ and the triangle inequality in the Hilbert space of square-integrable vectors. The averaged density difference also has cross terms linear in $`\mathbb E\Delta_P`$. To control them, replace each suffix in the sum by $`S_j^0`$ and its difference. The identity suffixes contribute $`-2ab|\psi_0\rangle`$. For an arbitrary fixed unit vector $`f`$, Cauchy–Schwarz gives

```math
\big|\mathbb E\langle f|(S_j(P)-S_j^0)D_Pe_j\rangle\big|
\le
\sqrt{\mathbb E\|(S_j(P)^\dagger-(S_j^0)^\dagger)f\|^2}\,\sqrt{4a}.
```

In the reversed suffix, telescope over identity prefixes of the reversed circuit. Every oracle difference is $`D_P`$, acting on a fixed unit vector immediately before that call in the reversed identity run. As the suffix has $`b-j`$ calls, the first square root is at most $`2(b-j)\sqrt a`$. This bounds the displayed expression by $`4a(b-j)`$, uniformly over fixed unit vectors $`f`$. Summing yields $`\|\mathbb E\Delta_P\|\le2ab^2`$. Expanding the averaged density and applying the triangle inequality now gives

```math
\tfrac12\left\|\mathbb E|\psi_P\rangle\!\langle\psi_P|
-|\psi_0\rangle\!\langle\psi_0|\right\|_1
\le \|\mathbb E\Delta_P\|+\tfrac12\mathbb E\|\Delta_P\|^2
\le4ab^2.
```

Discarding registers can only reduce the distance. The bound permits entangled incoming memory and fully adaptive control within the block.

## Announced blocks

Suppose the tester receives the schedule, and its allotted calls occupy blocks of lengths $`b_i`$, including any partial final block. Set

```math
S=\sum_i\min\{1,ab_i^2\}.
```

Replace the blocks by identity one at a time. Under the independent isotropic hard prior, the input to each replaced block is independent of that block's projector. All later controls and calls constitute the same evolution in the two hybrids. The adaptive block bound and data processing give transcript total variation at most $`\min\{1,4S\}`$. With equal priors, average error is at least $`(1-\min\{1,4S\})/2`$.

For the upper bound run a fresh one-sided probe test in each block and declare a fault on the first fault flag. Under identity there are no flags. If $`b_i\lt b_*`$, the inequalities $`\sin t\ge 2t/\pi`$ for $`0\le t\le\pi/2`$ and $`\theta\ge\sqrt a`$ give conditional flag probability at least $`(16/\pi^2)ab_i^2`$. If $`b_i\ge b_*`$, the exact block test flags with certainty. Thus the absence of all flags has probability at most $`e^{-S}`$ for every projector sequence. A call routed through a discarded register to reach the next boundary still contributes to the query budget.

For constant length $`B`$, a budget of $`T`$ satisfies $`\sum_i b_i^2\le\min\{T^2,BT\}`$. The resulting optimal constant-error query complexity is

```math
Q(d,r,B)=\Theta\!\left(\max\{\sqrt{d/r},\,d/(rB)\}\right).
```

When $`B\ge b_*`$ one exact probe suffices. When $`B\lt b_*`$, use $`\lceil\log(3)/(aB^2)\rceil`$ full blocks to achieve error at most $`1/3`$ under every fault sequence. The lower bound applies to all testers with a deterministic query cap and error at most $`1/3`$ under both hypotheses.

## Hidden geometric refresh

Let $`p`$ be the probability that the projector is independently redrawn before the next call, starting with one draw at the first call. Refreshes are unannounced. The optimum at constant error is

```math
Q_{\mathrm{hidden}}(d,r,p)
=\Theta\!\left(\max\{\sqrt{d/r},\,p\,d/r\}\right),
\qquad 0\le p\le1.
```

For the lower bound, reveal the boundaries under both hypotheses. Conditional on any schedule, the independent prior still applies. The sum of squared block lengths counts ordered pairs of calls in the same block. Its expectation satisfies

```math
\mathbb E\sum_i b_i^2
=T+2\sum_{k=1}^{T-1}(T-k)(1-p)^k
\le \min\{T^2,2T/p\}.
```

At $`p=0`$ use the $`T^2`$ bound. Applying the adaptive block estimate conditional on the revealed schedule proves the lower bound.

For the upper bound, choose windows of length $`m=\min\{b_*,\lfloor1/p\rfloor\}`$ for $`p\gt 0`$, and $`m=b_*`$ for $`p=0`$. Start a new probe test in each window. There is no false flag under identity, even on an unobserved boundary. If the projector is constant within a window, the test has flag probability at least $`\min\{1,am^2\}`$, independent of its initial orientation. Conditional on any previous history, the window has no internal refresh with probability $`(1-p)^{m-1}`$. This probability is at least $`e^{-2}`$ for $`p\le1/2`$ by $`-\log(1-p)\le2p`$, and it is one for $`p\gt 1/2`$ because then $`m=1`$. Hence $`O(1/\min\{1,am^2\})`$ windows suffice. Multiplying by their length gives the claimed count.

For comparison, [Rosmanis's noisy search](https://arxiv.org/abs/2309.14944) derives a related interpolation for finding a fixed marked item when individual queries may be depolarized or dephased. The hidden-refresh proof here conditions on the persistence of an unknown subspace, with every physical call unitary.

## Exact independent-refresh endpoint

Let $`c=1-2a`$ and write $`\mathcal R_P(\rho)=R_P\rho R_P^\dagger`$. The average one-call channel has the decomposition

```math
\mathbb E\mathcal R_P=c^2\mathcal I+(1-c^2)\mathcal N,\qquad
\mathcal N(\rho)=\frac{\mathbb E[(R_P-cI)\rho(R_P-cI)^\dagger]}{1-c^2}.
```

The cross terms vanish because $`\mathbb E(R_P-cI)=0`$. The residual is completely positive and trace preserving, since $`\mathbb E(R_P-cI)^\dagger(R_P-cI)=(1-c^2)I`$. Each Kraus factor is traceless, so pairing a maximally entangled input with the null-overlap measurement identifies $`\mathcal N`$ with certainty.

For independent refresh on every call, the branch in which all $`T`$ calls use the identity term has weight $`c^{2T}`$. Every adaptive tester therefore has output trace distance at most $`1-c^{2T}`$ from the null. Independent Bell probes attain equality. If $`p\gt 0`$ and $`a\lt 1/2`$, there is positive probability that every gap in a finite run refreshes. The independent-refresh decomposition on that event gives a strictly positive miss probability to every finite-query zero-false-positive test. For $`a=1/2`$, one call already distinguishes every reflection.

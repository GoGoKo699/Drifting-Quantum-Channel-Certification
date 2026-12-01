# Perfect certification with one qubit across blocks

[Science guide](README.md) · [Model](model.md) · [Query bounds](query-bounds.md) · [Resources](resources.md)

The null supplies the identity on a $`d`$-dimensional register. The alternative supplies the bare reflection $`U_P=I-2P`$, with rank $`r`$ and the same projector $`P`$ throughout a block. The lengths of the blocks are supplied. For the converses, the projectors in distinct blocks are independent and each is isotropic, with $`\mathbb E P=(r/d)I`$. The constructions below work for every sequence of rank-$`r`$ projectors. Write $`a=r/d`$ and $`\theta=\arcsin\sqrt a`$. We use $`0\lt a\le 1/2`$, which covers the other nontrivial ranks by replacing $`P`$ with $`I-P`$ and using the global-phase equivalence of a bare channel. The half-rank case has an exact one-call test. The results about singleton obstructions concern $`a\lt 1/2`$.

## A phase from a returned probe

Prepare the maximally entangled state $`|\Phi\rangle=d^{-1/2}\sum_{x=1}^d|x,x\rangle`$ on the query register and an idler. Let $`\Pi=|\Phi\rangle\langle\Phi|`$ and $`R=2\Pi-I`$. In the doubled register, $`\|(P\otimes I)|\Phi\rangle\|^2=a`$. The two reflections in $`G_P=R(U_P\otimes I)`$ therefore give

```math
|\langle\Phi|G_P^{k}|\Phi\rangle|^2=\cos^2(2k\theta),\qquad
p_k=\|(I-\Pi)G_P^{k}|\Phi\rangle\|^2=\sin^2(2k\theta).
```

The phase-echo circuit uses a separate qubit prepared in $`|+\rangle`$. Apply $`G_P^k`$, then, conditional on the qubit basis label $`s\in\{+1,-1\}`$, apply the known operation $`V_s(\varphi)=\Pi+e^{is\varphi}(I-\Pi)`$. Apply $`G_P^{-k}`$ and measure the probe with $`\{\Pi,I-\Pi\}`$. Each of the forward and inverse circuits uses $`k`$ ordinary calls because $`U_P^2=I`$. Both qubit components go through every call. The only conditional operation is the known probe phase. Any common physical phase on an oracle call contributes an overall phase to both components.

An outcome in $`I-\Pi`$ certifies the alternative immediately. Under the null the probe always returns to $`\Phi`$ and the qubit stays as it was. Under the alternative, the return outcome implements an unnormalized diagonal map on the qubit. Its amplitude on component $`s`$ is

```math
\langle\Phi|G_P^{-k}V_s(\varphi)G_P^k|\Phi\rangle
=1-p_k+p_k e^{is\varphi}.
```

The amplitude depends only on the rank and call count. It is the same for every projector orientation. A return outcome restores the probe and allows its registers to be discarded. The qubit carries the relative phase to the next block.

## Exact test on a known schedule

Let $`b_* = \lceil\pi/(4\theta)\rceil`$. If a block contains at least $`b_*`$ calls, the [exact one-block test](query-bounds.md) can certify the device within that block. For the case with all blocks shorter than $`b_*`$, assign each used block of length $`b_j\ge2`$ an echo with $`k_j=\lfloor b_j/2\rfloor`$. Let $`p_j=\sin^2(2k_j\theta)`$ and $`z_j(\varphi)=1-p_j+p_j e^{i\varphi}`$. The inequality $`2b_j\theta\lt \pi/2`$ implies $`0\lt p_j\lt 1/2`$. In particular $`z_j(\varphi)`$ has positive real part for $`0\le\varphi\le\pi/2`$.

Choose a collection of blocks in a prefix of the schedule for which

```math
\sum_j\arg z_j(\pi/2)\ge \pi/2.
```

The left side with a common variable $`\varphi\in[0,\pi/2]`$ is continuous and is zero initially. Choose an exact $`\varphi`$ for which the sum is $`\pi/2`$. If every probe returns, the unnormalized final qubit is

```math
\frac{1}{\sqrt2}
\left(\prod_j z_j(\varphi)|0\rangle+
\prod_j\overline{z_j(\varphi)}|1\rangle\right).
```

This state is proportional to $`|{-}\rangle`$ under the alternative and equals $`|+\rangle`$ under the null. An $`X`$ measurement therefore determines the hypothesis on the branch where every probe returned. Together with the conclusive outcomes in $`I-\Pi`$, the protocol has zero error. The conditioning in the algebra describes a branch of a complete discrimination test.

For these short blocks,

```math
\arg z_j(\pi/2)=\arctan\frac{p_j}{1-p_j}
=\Theta(p_j)=\Theta(b_j^2a),
```

with absolute constants. Indeed $`b_j/3\le k_j\le b_j/2`$ for $`b_j\ge2`$, $`\sqrt a\le\theta\le (\pi/2)\sqrt a`$, and sine is bounded below by its secant on $`[0,\pi/2]`$. The condition for the echo protocol is thus met once the sum of $`b_j^2a`$ over the selected nonsingleton blocks exceeds a universal constant. Singleton blocks and unused slots before that point are filled with calls on a separate scratch register uncorrelated with the phase qubit and probe. Every call is charged. Only the phase qubit must remain coherent across boundaries. The protocol can stop at the first conclusive decision. Under a predetermined cap, any remaining calls can instead be sent to scratch after storing that decision classically.

In the equal-length model with $`2\le B\lt b_*`$, the number of blocks used is $`O(1/(B^2a))`$, including an integer ceiling, and the worst-case cost is $`O(1/(Ba))`$ calls. For $`B\ge b_*`$, the one-block test costs $`b_*=\Theta(a^{-1/2})`$. These upper bounds and the [adaptive fixed-error converse](query-bounds.md) give the zero-error query order $`\Theta(\max\{a^{-1/2},(Ba)^{-1}\})`$ throughout $`B\ge2`$.

## The classical-record benchmark

Suppose a tester must discard all quantum systems at every boundary but may use arbitrary coherent processing inside each block. It may choose each block's test from its full classical history. For a fixed profile with $`b_j\lt b_*`$ throughout, the minimum probability of accepting the null under the alternative, subject to zero rejection under the null, is

```math
\prod_j \cos^2(2b_j\theta)>0.
```

To prove the lower bound, for each index $`j`$ define $`H_j`$ as the set of histories after block $`j`$ for which the tester's remaining continuation with identity calls accepts the null with probability one. At the last block include the terminal classical decision in the history, so $`H_m`$ is the set of accepting transcripts. The initial history is in $`H_0`$ by the zero-false-positive assumption. For any history in $`H_{j-1}`$, null evolution reaches $`H_j`$ with probability one, since a continuation acceptance probability bounded above by one must equal one almost surely if its mean is one. Treat exiting $`H_j`$ as the reject outcome of the conditional block test. The [one-block bound](query-bounds.md) gives alternative probability at least $`\cos^2(2b_j\theta)`$ of reaching $`H_j`$. The alternative projector in block $`j`$ is independent of this classical history, so the same isotropic bound applies at every such history. Multiplication gives the asserted lower bound even with adaptive or randomized choices of the block tester. Fresh Choi–Grover tests with a classical rejection record give equality. Tests that terminate early can be padded and leave their decisions fixed in the transcript.

Consequently one persistent qubit allows exact discrimination for some finite profiles of strictly subthreshold blocks where even unlimited classical memory cannot. Single blocks of length at least $`b_*`$ need no coherent memory from other blocks for an exact decision.

## Comparison when both errors can be nonzero

For the same independent subthreshold blocks, the classical-record benchmark also controls tests that permit some false alarms. For any fixed history, denote the two probability laws of the next classical record by $`\mu`$ and $`\nu`$. Their affinity is $`\int\sqrt{d\mu\,d\nu}`$, using any common dominating measure. Purify the block tester. Cauchy–Schwarz for each measurement effect bounds the affinity for a fixed projector below by the absolute overlap of the purified null and projector-dependent outputs. The square root is concave in the alternative law. Averaging over projectors and using the [spherical hybrid](query-bounds.md#optimality-against-arbitrary-adaptive-controls) therefore bounds the conditional affinity below by $`\cos(2b_j\theta)`$. The same bound applies at each shared history because the next projector is independent of it.

By factoring joint laws into a history law and a next-record law, the affinity after block $`j`$ is at least $`\cos(2b_j\theta)`$ times its previous value. Final decision processing can only increase affinity. Consequently, with false alarm $`f`$, miss $`m`$ and $`C=\prod_j\cos(2b_j\theta)`$,

```math
\sqrt{(1-f)m}+\sqrt{f(1-m)}\ge C.
```

If both errors are at most $`e\le1/2`$, the left side is at most $`2\sqrt{e(1-e)}`$. Thus every classical-record tester has maximum error at least $`(1-\sqrt{1-C^2})/2`$. This gives a finite-error benchmark for implementations of the qubit echo.

## When singletons cannot make the test exact

In the interaction picture of a padded, purified tester's known operations, the alternative evolution is a product of random unitaries $`F_j`$ associated with blocks, and the null evolution is the identity. The four facts used here are independence across blocks, access through bare calls, the isotropic law, and the same tester under both hypotheses. Independence gives

```math
\mathbb E(F_m\cdots F_1)=(\mathbb E F_m)\cdots(\mathbb E F_1).
```

For a singleton, $`\mathbb E F_j=(1-2a)I`$, regardless of the known control and the size of the tester workspace. If all blocks are singletons and $`a\lt 1/2`$, the expected overlap of any purified null output with its alternative counterpart is the strictly positive scalar $`(1-2a)^m`$. Perfect discrimination would require the alternative output to have support orthogonal to the null output and thus the overlap to vanish for almost every realization. This gives a contradiction. The same argument applies conditionally when refreshes are hidden and the all-singleton schedule has positive probability, as with a strictly positive independent refresh probability between every successive pair of calls at any finite horizon. Revealing that schedule to the analysis does not reveal it to the tester.

The argument also yields a necessary condition for a general known profile. Normalize away the nonzero singleton factors. For block $`j`$, the [block estimate](query-bounds.md) gives $`\|\mathbb E F_j-I\|\le 2b_j^2a`$. Each expected unitary is a contraction. Telescoping the remaining product then bounds its distance from the identity by

```math
2a \sum_{j:b_j\ge2} b_j^2.
```

If this is less than one, the expected overlap remains nonzero. Thus, within universal constants, the sum of squared lengths over nonsingleton blocks governs exact certification. A long block where the one-block threshold is reached also suffices directly. The [fixed-error profile bound](query-bounds.md) instead counts the squared lengths over every block. Many singleton calls can change the fixed-error conclusion while leaving perfect discrimination impossible.

## Precision and known controls

The zero-error statement uses ideal known gates, including the phase selected above. When only the echo phases are rounded, let the phase in block $`j`$ differ from its ideal value by $`\delta_j`$. The null still returns the probe and keeps the qubit in $`|+\rangle`$, because every selective phase acts trivially on $`\Phi`$. On the alternative all-return branch, the amplitude of the mistaken $`|+\rangle`$ readout is the real part of the product of the perturbed $`z_j`$. Its ideal value is zero. Each factor is a contraction and changes by at most $`p_j|\delta_j|`$. Telescoping the product bounds the unconditional miss probability by

```math
\min\left\{1,\left(\sum_j p_j |\delta_j|\right)^2\right\}.
```

The bound includes the probability that every probe returned. Generic synthesis and measurement errors need a separate budget. If each implemented operation has half-diamond distance at most $`\eta_i`$ from the specified operation, then the output decision probabilities under each hypothesis change by at most $`\sum_i\eta_i`$ by the usual hybrid bound. Exact discrimination on a specified discrete gate set requires an exact synthesis argument for the applicable controls. The query counts charge all supplied-oracle calls and do not assume native synthesis of an unknown reflection.

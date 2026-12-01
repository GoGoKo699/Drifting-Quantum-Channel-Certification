# From two reflections to a phase echo

Childs starts unstructured search from a uniform superposition and alternates a marked-subspace reflection with a reflection about that initial state. The dynamics of interest live in the plane spanned by the marked and unmarked components. Here the marked subspace is an arbitrary unknown eigenspace. The initial state is a maximally entangled probe, and a return measurement replaces the search output. [Childs §§19.1 and 19.3](anchor.md)

## Use a probe with the same weight in every orientation

Let $`\lvert\Phi\rangle=d^{-1/2}\sum_i\lvert i,i\rangle`$ be the probe and $`P`$ an arbitrary rank-$`r`$ projector on the queried system. The squared norm of its reflected component is

```math
\lVert(P\otimes I)\lvert\Phi\rangle\rVert^2
=\frac{\operatorname{Tr}(P)}{d}=\alpha.
```

Every orientation therefore has the same initial weight $`\alpha=r/d`$. The probe-side known reflection is $`R_\Phi=2\lvert\Phi\rangle\!\langle\Phi\rvert-I`$. One application of the bare gate followed by $`R_\Phi`$ gives a rotation with angle magnitude $`2\theta`$, where $`\theta=\arcsin\sqrt{\alpha}`$. For $`k`$ repeated iterations at fixed orientation the probability outside the starting ray is $`\sin^2(2k\theta)`$.

Under the identity the probe stays on its starting ray. A projection onto its orthogonal complement can therefore certify the fault. The [single-block analysis](../science/query-bounds.md) shows why an arbitrary strategy cannot increase this one-sided probability in a subthreshold block. Its spherical hybrid uses an inaccessible orientation register in the spirit of Childs §23.1. The converse for adaptive bounded-error testing instead bounds the averaged output on each block and composes those bounds across independent draws.

## Convert probe motion into a phase

An individual short block can leave the probe on its expected ray even under a fault. To extract information from that outcome, prepare a spare qubit in $`\lvert+\rangle`$. After $`k`$ rotations, apply $`e^{i\varphi}`$ to the orthogonal probe component when the spare qubit is zero and $`e^{-i\varphi}`$ when it is one. Then reverse the $`k`$ rotations and project the probe back onto $`\lvert\Phi\rangle`$. A failed return certifies the fault immediately.

On a successful return the spare qubit gains weights $`z_+`$ and $`z_-`$ on its two labels, where

```math
z_\pm = 1-q+q e^{\pm i\varphi},
\qquad q=\sin^2(2k\theta).
```

The two weights have equal magnitude. Conditional on return, the qubit retains their relative phase and the probe can be reset. The weights depend on the known rank and the number of calls, so a later block can change the subspace entirely. The inverse rotation uses another bare call at each step because the reflection is an involution. The qubit controls a known operation on the probe and never controls whether the unknown gate runs. [Phase-echo proof](../science/phase-echo.md) · [Call and control accounting](../science/resources.md)

## Six two-call blocks

Take $`d=16`$ and $`r=1`$, with six announced blocks of two calls. A fresh probe in each block and one spare qubit suffice. Here $`k=1`$, $`\theta=\arcsin(1/4)`$, and $`q=15/64`$.

Choose the known phase $`\varphi`$ so that $`\arg(1-q+q e^{i\varphi})=\pi/12`$. Its approximate value is $`1.26925`$ radians. The equation, rather than the rounded value, sets the ideal control. Every block contains one forward query and one reversed query, for at most 12 calls. If a return fails, announce a fault. If every return succeeds, the spare qubit remains $`\lvert+\rangle`$ under the identity and becomes $`\lvert-\rangle`$ under the fault, up to a global phase. The final $`X`$ measurement distinguishes these states exactly.

For independent isotropic orientations, the optimal tester that retains only classical records across blocks and permits no false positives misses with probability $`\cos^{12}(4\theta)=(17/32)^{12}`$, approximately $`5.05\times10^{-4}`$. The probability is small, yet strictly positive. This comparison grants both testers arbitrary quantum operations inside each block. It isolates the information preserved between blocks rather than counting the probe as persistent memory. [Classical-record converse](../science/phase-echo.md)

## Follow the proof across scales

The single-block argument illustrates the use of overlap in query lower bounds. Next read the [bounded-error and refresh bounds](../science/query-bounds.md) beside the [phase-echo proof](../science/phase-echo.md). Squared short-block lengths govern accumulation at constant error. Singleton blocks also contribute to bounded-error detection and have no phase-echo contribution toward exact discrimination when $`r\lt d/2`$. If geometric refresh boundaries are hidden and the refresh probability is positive, there is positive probability that every block lasts just one call. In that regime the bounded-error law remains finite, while perfect finite-query testing is impossible for $`r\lt d/2`$. [Model and theorem statements](../science/model.md)

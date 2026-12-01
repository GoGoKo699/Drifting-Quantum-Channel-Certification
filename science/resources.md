# Circuit resources and a two-call-block example

The input is one native query port that is either the identity or a known-rank reflection fault with announced blocks. The circuit outputs a classical bit. Its additional quantum memory is a label qubit that remains coherent between blocks. Within each block it also needs a fresh maximally entangled probe and local scratch.

## A complete 12-call example

Take $`d=16`$, $`r=1`$ and $`B=2`$. Then $`a=1/16`$ and $`\theta=\arcsin(1/4)`$. The single-block exact threshold is four calls. One two-call echo uses one Grover iterate, a selective phase and the reversed iterate. Its leaked weight before the phase is $`p_1=\sin^2(2\theta)=15/64`$. At an echo phase of $`\pi/2`$, the return amplitude is $`49/64+i(15/64)`$, whose argument exceeds $`\pi/12`$.

Choose the common echo phase $`\varphi`$ so that the actual argument per returned probe equals $`\pi/12`$,

```math
\varphi=\frac{\pi}{12}+
\arcsin\!\left(\frac{49}{15}\sin\frac{\pi}{12}\right).
```

Use six two-call echoes and stop early on any orthogonal probe outcome. If all probes return, measure the label in the $`X`$ basis. Under the identity the label is plus. Under the fault hypothesis its two amplitudes have arguments $`\pi/2`$ and $`-\pi/2`$, so the label is minus. The return step has this property for every projector orientation. Every result is a decision, including runs with an orthogonal outcome.

With only classical records across blocks, the best zero-false-alarm miss probability for these six blocks is $`(\cos^2(4\theta))^6=(17/32)^{12}\gt 0`$. The same comparison holds for arbitrarily many two-call blocks. The memory effect concerns perfect discrimination. Both strategies can achieve small nonzero error with finite call counts.

## Count the known operations

For $`d=2^n`$, prepare the probe with $`n`$ Hadamards and $`n`$ CNOTs between the query register and idler. To reflect about that probe, unprepare those Bell pairs, apply a phase conditioned on all bits being zero and prepare again. With $`O(n)`$ reusable clean scratch, an AND chain computes the all-zero indicator using $`O(n)`$ Toffoli gates and uncomputes it after the phase. A conditional probe phase uses the same all-zero indicator and the label qubit. The sign of the phase on the complement is determined by the label's two basis states. Inverting the echo reverses the order of gates and calls. A return test unprepares the Bell pairs and checks for the all-zero string, whose outcome is unique and leaves the label intact.

The known circuit therefore uses $`O(n)`$ elementary reversible and one-qubit gates per supplied call or per probe test, and $`O(n)`$ ephemeral qubits in total in addition to the one persistent label qubit. Those counts use an ideal tunable one-qubit phase as a primitive. At most one selective echo phase is applied per used block. Between blocks the test can discard the probe, idler and scratch. For odd block lengths it sends the one unused call through scratch before the next block. A singleton can similarly be passed by a charged scratch call. If a block alone is long enough, the one-block circuit can stop with no later calls. The oracle is a supplied operation and its physical engineering cost is a separate resource.

For non-power-of-two dimensions, the abstract query theorem uses the known state preparation for the uniform superposition on the first $`d`$ labels, followed by copying its computational-basis label. A qubit implementation can recursively split that prefix at each binary digit with rotations specified by the number of valid labels below each branch. Each split with nontrivial angle follows the path of the binary cut. Multi-controlled known rotations and their inverse suffice, with a number of known gates polynomial in $`\lceil\log_2 d\rceil`$. Unused levels stay outside the logical query port.

## Finite phase precision

Suppose the only imperfection is phase rounding. In an echo with leaked weight $`p_j`$, a phase error of at most $`|\delta_j|`$ changes its return amplitude by at most $`p_j|\delta_j|`$. The all-return miss amplitude grows by at most their sum. The miss probability is therefore bounded by $`(\sum_j p_j|\delta_j|)^2`$, clipped at one, and the identity still returns plus with certainty. On the chosen prefix, the sum of the leaked weights is bounded by a universal constant. To see this, stop at the first prefix for which the total available argument reaches a right angle. The argument from each short block is at least its leaked weight, and the last block adds at most a angle of $`\pi/4`$. Uniform echo-phase error $`\delta`$ thus gives miss probability $`O(\delta^2)`$ in this noise model, independent of the number of calls. Arbitrary state-preparation, reflection, memory and measurement errors require a budget on their total channel error. An implemented qubit test can be compared with the classical-record limit at nonzero errors by using the [affinity bound](phase-echo.md#comparison-when-both-errors-can-be-nonzero). [Precision proof](phase-echo.md#precision-and-known-controls)

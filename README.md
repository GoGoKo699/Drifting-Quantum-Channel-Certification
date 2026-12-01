# Drifting Quantum Channel Certification

**Can a tester identify a gate fault exactly when the faulty subspace changes?** A single qubit kept coherent across blocks suffices. In each block, a phase echo turns an unknown rank-$`r`$ reflection into a known phase on that qubit whenever the probe returns. A failed return already certifies the fault.

The tester receives ordinary calls to a $`d`$-dimensional gate. Under the null it is the identity. Under the alternative it is $`I-2P`$, with $`P`$ an unknown rank-$`r`$ projector that stays fixed for each announced block of $`B`$ calls. The known parameters obey $`1\le r\le d/2`$. Count every call, including padding.

```math
Q=\Theta\!\left(\max\left\{\sqrt{d/r},\frac{d}{rB}\right\}\right).
```

The bound gives the optimal constant-error cost for every $`B\ge 1`$. For $`B\ge 2`$, a tester with one persistent qubit attains the same order with **zero error**, uniformly over projector sequences fixed independently of the tester. The two quantum memory regimes use the same coherent controls and workspace inside each block.

| Access between blocks | Guarantee |
| --- | --- |
| One persistent qubit | Exact certification with enough blocks of length $`B\ge 2`$. |
| Classical records only | If $`2B\arcsin\sqrt{r/d}\lt \pi/2`$, every finite test with zero false alarms has positive miss probability under independent isotropic refreshes. |
| Only singleton blocks | If $`r\lt d/2`$, even arbitrary quantum memory leaves positive miss probability for every finite test with zero false alarms. |

## Run the phase echo

1. Prepare a maximally entangled probe and retain the label qubit in the plus state. In each usable block, alternate the supplied gate with a known reflection about the probe state.
2. Apply opposite known phases on the two label branches to the probe component orthogonal to its initial state. Reverse the alternating sequence using the same gate calls. Test whether the probe returned. An orthogonal outcome identifies the fault immediately.
3. Choose the echo phase from the announced block profile. Under the identity the label stays in the plus state. Under the alternative each returned probe contributes a phase independent of the orientation of $`P`$. At total phase $`\pi/2`$, measure the label in the plus/minus basis to identify the fault even if all probes returned.

[Construction, exact memory bound and finite-precision estimate](science/phase-echo.md) · [Worked example and circuit costs](science/resources.md)

## Read and reproduce

- [Scientific account](science/README.md) leads from the model through the arbitrary-memory converse and the phase-echo proof.
- [Learning route](learning/README.md) connects the construction to Childs's lecture notes and the 30 project milestones.
- [Verification](verification/README.md) gives a command and explains the finite numerical checks.
- [Related work](references/RELATED_WORK.md) credits static certification, exact channel discrimination and noisy search.

The exact result uses ideal known operations and announced block boundaries. Under hidden geometric refreshes, constant error remains attainable at a rate set by the refresh probability. Exact certification can fail even with arbitrary memory. [Model and scopes](science/model.md) · [Hidden-refresh proof](science/query-bounds.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

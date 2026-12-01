# Scientific account

A static gate error can be amplified coherently. A changing error subspace raises a different question. Can a coherent tester combine evidence across changes even if it has no information about their orientations? For rank-constrained reflections, each within-block echo adds a deterministic phase on a single memory qubit conditional on the return of a maximally entangled probe. A failed return already detects the fault.

| Question | Account |
| --- | --- |
| What changes at a boundary, and which operations and calls does the tester get? | [Model and guarantees](model.md) |
| What is the best block test, and how much can arbitrary adaptive memory help at constant error? | [Query bounds](query-bounds.md) |
| Why does one retained qubit permit a perfect decision with subthreshold blocks? | [Phase-echo construction and memory converse](phase-echo.md) |
| What does a complete small test look like, and what does it cost? | [Worked example, known gates and precision](resources.md) |
| Which pieces are inherited and which tasks differ from nearby work? | [Related work](../references/RELATED_WORK.md) |
| How can the finite algebra and numerical instances be checked? | [Verification](../verification/README.md) |

Start with the single-block calculation to see why every projector of a given rank has the same overlap with the Choi probe. The adaptive block bound then explains why even unrestricted cross-block coherence cannot improve the constant-error query order. The echo construction uses that same overlap as an orientation-independent phase, which changes whether a finite run can have both errors exactly zero.

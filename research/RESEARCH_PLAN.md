# Research plan

The objective is to develop and scientifically validate a framework for theoretical glycan fragment generation and experimental MS/MS spectrum prediction. Define the inputs, outputs, and evidence requirements for each capability before implementation.

| Phase | Scientific scope | Status and exit evidence |
|---|---|---|
| 0 | Repository and reproducible environment | Infrastructure baseline recorded in [PROGRESS.md](../PROGRESS.md). |
| 1A | Initial scientific research and recovery | Four-page PDF and nine reconstructed deliverables plus manifest were audited. The original detailed Markdown and search logs remain unavailable. [Correction register](PHASE1A_SCIENTIFIC_REVIEW.md) |
| 1B | Independent review, mathematical references and study design | Owner approved the V0.1 theoretical development scope, the six-record feasibility pilot and engineering gates on 1 December 2026. This handoff records the decision and method. [Approval record](APPROVAL_CHECKLIST.md) |
| V0.1 engineering | In a future implementation task, build the exact-mass and candidate operations described below | Require exact elemental formulas, all applicable independent fixtures to pass, deterministic witness/ambiguity handling, and absolute errors ≤1e-6 Da for mass and ≤1e-6 Th for m/z. Software conformance remains untested. [Independent cases](../methodology/REFERENCE_TEST_CASES.md) |
| Future experimental evaluation | Compare the witnessed candidate set with the composition baseline on newly qualified independent measurements | Proposed criteria may be recorded prospectively. Confirmatory evaluation requires an eligible independent dataset and separate owner approval. [Validation protocol](../methodology/VALIDATION_PROTOCOL.md) |

## Approved V0.1 profile

Use native, free, reducing, unreduced and underivatized glycans. Hex, HexNAc and dHex are the initial mass classes. Calculate exact elemental formulas, neutral monoisotopic masses and singly protonated positive precursor/product m/z. For composition inputs, enumerate all proper nonempty subcompositions. For a rooted structure, generate B/Y candidates from each single glycosidic bond cut, identify its retained nodes and preserve every isobaric alternative. [MVP specification](../methodology/MVP_SPECIFICATION.md) · [Design](../methodology/ALGORITHM_DESIGN.md)

Only MassBank MSJ04433–MSJ04438 are approved for development-only feasibility under their documented permissions. The six spectra are one linear maltotriose standard at six energies. They cannot provide independent branched-glycan validation. Keep all related copies outside a confirmatory holdout. [Dataset evidence](DATASET_FEASIBILITY.md)

## Deferred investigations

Cross-ring fragmentation, full C/Z output, additional adduct/charge profiles, occurrence machine learning, relative-intensity prediction, original GlycoNote integration and claims of experimentally validated spectrum prediction require future decisions. Published or archived work on these questions is context for research. The next engineering task can use the approved scope and fixtures. This handoff supplies documentation only. [Decisions](DECISIONS.md) · [Codex handoff](HANDOFF.md)

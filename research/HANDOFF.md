# Research handoff

## Current phase and completed work

Phase 0 covers infrastructure. The repository now has research governance, documentation templates, a Python package scaffold, a dependency lock, and the preserved environment smoke suite. See [PROGRESS.md](../PROGRESS.md) for check results.

## Pending scientific questions and required evidence

ChatGPT Work should identify primary sources for proposed fragment definitions, acquisition conditions, and any chemical assumptions. Provide verified citation details, the relevant evidence, scope and limitations, and any disagreements. Identify candidate datasets and supporting acquisition metadata, reference-label provenance, and usage terms. Track unresolved questions in [RESEARCH_GAPS.md](RESEARCH_GAPS.md).

## Proposed next experiments

Pending human approval, identify a small permission-cleared dataset and inventory acquisition metadata and label quality. Prepare independently calculated examples for the approved mass conventions and define baselines and evaluation criteria before any benchmarking.

## Implementation and validation status

The Python package contains an initialization file. The smoke suite checks environment functionality. Scientific validation remains pending. [Validation protocol](../methodology/VALIDATION_PROTOCOL.md)

## Known blockers

The project requires primary-source review, dataset and software permission checks, and approval of chemical scope and validation design. Some scientific website requests were previously reported to return HTTP 403. See the [environment guide](../environment/README.md) for the available details.

## Exchange and human approvals

Each handoff should identify the task, date, author, repository revision, evidence or artifact links, next owner, and decisions requested.

- ChatGPT Work provides literature evidence, proposed hypotheses, experimental protocols, and scientific review feedback.
- Codex returns implementation decisions, exact test commands and outcomes, blockers, experiment configuration and outputs, and questions requiring review.
- Obtain human approval for scientific hypotheses and validation protocols before applying them, for restricted data or software use where permission is required, and for changes to previously approved research decisions. Merge approval follows repository review.

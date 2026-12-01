# Decisions

| Decision | Rationale |
| --- | --- |
| Store the existing smoke suite and hashed dependency lock in this repository | Let reviewers audit the environment checks and dependency pins alongside the research records. |
| Keep Phase 0 focused on infrastructure | Scientific choices require literature evidence and review before implementation. |
| Keep raw data and generated outputs out of Git by default | Protect restricted inputs and allow deliberate review before sharing derived artifacts. |

For future decisions record the date, owner, evidence, approval, and any decision superseded.

## Phase 1B owner decisions, 1 December 2026

**Decision authority.** Reverse-GlycoNote project owner, written “Phase 1B — Owner Approval and GitHub Research Handoff.” This record supersedes the Phase 0 and pre-approval Phase 1B pending status for the items expressly approved below. Scope approval, implementation, and experimental validation are separate milestones. [Approval checklist](APPROVAL_CHECKLIST.md) · [Source attestations](../PROGRESS.md#source-package-verification)

| ID | Disposition | Decision, evidence and consequence |
|---|---|---|
| 1B-01 | Approved scientific scope | Native, free, reducing, unreduced, underivatized glycans with Hex, HexNAc and dHex. Compute exact elemental composition and monoisotopic mass with a singly protonated positive precursor and singly protonated positive fragment. [Chemistry](../methodology/MASS_FORMULAS.md) |
| 1B-02 | Approved candidate generation | Use exhaustive proper-subcomposition enumeration as the baseline. With an identified reducing root, cut one glycosidic bond at a time and generate B/Y formulas with the cut edge and retained node identities. Preserve all isobaric alternatives and make output deterministic. [Specification](../methodology/MVP_SPECIFICATION.md) |
| 1B-03 | Approved engineering acceptance | Require exact elemental formulas, complete agreement with applicable independently derived fixtures, deterministic behavior and absolute mass or m/z error at most 1e-6 Da or 1e-6 Th, respectively. Reference-only chemical examples and rejection cases do not authorize other production outputs. Future implementation must produce its own test evidence. [Frozen cases](../methodology/REFERENCE_TEST_CASES.md) |
| 1B-04 | Approved six development-only feasibility records | MassBank MSJ04433–MSJ04438 represent one commercial maltotriose structure and six CID energies. Use them with the record's CC BY attribution and provenance, under the documented permissions. They are ineligible as an independent branched-glycan benchmark. The other inventories and original GlycoNote annotations confer no independent experimental truth. [Pilot and permissions](DATASET_FEASIBILITY.md) |
| 1B-05 | Prospective criteria recorded, confirmatory evaluation pending | The proposed cohort size, comparisons, chance controls, uncertainty intervals and effect thresholds are preserved for prospective review. An eligible independently evidenced dataset and separate owner approval are required before confirmatory evaluation. [Protocol](../methodology/VALIDATION_PROTOCOL.md) |
| 1B-06 | Deferred | Cross-ring fragmentation, full C/Z output, additional adduct and charge profiles, fragment occurrence ML, relative-intensity prediction, integration with the original GlycoNote implementation, and claims of experimentally validated spectrum prediction. Prior art and chemical arithmetic do not establish performance. [Scientific review](PHASE1A_SCIENTIFIC_REVIEW.md) |
| 1B-07 | Authorized GitHub handoff | Transfer the eleven English research files and update the governance records on the dedicated branch for human PR review. Scope of this action excludes algorithm implementation, raw or restricted data, credentials, third-party full-text publications, upstream changes and automatic merge. [Handoff](HANDOFF.md) |

# Phase 1B handoff to the project owner and Codex

**Owner decision, 1 December 2026.** The limited V0.1 theoretical mass and B/Y candidate specification, its deterministic engineering gates, and development-only use of six maltotriose spectra are approved. Confirmatory evaluation requires an eligible independent dataset and separate approval. This handoff transfers specifications for a future implementation task. [Decision record](DECISIONS.md)

A claim of being first to predict spectra from free-glycan structures is contradicted by GlycoGym. The opportunity worth testing is whether exact, witnessed chemistry and known acquisition conditions add value on independent measurements. [Scientific review](PHASE1A_SCIENTIFIC_REVIEW.md) · [GlycoGym primary manuscript](https://www.mlsb.io/papers_2025/132.pdf)

## Revision and review status

| Item | State at handoff, 1 December 2026 |
|---|---|
| Shared repository | main `ae80ce4627248d454a2b208121d89b155b22ae51`. Phase 0 records 24 environment smoke tests, 5.76 s, Python 3.12.14. The repository handoff uses the eleven English files in the verified Phase 1B source package. [Package hashes and transfer changes](../PROGRESS.md#source-package-verification) |
| Original reference | Read-only `db3a9458c990ceeb367679e758d8b39402b8d172`. MS2 script, example parameters, manual, original MGF and workbook audited. No executable run; no license file found. |
| Phase 1A recovery | All nine reconstruction files + manifest inspected against the four-page PDF. Nine hashes match. The missing original Markdown, detailed search decisions and ACS supplement remain unresolved. |
| Chemistry | Seven free/residue formulas, neutral water/end bookkeeping, H versus proton, sodium and charge controls, four single-cleavage series and elemental conservation derived and frozen independently. |
| Evidence | Five named resources audited, real peak files/workbooks examined, six-energy maltotriose standard identified, and a whole-file cross-source duplicate proven. No benchmark score or model was generated. |
| Authorization | The owner approved the V0.1 profile, applicable engineering fixtures and tolerances, and six spectra under their permissions for development-only feasibility. The present task authorizes a documentation branch and pull request. Confirmatory evaluation, implementation in this handoff, and merge remain outside this action. |

## Engineering requirements for the next implementation task

1. Read the shared governance files at the revision approved by the owner. Keep the project Python 3.12 environment, pinned dependencies and independent fixtures. Preserve the existing smoke suite. Use `.venv/bin/python -m pytest` for future test runs and distinguish environmental checks from scientific assertions.
2. Define an integer elemental ledger and explicit ion/end chemistry profiles. Use a proton mass of 1.0072764665789 u. For a native free tree add one water to the sum of residue vectors. For positive charge $q$, use $(M+qp)/q$. Use the general arithmetic examples as reference controls. Limit public precursors and products to singly protonated positive ions. Full C/Z, additional adducts and other charge profiles are deferred.
3. Implement the two modes described in the specification. A composition gets all proper bounded count vectors and both terminal mass conventions, with topology absent. A structure gets exactly two B/Y witnesses per edge under the one-proton profile. Each witness identifies the retained component and reducing-root orientation. Preserve all isobaric alternatives; no artificial peak intensities or occurrence scores.
4. Match units, signed-charge handling, errors, boundary inclusion and provenance exactly as specified. Make exports deterministic and include the profile, constants version, input revision and rejection reasons. Independent per-spectrum matching is a later experimental interface.
5. Use frozen literals. For Hex3HexNAc2, neutral C34H58N2O26 has 910.32777998702 Da, [M+H]+ 911.3350564535989 Th, [M+2H]2+ 456.1711664600889 Th. For Gal–GlcNAc at +1, B is 163.0600998867 Th and Y is 222.0972136719 Th. Test the differing witnesses of branched and linear equal-composition trees, positional isobars, negative inputs, one-to-one matching and the charge-partition counterexample. Do not regenerate test expectations from production code.
6. Report exact integer formulas and 100% fixture agreement, ≤$10^{-6}$ Da or Th absolute error, edge counts, and all unsupported-input outcomes. Freeze comparison-tool versions and explain neutral/ionic offsets before claiming parity. Document failures and version changes.

[Input/output requirements](../methodology/MVP_SPECIFICATION.md) · [Exact equations](../methodology/MASS_FORMULAS.md) · [Algorithm and schema](../methodology/ALGORITHM_DESIGN.md) · [Independent test cases](../methodology/REFERENCE_TEST_CASES.md)

## What can be done with the available data

- **Approved development-only pilot.** The six MassBank MSSJ records MSJ04433–MSJ04438 may be used for feasibility under the CC BY terms declared in each record, with attribution to Atsushi Yamamoto and the source. They represent one linear parent and are ineligible as an independent branched-glycan benchmark. They span 10–60 V CID on one SCIEX X500R QTOF and one commercial structure. Preserve experiment units and label provenance. Isomaltose has unspecified energy units; lactose has separate noncommercial/share-alike terms. The approval covers only the six maltotriose spectra. None of these sources supplies confirmed edge annotations for this pilot.
- **Compatibility and leakage.** The original 2,839-scan GlycoNote MGF is an exact title-prefix rewrite of the MassIVE brain HCDFT file. Keep both plus related acquisition groups together. GlycoNote labels are provisional. CandyCrunch, GlycoGym and other derivative sources require original-study tracing before use.
- **Different chemistry.** The dated UniCarb MSP contains negative ions. GPST000424 has reduced, negative, ion-trap CID glycans. GPST000611 has traceable standards but includes labeled reducing ends and in-source ion-mobility workflows. A separate profile and validation design would be necessary.
- **Confirmatory comparison.** Reserve an independent held-out panel with qualifying parent and fragment evidence. The proposed gate needs ≥20 evaluable independent structures across ≥2 independent studies/labs. Use candidate reduction, paired independent-ion recall and excess over chance jointly; thresholds and denominators must be approved and locked before testing. A missing qualified cohort is reportable as a feasibility limitation.

[Download manifest and permissions](DATASET_FEASIBILITY.md) · [Pre-evaluation protocol and uncertainty](../methodology/VALIDATION_PROTOCOL.md)

## Handoff record and remaining decisions

ChatGPT Work supplies literature/evidence review, the chemistry oracle and study design. Codex owns any approved software, data processing, testing, statistical analysis and reproducibility artifacts. The project owner controls acceptance of scope and data, implementation authorization and GitHub publication. Approval of these documents is a decision separate from validation of the future software.

The next scientific dependency is independent, chemically matched evidence for branched glycans and their product groups. Record study provenance, acquisition settings, parent and fragment evidence, permissions and split boundaries before requesting confirmatory approval. Empirical thresholds remain proposed. Original Deep Research Markdown and search logs, the full GlycoNote supplementary methods and some raw-to-annotation lineage remain unresolved. The archived review and evidence log retain their pre-approval wording as part of the Phase 1A correction record. [Owner decisions](DECISIONS.md) · [Transfer and verification](../PROGRESS.md#source-package-verification)

Cross-ring fragmentation, full C/Z output, additional adduct/charge profiles, occurrence learning, relative-intensity prediction, original GlycoNote integration and claims of experimentally validated spectrum prediction are deferred. Keep raw spectra and third-party full texts outside Git.

[Owner approval checklist](APPROVAL_CHECKLIST.md) · [Claim-by-claim evidence and corrections](EVIDENCE_VERIFICATION_LOG.md) · [Verified references](REFERENCES.bib)

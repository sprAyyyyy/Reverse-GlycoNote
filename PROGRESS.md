# Progress

## 1 December 2026 · Phase 1B scientific review and owner approval

The owner approved the limited V0.1 theoretical mass and B/Y candidate specification, the independent engineering fixtures and acceptance limits, and six maltotriose spectra for development-only feasibility. The review branch starts at main `ae80ce4627248d454a2b208121d89b155b22ae51`. This documentation handoff records no software-test or experimental-performance result. [Decisions](research/DECISIONS.md) · [Codex handoff](research/HANDOFF.md)

The Phase 1A PDF and reconstructed ZIP were compared document by document. All nine of the reconstructed files matched their input manifest. The original detailed Markdown and search logs remain unavailable. The preserved correction register covers relevant positive and negative results, including GlycoGym’s forward spectrum task, the 2,839-scan GlycoNote/MassIVE duplicate, the actual UniCarb MSP count and the availability and distinct chemistry of GPST000611. Historical recommendations in the scientific review and evidence log describe the time of the audit. Current authority is recorded in the approval checklist. [Corrections](research/PHASE1A_SCIENTIFIC_REVIEW.md) · [Evidence log](research/EVIDENCE_VERIFICATION_LOG.md) · [Current approvals](research/APPROVAL_CHECKLIST.md)

### Source package verification

`Reverse-GlycoNote_Phase1B.zip` has 114,692 bytes and SHA-256 `9847f62df5661903801a18d549f3d0d0739e19caddf67f09faca5e85cb7ca48f`. All 14 members passed CRC and all 13 entries in `SHA256SUMS.txt` matched. The transfer uses the eleven individual English files, which already contain repository-relative document links. The Chinese summary, consolidated backup and package checksum manifest are distribution files. The table records both SHA-256 digests for every transfer. All corrective findings in the scientific evidence, all fixture values, and the bibliography are preserved.

| Source member and repository path | Source SHA-256 | Repository SHA-256 | Transfer disposition |
|---|---|---|---|
| [methodology/ALGORITHM_DESIGN.md](methodology/ALGORITHM_DESIGN.md) | `cd56f2105ed15e50994773394ec60294a5da605380822ce3315296f845295cdc` | `d69df1f5fa5a37d3185bdb9f8cc072d571f8e85aa53dee6eaf8f3fdb6a7451b0` | Updated design status and clarified the separate approval needed for a confirmatory cohort. |
| [methodology/MASS_FORMULAS.md](methodology/MASS_FORMULAS.md) | `24cf78b7b993974ccd757311dfe4aeec2bac569e694f9d3111409d0fbc9c8cd5` | `f63470245a8b1ee24f844123738234c95f2d82cea3ebf02d7de77aa52c173e71` | Version heading and ion-profile status distinguish approved V0.1 from reference-only chemistry. |
| [methodology/MVP_SPECIFICATION.md](methodology/MVP_SPECIFICATION.md) | `9463efb362fc97b89a2279c224d70475a69092712cd69dcf4fce6f5c9424ac24` | `a535bd00f9e1fa900226e4a4f51b541d5e96d0cbc006b1477e01b5e4160579ae` | Recorded the approved profile, six-record feasibility boundary and separate empirical gate. |
| [methodology/REFERENCE_TEST_CASES.md](methodology/REFERENCE_TEST_CASES.md) | `7bc7db7bdf8e3a0efb6a87a255588db1c33e82a0d3c1f048935065a0a22e68d5` | `7bc7db7bdf8e3a0efb6a87a255588db1c33e82a0d3c1f048935065a0a22e68d5` | Byte-for-byte copy. |
| [methodology/VALIDATION_PROTOCOL.md](methodology/VALIDATION_PROTOCOL.md) | `9db8c33682de43494d4bd324c987386d2c6860cd5f4282b2242ea1ed2775d386` | `e8f9608030d4f5d1c67a1d79a0f3b0b553b4b59b790d04603c5809ba32ea5250` | Marked section 1 approved, sections 2–6 prospective and section 7 deferred. Limited pilot authorization to six records. |
| [research/APPROVAL_CHECKLIST.md](research/APPROVAL_CHECKLIST.md) | `dab6e92ece376273e4973bff9f8b8ce522797ab9702109a3ba9cc47e336dc0d4` | `d89d83d25313c0a3e2a19b722eb78a5de548e6e6b3d07c4b8c782df453aa4894` | Added the owner disposition for each of the eleven historical recommendations and replaced the pending sign-off. |
| [research/DATASET_FEASIBILITY.md](research/DATASET_FEASIBILITY.md) | `016015b2884cd06053e5890da60715d1d802fb7cc9499567e55746546d52bf5c` | `016015b2884cd06053e5890da60715d1d802fb7cc9499567e55746546d52bf5c` | Byte-for-byte copy. |
| [research/EVIDENCE_VERIFICATION_LOG.md](research/EVIDENCE_VERIFICATION_LOG.md) | `93a03b26d142315863d95d5ca07fd7f28d40074d7f02ee5710a640508f40bf2e` | `93a03b26d142315863d95d5ca07fd7f28d40074d7f02ee5710a640508f40bf2e` | Byte-for-byte copy. |
| [research/HANDOFF.md](research/HANDOFF.md) | `60317b6d81ccf26d3eab6f2257b2eafa553d2338bb4a440e3a681c1e92c72b9b` | `f39ecae247e7915e1276146ea5e857e3e00a8818ebf901e15c6386eebd7006ef` | Recorded the owner’s decision, pilot restrictions, prospective thresholds, deferred work and current implementation handoff. |
| [research/PHASE1A_SCIENTIFIC_REVIEW.md](research/PHASE1A_SCIENTIFIC_REVIEW.md) | `0d1f989da7ec3b9f5dd1bd6c13a9f19ebb4b883840dc9a2c98fa200a0fb9b3d6` | `0d1f989da7ec3b9f5dd1bd6c13a9f19ebb4b883840dc9a2c98fa200a0fb9b3d6` | Byte-for-byte copy. |
| [research/REFERENCES.bib](research/REFERENCES.bib) | `4c61ae74c3795a0c1da429b81539e03a506921dd4e657ad8a7901c2b9f8418b4` | `4c61ae74c3795a0c1da429b81539e03a506921dd4e657ad8a7901c2b9f8418b4` | Byte-for-byte copy. |

The three governance changes outside the eleven source members are this progress entry, the approved roadmap in [RESEARCH_PLAN.md](research/RESEARCH_PLAN.md), and the dated owner record in [DECISIONS.md](research/DECISIONS.md). To reproduce a row, hash the uncompressed ZIP member and the repository blob bytes (UTF-8, LF) with SHA-256.

## December 1, 2026 · Phase 0

- Added research governance, planning and evidence templates, methodology placeholders, and a Python package scaffold.
- Preserved the published workspace's hashed dependency lock and 24 smoke tests. All 24 passed in 5.76 seconds under Python 3.12.14. The earlier environment run passed all 24 in 9.74 seconds.
- `pip check` reported no broken requirements. Read access to the original GlycoNote GitHub repository succeeded. The ACS article route returned a proxy CONNECT 403. See the [environment guide](environment/README.md).
- Scientific scope, dataset selection and permissions, hypotheses, algorithms, and validation remain pending. See the [handoff](research/HANDOFF.md) for evidence and approvals required before implementation.

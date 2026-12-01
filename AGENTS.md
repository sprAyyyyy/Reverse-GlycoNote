# Research engineering instructions

## Scientific integrity

- Never fabricate citations, experimental data, test results, or scientific conclusions.
- Distinguish established facts, hypotheses, simulations, and experimentally validated findings.
- Document all mathematical formulas, chemical assumptions, units, and limitations.
- Do not equate theoretical fragment enumeration with experimental spectrum prediction.
- Do not infer a unique glycan structure from composition alone.
- Do not claim research novelty without a verified literature review.
- Treat original GlycoNote annotations as provisional reference labels. Independent ground truth requires separate evidence.
- Verify scientific claims against primary sources.
- Record unresolved scientific questions and disagreements.

## Development standards

- Use the existing Python 3.12 virtual environment. Run Python with `.venv/bin/python` and tests with `.venv/bin/python -m pytest`.
- Avoid unnecessary dependency reinstalls and maintain reproducible dependency specifications.
- Use modular Python code, type hints, docstrings, and explicit input validation.
- Write unit tests for all scientific calculations. Include independent reference calculations and negative cases.
- Use deterministic random seeds where applicable.

## Experimental validation

- Record dataset provenance, acquisition conditions, inclusion criteria, and preprocessing. Preserve original experimental data.
- Prevent leakage among training, validation, and test datasets.
- Compare proposed methods against meaningful baselines. Report negative results and uncertainty.
- Distinguish environment smoke tests from scientific validation.
- Report precision or recall only when appropriate reference labels exist.
- Never invent fragment intensities or fabricate performance improvements.

## Research collaboration

Before beginning each research task, inspect these files.

- [AGENTS.md](AGENTS.md)
- [PROGRESS.md](PROGRESS.md)
- [Research plan](research/RESEARCH_PLAN.md)
- [Handoff](research/HANDOFF.md)
- [Decisions](research/DECISIONS.md)
- [Validation protocol](methodology/VALIDATION_PROTOCOL.md)

ChatGPT Work provides literature reviews, scientific hypotheses, experimental protocols, and scientific review feedback. Codex documents implementation decisions, test results, blockers, experimental outputs, and questions requiring scientific review. Record proposed changes to approved hypotheses or validation protocols and obtain approval before applying them.

## Repository and data governance

- Never modify the original GlycoNote repository.
- Verify third-party software licenses and dataset usage permissions. Independently implement algorithms where source-code reuse is unauthorized.
- Never commit credentials, virtual environments, unpublished laboratory data, or restricted datasets.
- Use separate development branches and pull requests. Do not automatically merge pull requests into `main`.

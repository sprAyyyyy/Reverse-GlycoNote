# Cloud environment

Verified on December 1, 2026 using the latest published Reverse-GlycoNote Cloud configuration (version ID suffix `cecfgver_6b0f28e040948194beea12b9074e2cb5`). The runtime uses Linux x86_64, CPython 3.12.14, and pip 25.0.1. The project interpreter is `.venv/bin/python`. The default shell Python could import NumPy, pandas, and SciPy but did not have glypy, pyteomics, or pytest.

| Dependency | Verified version in .venv |
| --- | --- |
| numpy | 2.5.5 |
| pandas | 3.1.2 |
| scipy | 1.18.1 |
| glypy | 1.0.17 |
| pyteomics | 5.0.2 |
| pytest | 9.2.0 |

The full set of pinned environment dependencies and hashes is in [requirements-linux-x86_64-py312.lock](requirements-linux-x86_64-py312.lock), copied from the published workspace. It targets CPython 3.12 on Linux x86_64. Keep the existing environment if available. To provision an already-created Python 3.12 virtual environment on the target platform when needed, use:

```bash
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r environment/requirements-linux-x86_64-py312.lock
```

Fresh installation from the preserved lock was outside this verification. The existing environment passed `pip check`.

## Environment smoke tests

The prior cloud verification passed all 24 tests in 9.74 seconds. The same [smoke suite](../tests/test_environment.py) passed all 24 tests from the repository in 5.76 seconds. Put the virtual environment first on PATH so the notebook kernel subprocess also resolves the project interpreter.

```bash
PATH="$PWD/.venv/bin:$PATH" .venv/bin/python -m pytest -q -p no:cacheprovider
```

These tests exercise imports, numeric and model-fitting libraries on synthetic inputs, spreadsheet and plotting support, glycan mass and spectrum file libraries, and notebook kernel startup. Scientific validation is pending.

## Network access

The cloud runtime enforces restricted egress. Git read access to both Reverse-GlycoNote and the original GlycoNote repository succeeded. Earlier HTTP 403 reports for scientific websites did not specify exact URLs. The Phase 0 shell recheck observed:

| Endpoint | Result |
| --- | --- |
| PubMed record 37194568 | HTTP 203. Article content was not verified by this probe. |
| PubMed Central, Europe PMC, and EMBL-EBI home pages | HTTP 200 |
| ACS article DOI route for 10.1021/acs.analchem.3c00083 | HTTPS CONNECT rejected with HTTP 403. No publisher response was reached. |

These are endpoint-specific observations. Full text and dataset download access remain unverified.

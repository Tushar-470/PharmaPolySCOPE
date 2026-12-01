# Contributing to PharmaPolySCOPE

Welcome! **PharmaPolySCOPE** (created and maintained by **Tushar Mathapati**, ORCID [`0009-0001-8566-7589`](https://orcid.org/0009-0001-8566-7589)) is an open-source, drug- and polymer-agnostic computational platform for amorphous solid dispersion (ASD) carrier screening.

We warmly welcome contributions from pharmaceutics researchers, physical chemists, cheminformatics engineers, and scientific software developers!

## Ways to Contribute

1. **Add Curated Reference APIs or Polymer Profiles**: Contribute literature-backed physicochemical parameters (DSC $T_g$, He-pycnometry true density, Hansen Solubility Parameters, and SMILES) with DOIs or supplier CoAs.
2. **Extend Thermodynamic or Solution-State Modules**: Propose validated kinetic/dissolution predictors, COSMO-RS adapters, or Kwei $q$-parameter extensions while keeping the core Variable-K SP-PRP-TOPSIS engine pure and reproducible.
3. **Improve Documentation, Tutorials, & UI/UX**: Add worked examples, Jupyter notebooks, bug reports, or test coverage.

## Architectural & Scientific Integrity Rules

Before opening a pull request, please verify:

- **Preserve Immutable v1.5 Baseline Files**: Never modify files tracked under `tests/v2/v15_golden_hashes.json` or the 7 files in `tests/v2/v15_shared_compatibility_manifest.json`.
- **Keep `src/asd_mcda/v2/` Isolated**: Modules under `src/asd_mcda/v2/` must maintain zero imports from legacy `v1.5` orchestration packages (`test_zero_v15_import_dependencies`).
- **No Silent Physical Fallbacks**: Missing density, $T_m$, or HSP fields must never be silently replaced by another drug's values (`test_no_silent_fallbacks.py`).
- **Pre-Experimental Scientific Framing**: Keep output interpretations honest—computational ranks and $P(\text{top-1})$ quantify model-space decision robustness, not experimental solubility or in vivo performance.

## Local Development Workflow

```bash
# 1. Clone and create environment
git clone https://github.com/Tushar-470/PharmaPolySCOPE.git
cd PharmaPolySCOPE
pip install -r requirements-dev.txt
pip install -e .

# 2. Verify CLI & Dataset Integrity
pharmapolyscope --version
python scripts/validate_final_dataset.py

# 3. Run Automated Tests
pytest tests/v2/ tests/web/ tests/unit/ tests/test_pharmapolyscope_cli.py tests/test_report_generator_integrity.py tests/test_full_screening_pdf_report.py tests/test_input_generator_adapter.py -v

# 4. Build Frontend Dashboard (if editing frontend/)
cd frontend && npm ci && npm run build
```

## Pull Request Checklist

- All existing and new tests pass with clean `git status`.
- Docstrings and scientific assumptions are documented accurately.
- New APIs or polymer CSVs include primary provenance metadata.

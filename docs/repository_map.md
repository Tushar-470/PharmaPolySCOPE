# Repository Directory and Architectural Map

**Platform**: PharmaPolySCOPE (Pharmaceutical Polymer Screening and Computational Optimization Platform)  
**Active Release**: `v2.0.0` (Variable-K SP-PRP-TOPSIS; immutable reference baseline `v1.5.0-FOUR-CRITERION-FREEZE`)  
**Developer Attribution**: Developed by Tushar Mathapati ([ORCID: 0009-0001-8566-7589](https://orcid.org/0009-0001-8566-7589))  

---

```text
PharmaPolySCOPE/
├── README.md                                  # Generalized master guide, equations, CLI/API/UI & benchmarks
├── CHANGELOG.md                               # Release history (v1.0.0 → v2.0.0)
├── CITATION.cff                               # Machine-readable academic citation metadata
├── .zenodo.json                               # Zenodo DOI archival metadata
├── llms.txt                                   # Concise AI/LLM discovery guide
├── LICENSE                                    # MIT Open Source License
├── CONTRIBUTING.md / CODE_OF_CONDUCT.md / SECURITY.md
├── Dockerfile / docker-compose.yml            # Containerized deployment (FastAPI + built React UI)
├── pyproject.toml                             # Python packaging & CLI entrypoints (pharmapolyscope, asd-mcda)
├── requirements*.txt                          # Core, dev, and web runtime dependencies
├── start_app.py / run_app.bat                 # Local-first web application launcher
│
├── src/asd_mcda/                              # Core Scientific Python Package
│   ├── pharmapolyscope_cli.py                 # Generalized CLI for ANY drug JSON & polymer CSV
│   ├── v2/                                    # Active Variable-K SP-PRP-TOPSIS Engine & UQ/SA
│   ├── cli.py                                 # Frozen v1.5 legacy CLI runner
│   ├── compatibility/                         # HSP, Flory–Huggins, Gordon–Taylor models (v1.5 shared)
│   ├── descriptors/                           # 2D RDKit structural descriptors (v1.5 shared)
│   ├── drug/ & polymer/                       # Immutable Drug & Polymer/PolymerLibrary dataclasses
│   └── [orchestrator, integration, mcda, ...] # Frozen v1.5 modules (SHA-256 verified)
│
├── backend/                                   # FastAPI REST Backend + Drug-Agnostic PDF Report Generator
├── frontend/                                  # React 18 + TypeScript + Vite Dashboard (src/ + dist/)
├── data/                                      # Verified N=8 polymer CSV/JSON & core DRG-0001/0002 profiles
├── templates/                                 # Input templates (custom API JSON, polymer CSV, 4x4 AHP JSON)
├── examples/                                  # Quickstart Python/CLI scripts & Google Colab notebook
├── paper/                                     # JOSS-style software paper (`paper.md`, `paper.bib`)
├── docs/                                      # Methodological (`POLYMER_SMILES_METHODOLOGY.md`), API, dataset dossiers & brand assets
├── docs_site/                                 # Search-engine & AI-indexed portal + Schema.org JSON-LD
├── results/                                   # v1.5 frozen baseline, v2 Indomethacin, & v2 N=8 benchmarks
├── scripts/                                   # Dataset, polymer SMILES (`validate_polymer_smiles.py`), & SHA-256 baseline validators
└── tests/                                     # Automated Verification Suite (v2, web, CLI, PDF, unit, regression)
```

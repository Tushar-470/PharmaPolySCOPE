<div align="center">
  <img src="docs/brand/logo-horizontal-dark.svg" alt="PharmaPolySCOPE — Drug- and Polymer-Agnostic ASD Screening Platform" width="520" />

  <h3>Open-Source, Drug- and Polymer-Agnostic Computational Polymer Screening &amp; Multi-Criteria Optimization Platform for Amorphous Solid Dispersions (ASDs)</h3>

  <p>
    <strong>Developed by <a href="https://orcid.org/0009-0001-8566-7589">Tushar Mathapati</a></strong>
    &nbsp;·&nbsp;
    <a href="https://www.linkedin.com/in/tushar-mathapati/">LinkedIn</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/Tushar-470">GitHub (@Tushar-470)</a>
    &nbsp;·&nbsp;
    <a href="https://tushar-470.github.io/PharmaPolySCOPE/">Documentation Portal</a>
    &nbsp;·&nbsp;
    <a href="https://doi.org/10.5281/zenodo.24736025">Zenodo DOI</a>
  </p>

  <p>
    <a href="https://github.com/Tushar-470/PharmaPolySCOPE/actions/workflows/ci.yml"><img src="https://github.com/Tushar-470/PharmaPolySCOPE/actions/workflows/ci.yml/badge.svg" alt="CI Status" /></a>
    <a href="https://doi.org/10.5281/zenodo.24736025"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24736025.svg" alt="DOI 10.5281/zenodo.24736025" /></a>
    <a href="https://tushar-470.github.io/PharmaPolySCOPE/"><img src="https://img.shields.io/badge/Docs-GitHub%20Pages-147A8C.svg" alt="Docs Portal" /></a>
    <a href="https://colab.research.google.com/github/Tushar-470/PharmaPolySCOPE/blob/main/examples/quickstart_colab.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" /></a>
    <img src="https://img.shields.io/badge/Version-v2.0.0-0B3D4C.svg" alt="Version v2.0.0" />
    <img src="https://img.shields.io/badge/Python-3.11%20|%203.12%20|%203.13%20|%203.14-3776AB.svg" alt="Python Versions" />
    <img src="https://img.shields.io/badge/License-MIT-2DB5C7.svg" alt="MIT License" />
    <a href="https://orcid.org/0009-0001-8566-7589"><img src="https://img.shields.io/badge/ORCID-0009--0001--8566--7589-A6CE39.svg" alt="ORCID 0009-0001-8566-7589" /></a>
  </p>
</div>

---

**PharmaPolySCOPE** (*Pharmaceutical Polymer Screening and Computational Optimization Platform*) is an open-source, **drug- and polymer-agnostic** computational framework for rational carrier selection in **amorphous solid dispersions (ASDs)**. Researchers can evaluate **any small-molecule Active Pharmaceutical Ingredient (API)** against **any custom or compendial polymer/copolymer library**—with full create, inspect, filter, and delete management in the Web UI, CLI (`pharmapolyscope`), and Python SDK.

Rather than relying on single-point heuristic spreadsheets or collinear unweighted sums, **PharmaPolySCOPE v2.0.0** integrates four physical criteria (**Hansen Solubility Parameters**, **Lindvig Flory–Huggins $\chi$ &amp; $\chi_c$**, **RDKit 2D structural complementarity**, and **Gordon–Taylor / Simha–Boyer $T_{g,\text{mix}}$**) through a **Dynamic Variable-$K$ Correlation PCA** subspace, external **$4 \times 4$ Saaty AHP** metric-tensor **SP-PRP-TOPSIS** ranking ($C_L$), **10,000-replicate Monte Carlo uncertainty quantification** ($P(\text{top-1})$), and **Morris global sensitivity analysis** ($\mu^*, \sigma$).

> **Pre-Experimental Scientific Scope**: PharmaPolySCOPE provides transparent, deterministic **in silico candidate prioritization** to guide formulation design. $P(\text{top-1})$ quantifies ranking robustness under assumed score and preference dispersion—**not** clinical bioavailability or experimental solubility probability. All computational leads require laboratory validation (mDSC, PXRD, FTIR, and non-sink dissolution).

---

## Table of Contents

1. [Architecture & Core Capabilities](#1-architecture--core-capabilities)
2. [3-Minute Quickstart (CLI, Web App, Python SDK & Docker)](#2-3-minute-quickstart-cli-web-app-python-sdk--docker)
3. [Custom Drug & Polymer CRUD Workflows (Any API, Any Excipient)](#3-custom-drug--polymer-crud-workflows-any-api-any-excipient)
4. [Complete White-Box Mathematical Formulation](#4-complete-white-box-mathematical-formulation)
5. [Epistemological Boundaries, Biases & Design Decisions](#5-epistemological-boundaries-biases--design-decisions)
6. [How PharmaPolySCOPE Compares](#6-how-pharmapolyscope-compares)
7. [Reproducible Multi-Cohort Reference Benchmarks](#7-reproducible-multi-cohort-reference-benchmarks)
8. [Automated Verification, CI & Project Architecture](#8-automated-verification-ci--project-architecture)
9. [Frequently Asked Questions (FAQ)](#9-frequently-asked-questions-faq)
10. [Author, Attribution, Citation & License](#10-author-attribution-citation--license)

---

## 1. Architecture & Core Capabilities

![PharmaPolySCOPE Variable-K SP-PRP-TOPSIS Architecture](docs/assets/pipeline-architecture.svg)

| Subsystem | Scientific & Engineering Role | Key Guarantees |
| :--- | :--- | :--- |
| **RDKit Input Validation** | SMILES canonicalization, InChIKey derivation, 2D descriptors (`MolWt`, `MolLogP`, `HBD`, `HBA`, `TPSA`, `RotBonds`, `AromRings`), mole-fraction copolymer weighting | Rejects invalid valences (`ChemicalStructureError`); **zero silent defaults** for missing density, $T_m$, HSP, or $R_0$; optional $M_n$ supported (`mn_optionality`) |
| **Thermodynamic & Physical Core** | Hansen Solubility Parameters ($R_a$, RED, Gate 1), Lindvig Flory–Huggins ($\chi$, $\chi_c$, Diagnostic 2), 2D Descriptors ($s_{\text{desc}}$), Gordon–Taylor / Simha–Boyer ($T_{g,\text{mix}}$, $s_{\text{GT}}$) | Exact source transparency; optional Kwei $q$ support; true skeletal density enforced in thermodynamics |
| **Variable-$K$ SP-PRP-TOPSIS** | Cohort Z-scoring ($\mathrm{ddof}=0$), Correlation PCA ($CV_K \ge 95\%$), Davis–Kahan eigengap ($\delta_K$), external $4 \times 4$ physical AHP ($\mathrm{CR} < 0.08$), metric tensor $\mathbf{M} = \mathbf{W}^{1/2}\mathbf{V}_K$, TOPSIS $C_L$, full-space truncation audit | Eliminates collinearity double counting without losing physical preference meaning; blocks degenerate eigengaps ($\delta_K < 0.03$) |
| **Stochastic UQ & Sensitivity** | $10{,}000$-replicate Monte Carlo (full PCA + $K$ re-decomposition + log-space AHP perturbations) &amp; Morris elementary effects ($\mu, \mu^*, \sigma$) | Reports $P(\text{top-1})$, $\mathbb{E}[R]$, $P(K=k)$, blocked-replicate tallies, and global driver sensitivity |
| **Multi-Interface Delivery** | `pharmapolyscope` CLI, Python SDK, FastAPI REST backend, React 18 TypeScript dashboard, Docker container, PDF/XLSX/JSON/CSV/MD exporters | Shared single source of truth in `src/asd_mcda/`; canonical SHA-256 analysis fingerprints |

---

## 2. 3-Minute Quickstart (CLI, Web App, Python SDK & Docker)

### Installation

```bash
git clone https://github.com/Tushar-470/PharmaPolySCOPE.git
cd PharmaPolySCOPE
python -m venv .venv

# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux / macOS:      source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .

# Verify CLI & baseline integrity
pharmapolyscope --version
python scripts/validate_final_dataset.py
```

### Option A — Generalized CLI (`pharmapolyscope`)

Screen **any drug JSON** against **any polymer CSV** directly from the terminal:

```bash
pharmapolyscope screen \
  --drug templates/custom_drug_template.json \
  --polymers data/verified_n8_polymers.csv \
  --loading 0.30 \
  --seed 42 \
  --mode exploratory \
  --out results/custom_run
```

Replace `--drug` and `--polymers` with any files matching [`templates/`](templates/), pass `--ahp templates/custom_ahp_4x4_template.json` for custom preference weights, or set `--mc-iterations 0 --morris-trajectories 0` for instant deterministic checks.

### Option B — Local-First Web Dashboard (FastAPI + React)

```bash
python start_app.py
```

- **FastAPI Backend & Interactive OpenAPI Swagger Docs**: `http://127.0.0.1:8000/api/docs`
- **React Dashboard (built SPA / Vite dev server)**: `http://127.0.0.1:8000` (or `http://127.0.0.1:5173`)
- Includes full Drug Library (`/drugs`), Polymer Library (`/polymers`), Screening Workspace (`/screening`), Results Dashboard (`/results/:id` with 300 DPI figures + Score Heatmap + AHP + TOPSIS + MC UQ + Morris SA + 14-page PDF download), and Analysis History (`/history`).

### Option C — Python SDK, Jupyter/Colab, or Docker

```python
from pathlib import Path
from asd_mcda.pharmapolyscope_cli import run_cli_screening

report = run_cli_screening(
    drug_path=Path("templates/custom_drug_template.json"),
    polymers_path=Path("data/verified_n8_polymers.csv"),
    loading=0.25,
    seed=42,
    mc_iterations=2000,
    morris_trajectories=5,
    mode="exploratory",
    out_dir=Path("results/sdk_demo"),
)
print(report["selected_polymer"], report["ranking"][0]["topsis_cl"])
```

- **Worked Examples & Colab**: Run [`examples/01_quickstart_custom_drug.py`](examples/01_quickstart_custom_drug.py), [`examples/02_custom_polymer_copolymer_library.py`](examples/02_custom_polymer_copolymer_library.py), or launch [`examples/quickstart_colab.ipynb`](examples/quickstart_colab.ipynb).
- **Docker**: `docker compose up --build` exposes the full web platform & API at `http://127.0.0.1:8000`.

---

## 3. Custom Drug & Polymer CRUD Workflows (Any API, Any Excipient)

PharmaPolySCOPE does **not** restrict screening to preloaded benchmark compounds. Users can freely add, inspect, filter, screen, or remove custom small-molecule drugs and custom homopolymers/copolymers:

| Operation | Web UI (`/drugs`, `/polymers`) | REST API (`backend/api/`) | CLI & File Templates |
| :--- | :--- | :--- | :--- |
| **List / Filter** | Displays all reference + user-added entries by default, with a one-click toggle to filter down to Reference Cohort Only (`?core_only=true`) | `GET /api/drugs`, `GET /api/polymers` | Edit or supply any `.json` / `.csv` |
| **Add Custom Entry** | Interactive modal forms with RDKit SMILES preview & real-time validation; supports multi-monomer copolymers & optional `mn_da` | `POST /api/drugs`, `POST /api/polymers`, `POST /api/drugs/import-generator-export` | Copy [`templates/custom_drug_template.json`](templates/custom_drug_template.json) & [`templates/custom_polymers_template.csv`](templates/custom_polymers_template.csv) |
| **Validate Before Save** | Automatic valence, bounds, & HSP checks before screening | `POST /api/drugs/validate`, `POST /api/polymers/validate` | Enforced in `Drug.from_dict` & `Polymer.from_dict` |
| **Delete User Entry** | Trash button removes any user-created drug or polymer (core reference records remain write-protected) | `DELETE /api/drugs/{id}`, `DELETE /api/polymers/{id}` | Edit local CSV / delete JSON |

### Minimum Schema Summary

- **Custom API JSON (`Drug.from_dict`)**: `drug_id`, `generic_name`, `canonical_smiles`, `tm_k`, `hsp_delta_d`, `hsp_delta_p`, `hsp_delta_h`, `hsp_ro`, `molar_volume_cm3_mol`, and at least one of `density_crystalline_g_cm3` or `density_amorphous_g_cm3` (`tg_k` optional—falls back to Boyer–Beaman $0.686\,T_m$ only as explicit estimate when omitted; `validation_status`: `"validated"` for Research Mode or `"draft"` for Exploratory Mode).
- **Custom Polymer CSV (`PolymerLibrary.from_csv`)**: `polymer_id`, `polymer_name`, `tg_k`, `density_g_cm3` (**true skeletal density**, e.g., $1.10\text{–}1.35\ \text{g/cm}^3$), `hsp_delta_d`, `hsp_delta_p`, `hsp_delta_h`, `monomer_smiles`.
  - **Copolymers & Repeat-Unit SMILES**: Encode constitutional repeat-unit proxies (`*...*` / `[*]...[*]`) rather than unreacted olefin monomers (`C=C`). Separate repeat units and **mole fractions** (summing to `1.0`) with `|` (e.g., `*CC(*)N1CCCC1=O|*CC(*)OC(=O)C` with `copolymer_mole_fractions = 0.5374|0.4626` for 60:40 w/w copovidone) so RDKit 2D descriptors are averaged intensively. See [`docs/POLYMER_SMILES_METHODOLOGY.md`](docs/POLYMER_SMILES_METHODOLOGY.md) and run `python scripts/validate_polymer_smiles.py --csv <file.csv>` before screening.
  - **$M_n$ Optionality**: Leave `mn_da` blank when number-average molecular weight is unavailable; deterministic ranking and Monte Carlo UQ remain invariant while Diagnostic 2 ($\chi < \chi_c$) explicitly records `NOT_EVALUATED_MN_UNAVAILABLE`.

---

## 4. Complete White-Box Mathematical Formulation

All equations below match the live runtime implementations in [`src/asd_mcda/compatibility/`](src/asd_mcda/compatibility/) and [`src/asd_mcda/v2/`](src/asd_mcda/v2/) without hidden heuristics:

### Step 1 — Four Normalized Physical Criteria ($\mathbf{S} \in [0, 1]^{N \times 4}$)

1. **Hansen Solubility Parameter Distance & Affinity ($s_{\text{HSP}}$)**:
   $$R_a = \sqrt{4(\delta_{D,\text{drug}} - \delta_{D,\text{poly}})^2 + (\delta_{P,\text{drug}} - \delta_{P,\text{poly}})^2 + (\delta_{H,\text{drug}} - \delta_{H,\text{poly}})^2}, \qquad \text{RED} = \frac{R_a}{R_0}$$
   $$s_{\text{HSP}} = \max\!\left(0,\; 1 - \frac{\text{RED}}{2}\right), \qquad \text{Diagnostic 1 (HSP Sphere Gate): } \text{RED} \le 1.0$$

2. **Lindvig-Corrected Flory–Huggins Interaction ($s_\chi$) & Phase Boundary ($\chi_c$)**:
   $$\chi = 0.60 \cdot \frac{V_m}{R T}\left[(\Delta\delta_D)^2 + 0.25(\Delta\delta_P)^2 + 0.25(\Delta\delta_H)^2\right], \qquad s_\chi = \max(0,\; 1 - \chi)$$
   $$\chi_c = \frac{1}{2}\left(1 + \frac{1}{\sqrt{r_2}}\right)^2, \quad r_2 = \frac{M_n / \rho_{\text{poly}}}{V_m}, \qquad \text{Diagnostic 2: } \chi < \chi_c \text{ (if } M_n \text{ provided)}$$
   *(Evaluated at $T = 298.15\text{ K}$, $R = 8.314463\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$; $1\ \text{MPa}^{1/2}$ converts via $V_m\ [\text{m}^3/\text{mol}] \times 10^6\ \text{J}/\text{m}^3$.)*

3. **RDKit 2D Structural Complementarity ($s_{\text{desc}}$)**:
   $$s_{\text{desc}} = \mathrm{clip}\!\Big(0.30\,\text{match}_{\text{HBD}} + 0.30\,\text{match}_{\text{HBA}} + 0.20\,\text{prox}_{\text{TPSA}} + 0.20\,\text{ratio}_{\text{arom}},\; 0,\; 1\Big)$$
   where $\text{match}_x = \max(0, 1 - |x_d - x_p|/\max(x_d, x_p, 1))$ for `NumHDonors`/`NumHAcceptors`, $\text{prox}_{\text{TPSA}} = \max(0, 1 - |\text{TPSA}_d - \text{TPSA}_p|/200)$, and $\text{ratio}_{\text{arom}} = \min(a_d, a_p)/\max(a_d, a_p, 1)$. Copolymers aggregate monomer descriptors using user-supplied mole fractions.

4. **Gordon–Taylor / Simha–Boyer Glass Transition Margin ($s_{\text{GT}}$)**:
   $$K = \frac{\rho_{\text{drug}} \cdot T_{g,\text{drug}}}{\rho_{\text{poly}} \cdot T_{g,\text{poly}}}, \qquad T_{g,\text{mix}} = \frac{w_1 T_{g,\text{drug}} + K w_2 T_{g,\text{poly}}}{w_1 + K w_2}$$
   $$s_{\text{GT}} = \mathrm{clip}\!\left(\frac{T_{g,\text{mix}} - (T_{g,\text{drug}} + 30)}{50},\; 0.0,\; 1.0\right)$$
   *(Evaluated by default at $w_1 = 0.30$ drug loading, $w_2 = 1 - w_1$. An optional Kwei correction helper $\Delta T_g = q w_1 w_2$ is exposed in `GordonTaylorModel.compute_tg_mix_kwei` when empirical interaction parameter $q$ is supplied.)*

### Step 2 — Dynamic Variable-$K$ Correlation PCA & Davis–Kahan Stability

1. **Cohort Standardization**: Each column $j \in \{1..4\}$ of $\mathbf{S}$ is standardized across the $N$ candidates using population standard deviation ($\mathrm{ddof}=0$) to form $\mathbf{Z} \in \mathbb{R}^{N \times 4}$, with ideal/anti-ideal endpoints $\mathbf{z}^+$ and $\mathbf{z}^-$ computed cleanly across cohort column extrema.
2. **Correlation PCA & Eigengap Gate**: Spectral decomposition of $\mathbf{R} = \frac{1}{N}\mathbf{Z}^\top \mathbf{Z}$ yields ordered eigenpairs $(\lambda_m, \mathbf{v}_m)$ with deterministic sign canonicalization. The retained dimensionality $K \in \{1..4\}$ is the smallest $K$ satisfying $\frac{1}{4}\sum_{m=1}^K \lambda_m \ge 0.95$. Boundary stability uses $\delta_K = \lambda_K - \lambda_{K+1}$ ($\delta_K \ge 0.10$: `STABLE`; $0.03 \le \delta_K < 0.10$: `WARNING`; $\delta_K < 0.03$: `BLOCKED`).

### Step 3 — External $4 \times 4$ Physical AHP & Metric-Tensor SP-PRP-TOPSIS

1. **Physical-Space Preferences**: Saaty's principal eigenvector method derives $\mathbf{w} = [w_{\text{HSP}}, w_\chi, w_{\text{desc}}, w_{\text{GT}}]$ from a $4 \times 4$ pairwise matrix governed by Consistency Ratio $\mathrm{CR} < 0.08$ ($\mathrm{RI}_4 = 0.89$, **Diagnostic 3**).
2. **Metric-Tensor Projection**: Alternatives and reference poles are projected onto $\mathbf{V}_K \in \mathbb{R}^{4 \times K}$ ($\mathbf{T} = \mathbf{Z}\mathbf{V}_K$), weighted via $\mathbf{M} = \mathbf{W}^{1/2}\mathbf{V}_K$, and ranked via TOPSIS closeness coefficient:
   $$C_L^{(i)} = \frac{D_i^-}{D_i^+ + D_i^-} \in [0, 1]$$
   accompanied by a full-space metric truncation audit comparing $D_K^2$ against $D_{\text{full}}^2$.

### Step 4 — Stochastic Monte Carlo UQ & Morris Global Sensitivity

- **Monte Carlo UQ ($N = 10{,}000$)**: Perturbs raw criteria scores ($\sigma_{\text{score}} = 0.05$, clipped to $[0, 1]$) and upper-triangular log-space AHP entries ($\sigma_{\text{AHP}} = 0.15$), re-running cohort PCA, dynamic $K$ selection, stability blocking, and SP-PRP-TOPSIS on every valid replicate to report $P(\text{top-1})$, expected rank $\mathbb{E}[R]$, and $P(K=k)$.
- **Morris Screening ($r = 10$ trajectories)**: Computes elementary-effect mean absolute influence ($\mu^*$), signed effect ($\mu$), and non-linear/interaction spread ($\sigma$) across all score and log-AHP factors without cached PCA proxies.

---

## 5. Epistemological Boundaries, Biases & Design Decisions

Transparent modeling means declaring exactly what equations **do not** capture:

1. **Group-Contribution HSP Bias Quantified**: When polymer $\delta_D, \delta_P, \delta_H$ values are estimated via Hoftyzer–Van Krevelen rather than solvent-sphere measurements, external calibration against experimental spheres ($n=10$ pharmaceutical polymers; **Osakwe & Le, *ACS Omega* 2026;11(26):39417–39428**, DOI: [`10.1021/acsomega.6c05058`](https://doi.org/10.1021/acsomega.6c05058)) documented systematic errors of $\Delta\delta_D = +2.37$, $\Delta\delta_P = +0.55$, $\Delta\delta_H = +3.98\ \text{MPa}^{1/2}$ (mean Euclidean error $6.32\ \text{MPa}^{1/2}$).
2. **Solid-State Equilibrium vs. Solution-State Kinetics**: PharmaPolySCOPE evaluates **solid-state miscibility, anti-plasticization ($T_{g,\text{mix}}$), and structural complementarity**. Aqueous supersaturation maintenance ("spring-and-parachute" precipitation inhibition), micellar solubilization, GI pH-shift enteric release, solid-state proton transfer ($\Delta pK_a$), and spray-dryer/HME processing kinetics lie **outside** solid-state thermodynamics and must be evaluated experimentally.
3. **Why Legacy Literature Scores ($s_{\text{lit}}$) and FBM Were Removed in `v2.0.0`**: Literature citation counts create popularity/Matthew-effect bias against novel excipients, so citation metadata is strictly isolated as provenance and excluded from scoring. Similarly, uncalibrated logistic Failure Boundary Mapping (`FBM`) and target-fitted electrostatic coefficients were excluded from `v2.0.0` production paths.
4. **True Skeletal vs. Loose Bulk Density**: Powder bulk density ($0.3\text{–}0.5\ \text{g/cm}^3$) reflects inter-particle void air and must **never** enter Gordon–Taylor volume-fraction weighting; true amorphous/skeletal density ($1.15\text{–}1.35\ \text{g/cm}^3$) is enforced across all verified profiles.

---

## 6. How PharmaPolySCOPE Compares

| Capability | Ad-Hoc Spreadsheets | Pure Hansen ($\text{RED}$) Tools | Quantum / MD (COSMO-RS / GROMACS) | Commercial ML Black Boxes | **PharmaPolySCOPE v2.0** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Drug & Polymer Agnostic** | Manual copy-paste | Pairwise only | High compute / drug-specific | Restricted to training domain | **Yes (CLI, API, UI, SDK)** |
| **Collinearity Removal** | None (double counting) | Single metric | N/A | Opaque latent layers | **Dynamic-$K$ PCA + Eigengap Gate** |
| **Thermodynamic + Kinetic $T_g$** | Manual lookup | Ignores $T_{g,\text{mix}}$ | Requires separate workflow | Varies | **Integrated HSP + FH $\chi$ + GT $T_{g,\text{mix}}$** |
| **Copolymer & Optional-$M_n$ Support** | Ad hoc | Rare | Expensive atomistic builders | Rarely explicit | **Mole-fraction `|` SMILES + Graceful $M_n$** |
| **Rank-Flip Uncertainty & Sensitivity** | Point ranks only | None | Expensive | Point confidence or none | **10k Monte Carlo + Morris $(\mu^*, \sigma)$** |
| **Open-Source Audit & Reports** | Non-reproducible | CSV/plot | Proprietary licenses common | Closed source | **MIT · SHA-256 Seal · 14-p PDF** |

---

## 7. Reproducible Multi-Cohort Reference Benchmarks

All benchmark cohorts below are included strictly as **reproducible computational demonstrations** (`seed = 42`, $30\%\ \text{w/w}$ drug loading, $N_{\text{MC}} = 10{,}000$, Morris $r=10$, `mode = research`) and can be verified bit-for-bit via CLI/tests:

### A. Verified $N=8$ Compendial Library (`POL-0001`–`POL-0008`) Comparison

Reproduce directly via [`examples/03_cli_batch_screening.sh`](examples/03_cli_batch_screening.sh) or inspect archived reports in [`results/v2/n8_comparative_benchmark/`](results/v2/n8_comparative_benchmark/):

| Cohort Drug Profile | Retained PCA $K$ (Cum. Var.) | Top Computational Lead | $C_L$ | MC $P(\text{top-1})$ | Runner-Up ($C_L$, $P(\text{top-1})$) |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`DRG-0001` Itraconazole** *(weak base)* | $K = 3$ (98.09%, `STABLE`) | **HPMCAS-MF** (`POL-0003`) | **0.6823** | **91.53%** | **Eudragit L 100** (`POL-0001`, 0.6383, 7.11%) |
| **`DRG-0002` Fenofibrate** *(neutral ester)* | $K = 3$ (97.41%, `STABLE`) | **PVAP** (`POL-0006`) | **0.6954** | **72.68%** | **Eudragit RL PO** (`POL-0002`, 0.6872, 27.32%) |

![PharmaPolySCOPE Reproducible N=8 Benchmark Comparison](docs/assets/benchmark-comparison.png)

### B. Immutable $N=5$ Regression References

- **v2.0.0 Indomethacin (`IND-001-2026`, 5 reference polymers)**: **Soluplus** (`POL-005-2026`, $C_L = 0.6864$, $K = 3$, $\delta_3 = 0.7383$, $\mathrm{CR} = 0.0494$) followed by **HPMC E5** (`POL-006-2026`, $C_L = 0.6731$) — verified continuously in [`tests/web/test_regression.py`](tests/web/test_regression.py).
- **v1.5.0 Frozen Baseline (`v1.5.0-FOUR-CRITERION-FREEZE`)**: All 71 golden SHA-256 files and 7 shared compatibility files remain byte-for-byte preserved (`HPMC E5` $C_L = 0.835911$, $P(\text{top-1}) = 75.54\%$), verified continuously by [`tests/v2/test_v15_isolation_regression.py`](tests/v2/test_v15_isolation_regression.py).

---

## 8. Automated Verification, CI & Project Architecture

```bash
# Run full verified test suite (v2 engine, web API, CLI, PDF generator & provenance)
pytest tests/v2/ tests/web/ tests/unit/ \
  tests/test_input_generator_adapter.py \
  tests/test_report_generator_integrity.py \
  tests/test_full_screening_pdf_report.py \
  tests/test_mn_optionality_invariance.py \
  tests/test_no_silent_fallbacks.py \
  tests/test_end_to_end_provenance.py \
  tests/test_pharmapolyscope_cli.py \
  tests/test_polymer_smiles_contract.py -v

# Validate polymer repeat-unit SMILES & stoichiometry contracts
python scripts/validate_polymer_smiles.py --csv data/verified_n8_polymers.csv

# Build React TypeScript production UI
cd frontend && npm ci && npm run build
```

See [`docs/repository_map.md`](docs/repository_map.md) for the complete module tree and [`docs/POLYMER_SMILES_METHODOLOGY.md`](docs/POLYMER_SMILES_METHODOLOGY.md) for repeat-unit SMILES and copolymer modeling contracts across `src/asd_mcda/` (pure Python core + `v2/` + `pharmapolyscope_cli.py`), `backend/` (FastAPI + ReportLab PDF engine), `frontend/` (React 18 + Vite), `templates/`, `examples/`, `paper/` (JOSS draft), and `docs_site/`.

---

## 9. Frequently Asked Questions (FAQ)

<details>
<summary><strong>Can I screen my own newly synthesized API or proprietary copolymer without editing Python code?</strong></summary>
<p>Yes. Add your drug or polymer directly inside the Web UI (<code>/drugs</code> or <code>/polymers</code>), upload JSON via <code>POST /api/drugs</code> / <code>POST /api/drugs/import-generator-export</code>, or copy <a href="templates/custom_drug_template.json">templates/custom_drug_template.json</a> and <a href="templates/custom_polymers_template.csv">templates/custom_polymers_template.csv</a> and run <code>pharmapolyscope screen --drug ... --polymers ...</code>.</p>
</details>

<details>
<summary><strong>What if number-average molecular weight (Mn) is unknown for a polymer grade?</strong></summary>
<p>Leave <code>mn_da</code> blank / <code>null</code>. Flory–Huggins $\chi$, TOPSIS $C_L$, PCA dimensionality, Monte Carlo $P(\text{top-1})$, and Morris sensitivity remain completely invariant (verified by <code>test_mn_optionality_invariance.py</code>); only the secondary phase-boundary threshold $\chi_c$ reports as unavailable.</p>
</details>

<details>
<summary><strong>Should loose bulk density or true skeletal density be entered for polymers?</strong></summary>
<p>Always enter <strong>true solid/amorphous skeletal density</strong> ($\approx 1.15\text{–}1.35\ \text{g/cm}^3$ from helium pycnometry or polymer monograph) rather than loose/tapped powder bulk density ($0.3\text{–}0.5\ \text{g/cm}^3$), which includes void air spaces and would distort Gordon–Taylor $K$.</p>
</details>

<details>
<summary><strong>Does Research Mode mean the formulation has been experimentally validated in the lab?</strong></summary>
<p>No. <code>research</code> vs. <code>exploratory</code> governs <strong>input data curation verification</strong> (<code>validation_status == "validated"</code> and zero silent fallbacks). All rankings remain computational pre-experimental candidates until verified via DSC, PXRD, and dissolution.</p>
</details>

---

## 10. Author, Attribution, Citation & License

### Creator & Maintainer

**Tushar Mathapati** (*Tushar Mallinath Mathapati*) — M.Pharm in Pharmaceutics (GPAT &amp; NIPER Qualified)  
Department of Pharmaceutics, Dr. D. Y. Patil College of Pharmacy, Akurdi, Pune, Maharashtra, India

- **ORCID**: [`0009-0001-8566-7589`](https://orcid.org/0009-0001-8566-7589)
- **LinkedIn**: [`linkedin.com/in/tushar-mathapati`](https://www.linkedin.com/in/tushar-mathapati/)
- **GitHub**: [`@Tushar-470`](https://github.com/Tushar-470)
- **Interactive Portal**: [`tushar-470.github.io/PharmaPolySCOPE`](https://tushar-470.github.io/PharmaPolySCOPE/)
- **Zenodo DOI (`v2.0.0`)**: [`10.5281/zenodo.24736025`](https://doi.org/10.5281/zenodo.24736025) (Concept DOI for all versions: [`10.5281/zenodo.24736024`](https://doi.org/10.5281/zenodo.24736024))

### How to Cite

Citation metadata is maintained in [`CITATION.cff`](CITATION.cff) (and Zenodo metadata in [`.zenodo.json`](.zenodo.json)):

```bibtex
@software{mathapati2026pharmapolyscope,
  author       = {Mathapati, Tushar},
  title        = {{PharmaPolySCOPE: Open-Source, Drug- and Polymer-Agnostic Computational Screening Platform for Amorphous Solid Dispersions}},
  year         = {2026},
  version      = {2.0.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24736025},
  url          = {https://doi.org/10.5281/zenodo.24736025},
  note         = {Concept DOI: 10.5281/zenodo.24736024; ORCID: 0009-0001-8566-7589; Repository: https://github.com/Tushar-470/PharmaPolySCOPE},
  license      = {MIT}
}
```

### License & Contributions

Released under the **MIT License** ([`LICENSE`](LICENSE)). Contributions, bug reports, and curated reference excipient/API profiles are welcome—see [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md), and [`SECURITY.md`](SECURITY.md).

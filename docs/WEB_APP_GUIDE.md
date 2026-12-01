# PharmaPolySCOPE Web Application User Guide

PharmaPolySCOPE (**Pharmaceutical Polymer Screening and Computational Optimization Platform**) was developed by **Tushar Mathapati**. It includes a local-first web application built on top of the `asd_mcda` v2.0.0 Variable-K SP-PRP-TOPSIS scientific engine, open to **any custom drug and any candidate polymer library**.

---

## Quick Start

### Starting the Application

From the project root directory:

```bash
python start_app.py
```

This launches:
- **FastAPI Backend**: `http://127.0.0.1:8000`
- **React Frontend**: `http://127.0.0.1:5173`
- **API Documentation**: `http://127.0.0.1:8000/api/docs`

---

## Key Features

### 1. Dashboard (`/`)
- View engine version and data status.
- Quick navigation to Drug Library, Polymer Library, and Screening Workspace.
- Recent analysis history overview.

### 2. Drug Library (`/drugs`)
- Inspect active pharmaceutical ingredient (API) profiles.
- View melting point ($T_m$), glass transition ($T_g$), BCS class, Hansen Solubility Parameters (δD, δP, δH), and SMILES identity.
- Add new draft drug profiles with automatic descriptor calculation and validation feedback.

### 3. Polymer Library (`/polymers`)
- Browse reference compendial carriers (`POL-0001`–`POL-0008` and v1.5 baseline carriers) or toggle to view/filter all carriers.
- Inspect molecular weight ($M_n$, $M_w$), dry-state $T_g$, true skeletal density, functional groups, SMILES, and HSP provenance.
- Add or delete custom candidate polymers (including mole-fraction weighted copolymers); literature metadata is tracked strictly as provenance and is never scored in MCDA.

### 4. Screening Workspace (`/screening`)
- **Step 1**: Select any reference or custom-added API profile.
- **Step 2**: Select any subset of $\ge 2$ candidate polymers to screen (with live search filter).
- **Step 3**: Select execution mode:
  - **Research Mode**: Strictly enforces `validation_status == "validated"` across selected drug and polymer inputs.
  - **Exploratory Mode**: Permits draft/unvalidated custom inputs; clearly labeled with exploratory disclaimers.
- **Step 4**: Set drug loading fraction (default `30% w/w`) and random seed (default `42`) and click **Execute Computational Screening Pipeline**.

### 5. Results Dashboard (`/results/:analysis_id`)
- **Top Selection Card**: Highlighted top-ranked polymer (e.g., Soluplus), TOPSIS closeness coefficient ($C_L$), decision confidence tier, predicted $T_g$, Flory-Huggins $\chi$, and miscibility classification.
- **Ranking Table**: Full candidate ranking table sorted by $C_L$.
- **Interactive Tabs**:
  - **Overview**: Gate status (Gate 1, Gate 2) and PCA dimensionality summary.
  - **Figures**: All 5 publication PNG figures (300 DPI) rendered inline.
  - **Uncertainty**: Decision confidence $P(\text{top-1})$ chart and Gelman-Rubin convergence metrics.
  - **Sensitivity**: OAT stability and Morris elementary effects scatter plot ($\mu$ vs $\sigma$).
  - **Reports**: One-click download for Excel workbook (`.xlsx`), JSON (`.json`), CSV (`.csv`), and Markdown (`.md`) reports.

### 6. Analysis History (`/history`)
- Complete audit trail of all past screening runs.
- Click any analysis to reload full results view.
- Provenance details including software version, config checksum, and random seed.

---

## Architectural Guarantee

The web application is a **pure presentation layer**. All thermodynamic calculations (HSP, Flory–Huggins $\chi$, Gordon–Taylor $T_{g,\text{mix}}$), Variable-$K$ correlation PCA, $4 \times 4$ AHP metric-tensor SP-PRP-TOPSIS ranking, Monte Carlo joint-distribution uncertainty quantification, and Morris elementary-effects sensitivity screening are executed directly by `src/asd_mcda/`. No scientific equations are duplicated in frontend code.

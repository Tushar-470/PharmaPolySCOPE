# Verified $N=8$ Compendial Polymer Excipient Reference Table

**Canonical Dataset File**: [`data/verified_n8_polymers.csv`](../data/verified_n8_polymers.csv)  
**Canonical JSON Store**: [`data/verified_n8_polymers.json`](../data/verified_n8_polymers.json) · [`data/store/PharmaPolySCOPE_N8_Polymers_Combined.json`](../data/store/PharmaPolySCOPE_N8_Polymers_Combined.json)  
**Reconciliation Status**: **AUTHORITATIVE SYNCED BENCHMARK ($N=8$, `POL-0001`–`POL-0008`)**  
**Developer Attribution**: Developed by Tushar Mathapati

---

This table documents the exact physicochemical constants used across the `data/verified_n8_polymers.csv`, `data/user_polymers.csv`, and `data/store/PharmaPolySCOPE_N8_Polymers_Combined.json` files for reproducible benchmark execution in PharmaPolySCOPE v2.0.0. Earlier exploratory parameter tables have been superseded so documentation and runtime data agree identically.

## 1. Master Physicochemical Table (`POL-0001` through `POL-0008`)

| Polymer ID | Polymer Name | Family / Class | $M_w$ (Da) | PDI | Dry $T_g$ (K) | True Density ($\text{g/cm}^3$) | $\delta_D$ ($\text{MPa}^{1/2}$) | $\delta_P$ ($\text{MPa}^{1/2}$) | $\delta_H$ ($\text{MPa}^{1/2}$) | $\delta_t$ ($\text{MPa}^{1/2}$) | HSP Method |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`POL-0001`** | **Eudragit L 100** | Acrylic / Enteric | 125,000 | 2.08 | 423.15 (150.0 °C) | 1.28 | 17.80 | 9.40 | 9.90 | 22.45 | Literature-Curated (Kitak et al. 2015) |
| **`POL-0002`** | **Eudragit RL PO** | Acrylic / Neutral (Ammonio) | 150,000 | 4.69 | 338.15 (65.0 °C) | 1.18 | 14.85 | 1.99 | 7.27 | 16.65 | Calculated (H-V-K Group Contribution) |
| **`POL-0003`** | **HPMCAS-MF** | Cellulosic / Enteric | 18,500 | 1.42 | 393.15 (120.0 °C) | 1.28 | 18.50 | 11.20 | 8.90 | 23.37 | Literature-Curated (Hansen 2007 / Monograph) |
| **`POL-0004`** | **HPMCP-55** | Cellulosic / Enteric | 84,000 | 1.87 | 421.15 (148.0 °C) | 1.28 | 19.29 | 5.46 | 19.03 | 27.64 | Calculated (H-V-K Group Contribution) |
| **`POL-0005`** | **PVA 4-88** (`Parteck MXP`) | Vinylic / Neutral | 102,309 | 3.28 | 358.15 (85.0 °C) | 1.26 | 17.00 | 9.00 | 18.00 | 26.34 | Literature-Curated (Hansen 2007 / Monograph) |
| **`POL-0006`** | **PVAP** (`Phthalavin`) | Vinylic / Enteric | 55,000 | 2.20 | 383.15 (110.0 °C) | 1.25 | 17.55 | 3.37 | 9.81 | 20.39 | Calculated (H-V-K Group Contribution) |
| **`POL-0007`** | **PVP K30** (`Kollidon 30`) | Vinylic / Neutral | 49,000 | 4.08 | 426.80 (153.65 °C) | 1.20 | 20.44 | 13.67 | 6.86 | 25.53 | Literature-Curated (Hansen 2007 / Monograph) |
| **`POL-0008`** | **PVPVA 64** (`Kollidon VA 64`) | Vinylic / Neutral | 57,500 | 3.48 | 378.15 (105.0 °C) | 1.20 | 19.50 | 11.20 | 7.80 | 23.81 | Literature-Curated (Hansen 2007 / Monograph) |

## 2. Repeat-Unit SMILES & Density Conventions

- **True Skeletal Density vs. Loose Bulk Powder Density**: Gordon–Taylor volume-fraction weighting ($w$ and Simha–Boyer $K$) exclusively uses **true solid skeletal density** ($1.18\text{–}1.28\ \text{g/cm}^3$), never tapped or loose powder bulk density ($0.32\text{–}0.55\ \text{g/cm}^3$).
- **$M_n$ Optionality**: In the $N=8$ benchmark CSV, `mn_da` is intentionally omitted (`NaN`), demonstrating PharmaPolySCOPE's $M_n$-optional workflow where Flory–Huggins $\chi$ is evaluated continuously while the Flory–Huggins $\chi_c$ threshold diagnostic gracefully reports unavailable until $M_n$ is specified.
- **Representative Repeat-Unit SMILES**:
  - `POL-0001`: `*CC(*)(C)C(=O)O.*CC(*)(C)C(=O)OC`
  - `POL-0002`: `*CC(*)C(=O)OCC.*CC(*)(C)C(=O)OC.*CC(*)(C)C(=O)OCC[N+](C)(C)C`
  - `POL-0003`: `*OC1C(OC(=O)C)C(OC(=O)CCC(=O)O)C(COCC(C)O)C(O1)O*`
  - `POL-0004`: `*OC1C(OC(=O)c2ccccc2C(=O)O)C(OCC(C)O)C(OC(*)C1COC)O`
  - `POL-0005`: `*CC(*)O`
  - `POL-0006`: `*CC(*)OC(=O)c1ccccc1C(=O)O.*CC(*)OC(C)=O`
  - `POL-0007`: `*CC(*)N1CCCC1=O`
  - `POL-0008`: `*CC(*)N1CCCC1=O.*CC(*)OC(=O)C`

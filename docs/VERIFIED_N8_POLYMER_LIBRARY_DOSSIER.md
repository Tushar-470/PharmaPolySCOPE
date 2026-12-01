# Technical Reference Dossier: Verified 8-Polymer Compendial ASD Carrier Library (`POL-0001`–`POL-0008`)

**Canonical Source**: [`data/verified_n8_polymers.csv`](../data/verified_n8_polymers.csv) · [`data/store/PharmaPolySCOPE_N8_Polymers_Combined.json`](../data/store/PharmaPolySCOPE_N8_Polymers_Combined.json)  
**Classification**: Scientifically Curated Reference Carrier Cohort  
**Scope**: Reconciled Dry-State Thermal, True Skeletal Density, and Hansen Solubility Parameters  
**Developer Attribution**: Developed by Tushar Mathapati

---

## Methodological Foundation & Reconciliation Note

This dossier provides traceable monograph provenance for all 8 verified polymeric carriers in PharmaPolySCOPE's benchmark library (`POL-0001`–`POL-0008`). Earlier exploratory draft values have been harmonized with `data/verified_n8_polymers.csv` and `PharmaPolySCOPE_N8_Polymers_Combined.json` so that documentation matches runtime computation bit for bit:

1. **Dry-State $T_g$ Standardization**: All values represent anhydrous dry glass transition temperatures sourced from manufacturer Technical Data Sheets (Evonik, Shin-Etsu, Merck MilliporeSigma, Colorcon, BASF) and peer-reviewed thermal literature.
2. **True Solid Skeletal Density**: All density entries in active modeling (`1.18`–`1.28 g/cm³`) correspond to amorphous/true skeletal density ($\rho_{\text{true}}$), separating powder processing bulk density (`0.32–0.55 g/cm³`) from thermodynamic Gordon–Taylor inputs.
3. **Hansen Solubility Parameters**: Verified either against published Hansen solubility sphere/literature data (Kitak et al. 2015, Hansen 2007) or Hoftyzer–Van Krevelen (H-V-K) group contributions directly from repeat-unit SMILES.

---

## Comprehensive Polymer Profiles (`POL-0001` through `POL-0008`)

### 1. Eudragit® L 100 (`POL-0001`)
* **Chemical Name**: Methacrylic Acid – Methyl Methacrylate Copolymer (1:1 molar ratio) | **Family / Class**: Acrylic / Enteric
* **Regulatory**: USP-NF Methacrylic Acid Copolymer, Type A / Ph. Eur.
* **Supplier Grade**: Evonik Nutrition & Care GmbH — `Eudragit® L 100` | **$M_w$**: $125{,}000\text{ Da}$ ($\text{PDI}=2.08$)
* **Dry $T_g$**: **$423.15\text{ K}$ ($150.0^\circ\text{C}$)** (Evonik Eudragit L 100 TDS; anhydride onset at higher temperatures)
* **True Skeletal Density**: **$1.28\text{ g/cm}^3$** (Loose bulk: $0.38\text{ g/cm}^3$)
* **HSP**: $\delta_D = 17.80,\; \delta_P = 9.40,\; \delta_H = 9.90\ (\delta_t = 22.45\ \text{MPa}^{1/2})$ — *Kitak et al., 2015*
* **Repeat-Unit SMILES**: `*CC(*)(C)C(=O)O.*CC(*)(C)C(=O)OC`

### 2. Eudragit® RL PO (`POL-0002`)
* **Chemical Name**: Poly(ethyl acrylate-co-methyl methacrylate-co-trimethylammonioethyl methacrylate chloride) (1:2:0.2) | **Family / Class**: Acrylic / Neutral
* **Regulatory**: USP-NF / Ph. Eur. Ammonio Methacrylate Copolymer, Type A
* **Supplier Grade**: Evonik — `Eudragit® RL PO` | **$M_w$**: $150{,}000\text{ Da}$ ($\text{PDI}=4.69$)
* **Dry $T_g$**: **$338.15\text{ K}$ ($65.0^\circ\text{C}$)** (Evonik Eudragit RL PO TDS)
* **True Skeletal Density**: **$1.18\text{ g/cm}^3$** (Loose bulk: $0.40\text{ g/cm}^3$)
* **HSP**: $\delta_D = 14.85,\; \delta_P = 1.99,\; \delta_H = 7.27\ (\delta_t = 16.65\ \text{MPa}^{1/2})$ — *H-V-K Calculated*
* **Repeat-Unit SMILES**: `*CC(*)C(=O)OCC.*CC(*)(C)C(=O)OC.*CC(*)(C)C(=O)OCC[N+](C)(C)C`

### 3. HPMCAS-MF (`POL-0003`)
* **Chemical Name**: Hypromellose Acetate Succinate (Medium Fine Grade; acetyl 7–11%, succinoyl 10–14%) | **Family / Class**: Cellulosic / Enteric
* **Regulatory**: USP-NF / JP | **Supplier Grade**: Shin-Etsu `AQOAT® AS-MF` | **$M_w$**: $18{,}500\text{ Da}$ ($\text{PDI}=1.42$)
* **Dry $T_g$**: **$393.15\text{ K}$ ($120.0^\circ\text{C}$)** (*Sarabu et al., Pharmaceutics 2020; Shin-Etsu AQOAT Technical Brochure*)
* **True Skeletal Density**: **$1.28\text{ g/cm}^3$** (Loose bulk: $0.38\text{ g/cm}^3$)
* **HSP**: $\delta_D = 18.50,\; \delta_P = 11.20,\; \delta_H = 8.90\ (\delta_t = 23.37\ \text{MPa}^{1/2})$ — *Hansen 2007 / Monograph*
* **Repeat-Unit SMILES**: `*OC1C(OC(=O)C)C(OC(=O)CCC(=O)O)C(COCC(C)O)C(O1)O*`

### 4. HPMCP HP-55 (`POL-0004`)
* **Chemical Name**: Hypromellose Phthalate (Phthalyl 27–35%) | **Family / Class**: Cellulosic / Enteric
* **Regulatory**: USP-NF / Ph. Eur. / JP | **Supplier Grade**: Shin-Etsu `HP-55` | **$M_w$**: $84{,}000\text{ Da}$ ($\text{PDI}=1.87$)
* **Dry $T_g$**: **$421.15\text{ K}$ ($148.0^\circ\text{C}$)** (*Shin-Etsu HPMCP HP-55 TDS*)
* **True Skeletal Density**: **$1.28\text{ g/cm}^3$** (Loose bulk: $0.35\text{ g/cm}^3$)
* **HSP**: $\delta_D = 19.29,\; \delta_P = 5.46,\; \delta_H = 19.03\ (\delta_t = 27.64\ \text{MPa}^{1/2})$ — *H-V-K Calculated*
* **Repeat-Unit SMILES**: `*OC1C(OC(=O)c2ccccc2C(=O)O)C(OCC(C)O)C(OC(*)C1COC)O`

### 5. PVA 4-88 (`POL-0005`)
* **Chemical Name**: Polyvinyl Alcohol (86.7–88.7% hydrolyzed) | **Family / Class**: Vinylic / Neutral
* **Regulatory**: Ph. Eur. / USP | **Supplier Grade**: Merck MilliporeSigma `Parteck® MXP` | **$M_w$**: $102{,}309\text{ Da}$ ($\text{PDI}=3.28$)
* **Dry $T_g$**: **$358.15\text{ K}$ ($85.0^\circ\text{C}$)** (*Thomas et al., Polymer 2018; Tsioptsias et al., 2023; Merck Parteck MXP TDS*)
* **True Skeletal Density**: **$1.26\text{ g/cm}^3$** (Loose bulk: $0.55\text{ g/cm}^3$)
* **HSP**: $\delta_D = 17.00,\; \delta_P = 9.00,\; \delta_H = 18.00\ (\delta_t = 26.34\ \text{MPa}^{1/2})$ — *Hansen 2007 / Monograph*
* **Repeat-Unit SMILES**: `*CC(*)O`

### 6. PVAP (`POL-0006`)
* **Chemical Name**: Polyvinyl Acetate Phthalate (Phthalyl 55–62%, Acetyl 10–15%) | **Family / Class**: Vinylic / Enteric
* **Regulatory**: USP-NF | **Supplier Grade**: Colorcon `Phthalavin®` | **$M_w$**: $55{,}000\text{ Da}$ ($\text{PDI}=2.20$)
* **Dry $T_g$**: **$383.15\text{ K}$ ($110.0^\circ\text{C}$)** (*Colorcon Phthalavin Technical Brochure* — high-$T_g$ phthalate transition domain)
* **True Skeletal Density**: **$1.25\text{ g/cm}^3$** (Loose bulk: $0.40\text{ g/cm}^3$)
* **HSP**: $\delta_D = 17.55,\; \delta_P = 3.37,\; \delta_H = 9.81\ (\delta_t = 20.39\ \text{MPa}^{1/2})$ — *H-V-K Calculated*
* **Repeat-Unit SMILES**: `*CC(*)OC(=O)c1ccccc1C(=O)O.*CC(*)OC(C)=O`

### 7. PVP K30 (`POL-0007`)
* **Chemical Name**: Polyvinylpyrrolidone (Povidone K27–32) | **Family / Class**: Vinylic / Neutral
* **Regulatory**: Ph. Eur. / USP / JP | **Supplier Grade**: BASF `Kollidon® 30` | **$M_w$**: $49{,}000\text{ Da}$ ($\text{PDI}=4.08$)
* **Dry $T_g$**: **$426.80\text{ K}$ ($153.65^\circ\text{C}$)** (*Alshehri et al., Pharmaceutics 2020; BASF Kollidon 30 TDS*)
* **True Skeletal Density**: **$1.20\text{ g/cm}^3$** (Loose bulk: $0.40\text{–}0.45\text{ g/cm}^3$)
* **HSP**: $\delta_D = 20.44,\; \delta_P = 13.67,\; \delta_H = 6.86\ (\delta_t = 25.53\ \text{MPa}^{1/2})$ — *Hansen 2007 / Monograph*
* **Repeat-Unit SMILES**: `*CC(*)N1CCCC1=O`

### 8. PVPVA 64 (`POL-0008`)
* **Chemical Name**: Copovidone (Vinylpyrrolidone–Vinyl Acetate 60:40 w/w Copolymer) | **Family / Class**: Vinylic / Neutral
* **Regulatory**: Ph. Eur. / USP / JP | **Supplier Grade**: BASF `Kollidon® VA 64` | **$M_w$**: $57{,}500\text{ Da}$ ($\text{PDI}=3.48$)
* **Dry $T_g$**: **$378.15\text{ K}$ ($105.0^\circ\text{C}$)** (*BASF Kollidon VA 64 Technical Information*)
* **True Skeletal Density**: **$1.20\text{ g/cm}^3$** (Loose bulk: $0.28\text{–}0.38\text{ g/cm}^3$)
* **HSP**: $\delta_D = 19.50,\; \delta_P = 11.20,\; \delta_H = 7.80\ (\delta_t = 23.81\ \text{MPa}^{1/2})$ — *Hansen 2007 / Monograph*
* **Repeat-Unit SMILES**: `*CC(*)N1CCCC1=O.*CC(*)OC(=O)C`

---

## Epistemological Modeling Notes

1. **Cellulosic Statistical Substitution**: Monomer repeat-unit SMILES for cellulosics (`HPMCAS-MF`, `HPMCP-55`) provide topological H-bond donor/acceptor counts for $s_{\text{desc}}$, while macroscopic thermodynamics ($s_{\text{HSP}}, s_\chi, s_{\text{GT}}$) are anchored to measured supplier properties ($T_g$, true density, HSP).
2. **Hygroscopic Moisture Sensitivity**: PVP K30 and PVPVA 64 exhibit strong water-plasticization depression when exposed to humid ambient storage; dry DSC baselines assume sealed anhydrous formulations prior to accelerated ICH stability challenge (`40 °C / 75% RH`).
3. **Neutral vs. Ionizable Enteric Carriers**: Enteric carriers (`Eudragit L 100`, `HPMCAS-MF`, `HPMCP-55`, `PVAP`) provide solid-state miscibility and $T_g$ elevation in the solid matrix, alongside pH-triggered intestinal dissolution release above $\mathrm{pH}\ 5.0\text{–}6.0$ (out of scope for the solid-state screening engine, requiring solution-state validation).

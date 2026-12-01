# Polymer Repeat-Unit SMILES, Copolymer Stoichiometry & RDKit Validation Methodology

**Platform**: PharmaPolySCOPE (`v2.0.0`, Drug- & Polymer-Agnostic Variable-K ASD Screening)  
**Author & Maintainer**: Tushar Mathapati ([ORCID: 0009-0001-8566-7589](https://orcid.org/0009-0001-8566-7589))  
**Verification Script**: [`scripts/validate_polymer_smiles.py`](../scripts/validate_polymer_smiles.py)  
**Automated Contract Tests**: [`tests/test_polymer_smiles_contract.py`](../tests/test_polymer_smiles_contract.py) & [`tests/v2/test_cheminformatics_integrity.py`](../tests/v2/test_cheminformatics_integrity.py)

---

## 1. Purpose & Design Scope

Unlike small-molecule APIs—which possess a unique covalent connectivity table encoded cleanly by canonical isomeric SMILES and an `InChIKey`—pharmaceutical polymers are **macromolecular ensembles** characterized by repeating constitutional repeat units (CRUs), backbone tacticity, substitution distributions (especially in semisynthetic cellulosics such as HPMCAS and HPMCP), molecular weight polydispersity ($M_w / M_n$), and random or graft copolymer compositions.

In PharmaPolySCOPE, the polymer `monomer_smiles` field serves a strictly defined physical role: **it supplies RDKit 2D structural repeat-unit / component fragment proxies exclusively for criterion $s_{\text{desc}}$**, while bulk thermodynamic miscibility ($s_{\text{HSP}}$, $s_\chi$) and segmental mobility ($s_{\text{GT}}$) are governed directly by curated Hansen Solubility Parameters, $T_g$, true skeletal density, and optional $M_n$.

| What Polymer SMILES Governs (`s_desc`) | What Bulk Constants Govern (`s_HSP`, `s_chi`, `s_GT`) |
| :--- | :--- |
| `NumHDonors` (HBD, sub-weight $0.3$) | `hsp_delta_d`, `hsp_delta_p`, `hsp_delta_h` ($\delta_D, \delta_P, \delta_H$) |
| `NumHAcceptors` (HBA, sub-weight $0.3$) | `density_g_cm3` (**true skeletal density**, $1.10\text{–}1.35\ \text{g/cm}^3$) |
| `TPSA` (Topological Polar Surface Area, sub-weight $0.2$) | `tg_k` (dry-state DSC $T_g$ in Kelvin) |
| `NumAromaticRings` (sub-weight $0.2$) | `mn_da` (optional $M_n$ for secondary spinodal $\chi_c$ only) |

> **Schema Naming Convention**: The field retains the identifier `monomer_smiles` across CSVs, Pydantic models, and `Polymer.from_dict` for full backward compatibility across v1.5 and v2.0 APIs, while semantically storing **canonical repeat-unit proxies** (`*...*` / `[*]...[*]`) rather than unreacted olefinic monomers (`C=C`).

---

## 2. How $s_{\text{desc}}$ Computes Polymer–API Structural Similarity

Implemented in `src/asd_mcda/compatibility/matrix.py` (`CompatibilityMatrix.compute_s_desc`), structural complementarity between an API $d$ and candidate polymer $p$ compares four intensive/repeat-unit descriptors extracted via `asd_mcda.utils.rdkit_wrapper.compute_2d_descriptors`:

$$\text{match}_x = \max\!\left(0,\; 1 - \frac{|x_d - x_p|}{\max(x_d,\; x_p,\; 1)}\right), \qquad x \in \{\text{NumHDonors},\; \text{NumHAcceptors}\}$$

$$\text{prox}_{\text{TPSA}} = \max\!\left(0,\; 1 - \frac{|\text{TPSA}_d - \text{TPSA}_p|}{200}\right), \qquad \text{ratio}_{\text{arom}} = \frac{\min(a_d,\; a_p)}{\max(a_d,\; a_p,\; 1)}$$

$$s_{\text{desc}} = 0.3\,\text{match}_{\text{HBD}} + 0.3\,\text{match}_{\text{HBA}} + 0.2\,\text{prox}_{\text{TPSA}} + 0.2\,\text{ratio}_{\text{arom}}$$

Because `s_desc` compares a single API molecule against `polymer.get_weighted_2d_descriptors()`, **representation symmetry** directly affects `s_desc`:
- Representing an unpolymerized vinyl monomer (`C=C` instead of `-CH2-CH-` with `[*]` attachment dummy atoms) alters bond saturation cleanly only marginally for HBD/HBA/TPSA on neutral vinyls, but violates constitutional repeat-unit chemistry and can corrupt group hybridization.
- Concatenating multiple repeat units with dot (`.`) vs. pipe (`|`) has fundamentally different mathematical behavior (Section 4).

---

## 3. Standardizing Constitutional Repeat Units (CRUs) with Dummy Atoms (`*` / `[*]`)

For any linear vinyl, acrylate, methacrylate, cyclic lactam, ester, or ether backbone, represent each repeat unit with **two wildcard attachment points (`*` or `[*]`, RDKit atomic number 0)** marking where adjacent repeat units polymerize head-to-tail:

| Polymer Family / Monomer Unit | Unreacted Monomer (`C=C`) — **Avoid** | Standardized CRU Proxy (`[*]...[*]`) — **Use** | RDKit `2026.03.6` Verification |
| :--- | :--- | :--- | :--- |
| **Polyvinylpyrrolidone (PVP / VP unit)** | `C=CN1CCCC1=O` | `[*]CC([*])N1CCCC1=O` | 10 atoms, `wc=2`, `HBD=0, HBA=1, TPSA=20.31` |
| **Vinyl Acetate (VA unit)** | `C=COC(=O)C` | `[*]CC([*])OC(=O)C` | 8 atoms, `wc=2`, `HBD=0, HBA=2, TPSA=26.30` |
| **N-Vinylcaprolactam (VCap unit)** | `C=CN1CCCCCC1=O` | `[*]CC([*])N1CCCCCC1=O` | 12 atoms, `wc=2`, `HBD=0, HBA=1, TPSA=20.31` |
| **Polyethylene Glycol / EO Spacer (PEG)** | `C1CO1` | `[*]OCC[*]` | 5 atoms, `wc=2`, `HBD=0, HBA=1, TPSA=9.23` |
| **Methyl Methacrylate (MMA unit)** | `CC(=C)C(=O)OC` | `[*]CC([*])(C)C(=O)OC` | 9 atoms, `wc=2`, `HBD=0, HBA=2, TPSA=26.30` |
| **DMAEMA (Eudragit E PO cationic unit)** | `CC(=C)C(=O)OCCN(C)C` | `[*]CC([*])(C)C(=O)OCCN(C)C` | 13 atoms, `wc=2`, `HBD=0, HBA=3, TPSA=29.54` |
| **Butyl Methacrylate (BMA unit)** | `CC(=C)C(=O)OCCCC` | `[*]CC([*])(C)C(=O)OCCCC` | 12 atoms, `wc=2`, `HBD=0, HBA=2, TPSA=26.30` |

> **Why `*` Works in RDKit `compute_2d_descriptors`**: RDKit assigns atomic number `0` (dummy/wildcard) to `*`, leaving `NumHDonors`, `NumHAcceptors`, `TPSA`, and `NumAromaticRings` invariant across aliphatic carbon backbone caps while preserving the exact saturated `sp3` carbon valences of the polymerized chain.

---

## 4. Copolymer Aggregation: Pipe-Weighted Intensive (`|`) vs. Dot-Joined Extensive (`.`)

PharmaPolySCOPE (`src/asd_mcda/polymer/polymer_library.py`) parses `monomer_smiles` in two distinct ways:

### A. Pipe-Delimited Copolymers (`A|B`) with `copolymer_mole_fractions` — **Recommended for New Custom Copolymers**
When `|` appears in `monomer_smiles`, `Polymer.from_dict` splits the string into a list of canonicalized SMILES fragments `[s_1, s_2, ...]` and `Polymer.get_weighted_2d_descriptors()` computes the **intensive mole-fraction weighted average**:

$$\overline{D}_k(p) = \sum_{j=1}^{m} x_j \, D_{k,\text{RDKit}}(s_j), \qquad \sum_{j=1}^{m} x_j = 1$$

- Note that `Polymer.from_dict` reads `copolymer_mole_fractions` directly without internal re-normalization, so user-supplied fractions must sum to `1.0` (verified in [`scripts/validate_polymer_smiles.py`](../scripts/validate_polymer_smiles.py)). If omitted, equal weighting $x_j = 1/m$ is used.
- When `|` lists duplicate fragments with appropriately halved mole fractions, $\overline{D}_k(p)$ is **strictly scale-invariant**.

### B. Dot-Joined Multi-Component SMILES (`A.B`) — **Preserved Extensive Behavior**
When `.` separates components inside a single SMILES string without `|`, RDKit treats `A.B` as a single disconnected molecular graph and sums HBD, HBA, TPSA, and aromatic rings **extensively across all fragments in that string**.

**Concrete Copovidone (PVPVA 64, 60:40 w/w VP:VA) Contrast — Live `RDKit 2026.03.6` Verification**:
- **Dot-joined (`*CC(*)N1CCCC1=O.*CC(*)OC(=O)C`)**: Sums 1 VP + 1 VA -> `HBD = 0`, `HBA = 3` (`1 + 2`), `TPSA = 46.61` (`20.31 + 26.30`).
- **Pipe-weighted (`*CC(*)N1CCCC1=O|*CC(*)OC(=O)C` with `copolymer_mole_fractions = 0.5374|0.4626`)**: Averages 1 repeat unit intensively -> `HBD = 0.0`, `HBA = 1.4626`, `TPSA = 23.0807`.

Because mixing dot-joined (`A.B`) and pipe-weighted (`A|B`) rows inside the same cohort systematically doubles HBA/TPSA magnitudes for dot-joined copolymers relative to homopolymers, **all newly authored custom polymer libraries should use pipe-delimited `|` repeat units with explicit mole fractions summing to `1.0`**. Meanwhile, [`data/verified_n8_polymers.csv`](../data/verified_n8_polymers.csv) retains its dot-joined historical strings untouched so published `DRG-0001` (Itraconazole) and `DRG-0002` (Fenofibrate) $N=8$ reference benchmarks remain bit-for-bit reproducible.

---

## 5. Mass Fraction ($w_j$) to Mole Fraction ($x_j$) Conversion

Commercial polymer technical datasheets (e.g., BASF Kollidon VA 64, BASF Soluplus, Evonik Eudragit grades) almost always specify monomer compositions by **mass (w/w%)** or **monomer feed weight ratio**, whereas `copolymer_mole_fractions` requires **mole fractions ($x_j$)**:

$$n_j = \frac{w_j}{M_j}, \qquad x_j = \frac{n_j}{\sum_{k=1}^{m} n_k}$$

where $M_j$ is the constitutional repeat-unit molar mass ($\text{g mol}^{-1}$).

### Worked Examples (Verified by `mass_fractions_to_mole_fractions`)

1. **Copovidone / PVPVA 64 (60:40 w/w VP : VA)**
   - Repeat-unit molar masses: $M_{\text{VP}} = 111.14\ \text{g/mol}$, $M_{\text{VA}} = 86.09\ \text{g/mol}$
   - $n_{\text{VP}} = 0.60 / 111.14 = 0.0053986$, $n_{\text{VA}} = 0.40 / 86.09 = 0.0046463$
   - **Mole fractions (`|`)**: `0.5374|0.4626` (VP : VA molar)

2. **Soluplus (PEG 6000 / VCap / VA graft copolymer, 13:57:30 w/w EO : VCap : VA)**
   - Repeat-unit molar masses: $M_{\text{VCap}} = 139.20\ \text{g/mol}$, $M_{\text{VA}} = 86.09\ \text{g/mol}$, $M_{\text{EO}} = 44.05\ \text{g/mol}$
   - $n_{\text{VCap}} = 0.57 / 139.20 = 0.0040948$, $n_{\text{VA}} = 0.30 / 86.09 = 0.0034847$, $n_{\text{EO}} = 0.13 / 44.05 = 0.0029512$
   - **Mole fractions (`|`)**: `0.3888|0.3309|0.2802` (VCap : VA : EO molar)

---

## 6. Special Considerations for Cellulosics & Polyelectrolytes

- **Semisynthetic Cellulosics (HPMC, HPMCAS, HPMCP)**: Unlike uniform addition copolymers, substituted anhydroglucose (AGU) chains carry statistically distributed methoxy, hydroxypropoxy, acetyl, succinoyl, and/or phthalyl groups expressed as **Degree of Substitution (DS)** or **Molar Substitution (MS)** across C2/C3/C6 hydroxyl positions (for instance, `HPMC E5` proxy `[*]OC1C(O)C(OC)C(COCC(C)O)C(O1)O[*]` gives `19 atoms, wc=2, HBD=2, HBA=7, TPSA=86.61`). Representative single-AGU proxies capture polar-group identity cleanly; when quantitative DS/MS accuracy is required across grades, build a multi-substitute micro-ensemble separated by `|` weighted by exact substituted AGU fractions.
- **Permanently Charged / Ionic Methacrylates (e.g., Eudragit RL PO)**: Quaternary ammonium monomers such as TMAEMA-Cl (`*CC(*)(C)C(=O)OCC[N+](C)(C)C`) carry explicit `+1` nitrogen valence in RDKit (`formal_charge = +1`). Avoid omitting counterions only inconsistently—remember `s_desc` evaluates HBD/HBA/TPSA/aromatic rings directly from heavy-atom functional types (`N+` has zero lone pairs and zero HBA count, whereas the ester carboxyl contributes 2 HBA).
- **BigSMILES Indexing**: When archiving external polymer monographs or FAIR datasets, include standard BigSMILES notation alongside your PharmaPolySCOPE `monomer_smiles` proxy in metadata comments or dossier logs, keeping `monomer_smiles` strictly RDKit-parsable.

---

## 7. Pre-Screening 5-Gate Validator & Live `RDKit 2026.03.6` Audit Results

[`scripts/validate_polymer_smiles.py`](../scripts/validate_polymer_smiles.py) enforces five validation checks before any polymer library enters MCDA screening (`validate_polymer_repeat_units` in [`src/asd_mcda/v2/chemistry.py`](../src/asd_mcda/v2/chemistry.py) runs Gate 1–2 directly in core execution):

1. **RDKit Parse & Valence Sanitization**: `Chem.MolFromSmiles(frag, sanitize=True)` rejects syntax typos and illegal hypervalences (`ChemicalStructureError`).
2. **Non-Empty String / Parsed List Parity**: Handles both raw pipe-delimited CSV strings and already-parsed `Polymer.from_dict` `list[str]` copolymers.
3. **Repeat-Unit Attachment Accounting**: Reports wildcard atom (`*`, atomic num `0`) counts and connected-component topology.
4. **Formal Charge Transparency**: Logs per-fragment net formal charge (e.g., `0` neutral vs. `+1` quaternary ammonium).
5. **Copolymer Intensive Descriptor Audit**: Evaluates `Polymer.get_weighted_2d_descriptors()` and confirms HBD, HBA, TPSA, and aromatic-ring counts are finite and non-NaN.

### Live Verification Summary (`RDKit 2026.03.6` — `data/verified_n8_polymers.csv`)

| Polymer ID | Polymer Name | Parse Mode | Components | Wildcards | HBD | HBA | TPSA | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `POL-0001` | Eudragit L 100 | `single_graph_or_dot` | 2 | 4 | 1.0 | 3.0 | 63.60 | PASS |
| `POL-0002` | Eudragit RL PO | `single_graph_or_dot` | 3 | 6 | 0.0 | 6.0 | 78.90 | PASS |
| `POL-0003` | HPMCAS-MF | `single_graph_or_dot` | 1 | 2 | 2.0 | 10.0 | 147.05 | PASS |
| `POL-0004` | HPMCP-55 | `single_graph_or_dot` | 1 | 2 | 3.0 | 9.0 | 140.98 | PASS |
| `POL-0005` | PVA 4-88 | `single_graph_or_dot` | 1 | 2 | 1.0 | 1.0 | 20.23 | PASS |
| `POL-0006` | PVAP | `single_graph_or_dot` | 2 | 4 | 1.0 | 5.0 | 89.90 | PASS |
| `POL-0007` | PVP K30 | `single_graph_or_dot` | 1 | 2 | 0.0 | 1.0 | 20.31 | PASS |
| `POL-0008` | PVPVA 64 | `single_graph_or_dot` | 2 | 4 | 0.0 | 3.0 | 46.61 | PASS |

### Live Verification Summary (`templates/custom_polymers_template.csv`)

| Polymer ID | Carrier Template | Parse Mode | Components | Wildcards | HBD | HBA | TPSA | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `CUST-POL-01` | Custom Homopolymer Carrier | `single_graph_or_dot` | 1 | 2 | 0.0 | 1.0 | 20.31 | PASS |
| `CUST-POL-02` | Custom Copolymer Carrier | `pipe_weighted_copolymer` | 2 | 4 | 0.5 | 1.5 | 31.80 | PASS |

### Run Validator & Contract Tests

```bash
python scripts/validate_polymer_smiles.py --csv data/verified_n8_polymers.csv
python scripts/validate_polymer_smiles.py --csv templates/custom_polymers_template.csv
pytest tests/test_polymer_smiles_contract.py -v
```

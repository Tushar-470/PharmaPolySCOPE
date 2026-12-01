# User Guide — Generalized CLI & Python Workflow

**Platform**: PharmaPolySCOPE (`v2.0.0`)  
**Developer Attribution**: Developed by Tushar Mathapati  

---

## 1. Generalized Command-Line Interface (`pharmapolyscope`)

Screen **any drug JSON** against **any custom polymer CSV** from the terminal:

```bash
pharmapolyscope screen \
  --drug templates/custom_drug_template.json \
  --polymers data/verified_n8_polymers.csv \
  --loading 0.30 \
  --seed 42 \
  --mode exploratory \
  --out results/my_api_screen
```

### Key Flags

| Flag | Default | Description |
| :--- | :---: | :--- |
| `--drug` | Required | Path to API JSON profile (`Drug.from_dict` or InputGenerator schema) |
| `--polymers` | Required | Path to candidate polymers CSV (`PolymerLibrary.from_csv` schema) |
| `--ahp` | Authoritative $4 \times 4$ | Optional custom $4 \times 4$ JSON matrix ordered `[s_HSP, s_chi, s_desc, s_GT]` |
| `--loading` | `0.30` | Target API weight fraction ($0 < w_1 < 1$) |
| `--seed` | `42` | Deterministic RNG seed for Monte Carlo UQ & Morris sensitivity |
| `--mc-iterations` | `10000` | Monte Carlo replicates (`0` disables UQ for fast deterministic checks) |
| `--morris-trajectories` | `10` | Morris sensitivity trajectories (`0` disables Morris SA) |
| `--variance-threshold` | `0.95` | Cumulative explained variance cutoff for Dynamic-$K$ PCA |
| `--mode` | `exploratory` | `research` enforces `validation_status == "validated"`; `exploratory` allows drafts |
| `--out` | `None` | Output directory writing `ranking.csv`, `compatibility_scores.csv`, `decision_report.json`, `provenance_manifest.json`, and `decision_report.md` |

---

## 2. Customizing APIs and Polymer Libraries

- Copy `templates/custom_drug_template.json` to add any small-molecule API (`canonical_smiles`, `tm_k`, `hsp_delta_d/p/h`, `hsp_ro`, `molar_volume_cm3_mol`, `density_crystalline_g_cm3` or `density_amorphous_g_cm3`, optional `tg_k`).
- Copy `templates/custom_polymers_template.csv` to evaluate arbitrary homopolymers and copolymers (use repeat-unit `[*]...[*]` proxies and separate multiple monomers and **mole fractions** summing to `1.0` with `|`, e.g., `0.5374|0.4626` for 60:40 w/w copovidone; validate with `python scripts/validate_polymer_smiles.py --csv <your_polymers.csv>`). Leaving `mn_da` blank is supported seamlessly (`chi_c` and Gate 2 adapt cleanly without failing). See [`POLYMER_SMILES_METHODOLOGY.md`](POLYMER_SMILES_METHODOLOGY.md) for mass-to-mole conversion rules, cellulosic/ionic guidance, and `|` vs `.` behavior.

---

## 3. Legacy `v1.5` Reference Runner (Frozen Regression Only)

To reproduce the historical immutable `v1.5.0-FOUR-CRITERION-FREEZE` Indomethacin + 5-polymer run:

```bash
python -m asd_mcda.cli --config config/workflow/workflow_config.yaml
```

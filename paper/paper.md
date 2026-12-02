---
title: 'PharmaPolySCOPE: An Open-Source, Drug- and Polymer-Agnostic Variable-K Multi-Criteria Platform for Amorphous Solid Dispersion Carrier Screening'
tags:
  - Python
  - pharmaceutics
  - amorphous solid dispersion
  - polymer screening
  - Flory-Huggins
  - Hansen solubility parameters
  - TOPSIS
  - uncertainty quantification
  - sensitivity analysis
authors:
  - name: Tushar Mathapati
    orcid: 0009-0001-8566-7589
    equal-contrib: false
    affiliation: 1
affiliations:
  - name: Department of Pharmaceutics, Dr. D. Y. Patil College of Pharmacy, Akurdi, Pune, Maharashtra, India
    index: 1
date: 30 November 2026
bibliography: paper.bib
---

# Summary

Selecting thermally stabilizing and thermodynamically miscible polymeric carriers for amorphous solid dispersions (ASDs) is a central bottleneck in formulating poorly water-soluble active pharmaceutical ingredients (APIs). Existing computational workflows frequently suffer from single-drug parameter hardcoding, fixed dimensionality assumptions, opaque heuristic weights, silent default fallbacks on missing physicochemical inputs, and lack of rank-stability uncertainty auditing. **PharmaPolySCOPE** (`asd_mcda` / `pharmapolyscope`) is an open-source, drug- and polymer-agnostic decision-support platform that integrates classical polymer-solution thermodynamics with geometric multi-criteria decision analysis, strict cryptographic provenance, Monte Carlo robustness propagation, and global sensitivity analysis across arbitrary small-molecule APIs and custom candidate polymer libraries.

# Statement of Need

During early-stage ASD development, formulation scientists routinely balance competing thermodynamic miscibility drivers (Hansen Solubility Parameters and Flory–Huggins $\chi$) against kinetic anti-plasticization margins ($T_{g,\text{mix}}$ from Gordon–Taylor / Simha–Boyer equations) and molecular-level hydrogen-bonding or polar complementarity. However, spreadsheet-based or ad hoc weighted-sum ranking scripts typically double-count collinear metrics without orthogonalization, fail silently when molecular weight ($M_n$) or experimental amorphous density is absent, and present single deterministic point rankings as final answers despite substantial uncertainty in group-contribution solubility parameters ($\pm 0.5\text{–}1.5\ \text{MPa}^{1/2}$) and dry-state glass transition measurements.

PharmaPolySCOPE addresses these methodological and usability gaps by providing formulation scientists and cheminformatics researchers with:

1. **Strict Zero-Silent-Fallback Input Validation**: Using RDKit (`rdkit >= 2024.3.5`) for structural canonicalization, InChIKey derivation, and 2D descriptor calculation (including mole-fraction weighted copolymer descriptors), PharmaPolySCOPE rejects malformed valences and refuses to substitute missing drug density or molar volume silently from other compounds.
2. **Dynamic Variable-$K$ Correlation PCA**: Criteria scores $\mathbf{S} = [s_{\text{HSP}}, s_\chi, s_{\text{desc}}, s_{\text{GT}}]$ are cohort-standardized ($z$-scored, $\mathrm{ddof}=0$) and decomposed via correlation PCA to retain the minimum dimensionality $K$ explaining $\ge 95\%$ cumulative variance, guarded by a Davis–Kahan boundary eigengap ($\delta_K = \lambda_K - \lambda_{K+1}$) warning/blocking protocol.
3. **Metric-Tensor SP-PRP-TOPSIS with Physical-Space AHP**: Rather than assigning post-hoc weights directly to rotated principal components whose biological meaning shifts across drug cohorts, expert preferences are elicited on the fixed $4 \times 4$ physical criteria space (governed by Saaty's $\mathrm{CR} < 0.08$ gate) and mapped deterministically via metric tensor $\mathbf{M} = \mathbf{W}^{1/2} \mathbf{V}_K$ to yield TOPSIS closeness coefficients $C_L \in [0, 1]$.
4. **Stochastic Decision Robustness & Sensitivity Auditing**: Each analysis pairs deterministic $C_L$ rankings with $10{,}000$-replicate Monte Carlo propagation (perturbing both compatibility scores and log-space AHP judgments while recomputing PCA/K per replicate) to compute candidate selection probability $P(\text{top-1})$ and expected rank $\mathbb{E}[R]$, alongside Morris elementary-effects global sensitivity screening ($\mu^*, \sigma$).
5. **Accessible Interfaces & Reproducible Provenance**: Accessible identically via a generalized CLI (`pharmapolyscope screen --drug ... --polymers ...`), a Python SDK, and a FastAPI + React local-first web application exporting deterministic JSON, CSV, Excel, Markdown, and 14-page ReportLab PDF technical reports sealed with canonical SHA-256 analysis fingerprints.

# Architecture and Reproducibility Benchmarks

PharmaPolySCOPE v2.0.0 preserves byte-for-byte SHA-256 regression parity against its immutable `v1.5.0-FOUR-CRITERION-FREEZE` reference core while isolating the generalized Variable-$K$ engine (`src/asd_mcda/v2/`), generalized CLI (`src/asd_mcda/pharmapolyscope_cli.py`), FastAPI service layer (`backend/`), and React dashboard (`frontend/`). Using the same reproducible engine (`seed = 42`, $30\%\ \text{w/w}$ drug loading) across distinct model APIs and polymer libraries yields transparent, cohort-dependent ranking discrimination—for example, prioritizing **HPMCAS-MF** ($C_L = 0.6823$, $P(\text{top-1}) = 91.53\%$) for weakly basic Itraconazole (`DRG-0001`) versus **PVAP** ($C_L = 0.6954$, $P(\text{top-1}) = 72.68\%$) for neutral Fenofibrate (`DRG-0002`) across the verified 8-polymer compendial cohort (`POL-0001`–`POL-0008`), and **Soluplus** ($C_L = 0.6864$, $P(\text{top-1}) = 57.05\%$) for weakly acidic Indomethacin (`IND-001-2026`) on the 5-polymer reference baseline.

All outputs explicitly report pre-experimental computational boundaries—$P(\text{top-1})$ quantifies numerical robustness within the thermodynamic and AHP uncertainty model rather than clinical or in vitro supersaturation probability—establishing clear criteria for prospective DSC, PXRD, and non-sink dissolution testing.

# Availability

PharmaPolySCOPE is distributed under the MIT License at <https://github.com/Tushar-470/PharmaPolySCOPE>, archived on Zenodo at DOI [`10.5281/zenodo.24736025`](https://doi.org/10.5281/zenodo.24736025) (Concept DOI: `10.5281/zenodo.24736024`), with interactive documentation at <https://tushar-470.github.io/PharmaPolySCOPE/>.

# References

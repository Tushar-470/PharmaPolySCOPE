# Known Methodological Limitations

**Platform**: PharmaPolySCOPE (Pharmaceutical Polymer Screening and Computational Optimization Platform)  
**Active Release**: `v2.0.0` (Variable-K SP-PRP-TOPSIS; reference baseline `v1.5.0-FOUR-CRITERION-FREEZE`)  
**Classification**: Pre-Laboratory Computational Prediction  
**Developer Attribution**: Developed by Tushar Mathapati ([ORCID: 0009-0001-8566-7589](https://orcid.org/0009-0001-8566-7589))  

---

## 1. Group Contribution Hansen Solubility Parameters

All polymer Hansen Solubility Parameter (HSP) components ($\delta_D, \delta_P, \delta_H$) in the active candidate library are **derived via the Hoftyzer–Van Krevelen (H-V-K) group contribution method**, not through direct experimental multi-solvent dissolution titration spheres.

An external calibration analysis against published experimental polymer solubility spheres ($n=10$ pharmaceutical polymers; Osakwe & Le, *ACS Omega* 2026;11(26):39417–39428, DOI: [`10.1021/acsomega.6c05058`](https://doi.org/10.1021/acsomega.6c05058)) characterized the following structural group-contribution errors:
- $\delta_D$ Mean Bias: $+2.37\text{ MPa}^{0.5}$
- $\delta_P$ Mean Bias: $+0.55\text{ MPa}^{0.5}$
- $\delta_H$ Mean Bias: $+3.98\text{ MPa}^{0.5}$
- Mean Euclidean Error: $6.32\text{ MPa}^{0.5}$

**Impact**: H-V-K calculations exhibit systematic polar overestimation, particularly for highly hydroxylated and hydrogen-bonding polymer repeat units. While stochastic Monte Carlo uncertainty quantification ($\pm 1.5\text{ MPa}^{0.5}$) captures ranking sensitivity, empirical multi-solvent testing remains necessary during experimental formulation.

---

## 2. Flory–Huggins $\chi$ Estimation Assumptions

The Flory–Huggins interaction parameter $\chi$ is approximated using the **Lindvig solubility parameter conversion** ($0.60\,\Delta\delta_D^2 + 0.25\,\Delta\delta_P^2 + 0.25\,\Delta\delta_H^2$) at $T = 298.15\text{ K}$, rather than from direct melting point depression DSC thermograms across drug–polymer blends.

---

## 3. Gordon–Taylor Anti-Plasticization Predictor

Gordon–Taylor composite $T_{g,\text{mix}}$ predictions employ the classical **Simha–Boyer constant ($K$)** under idealized volume-additivity assumptions. Specific non-covalent interactions (e.g. drug–polymer hydrogen bonding or charge transfer complexes) may cause positive or negative deviations from Gordon–Taylor ideality that require Kwei-parameter or experimental mDSC validation.

---

## 4. 2D Molecular Descriptor Invariance

The 2D descriptor score is invariant across the current five-polymer reference library ($s_{\text{desc}} = 0.2268$) due to functional-group matching, yielding zero empirical variance in this specific set. It remains structurally retained as an active computational decision criterion for future candidate library extensions.

---

## 5. Monte Carlo Uncertainty Sampling Boundaries

In v2.0.0, each Monte Carlo replicate ($N=10{,}000$) perturbs physical criterion scores ($\sigma_{\text{score}} = 0.05$) and log-space AHP judgments ($\sigma_{\text{AHP}} = 0.15$) with full PCA re-decomposition, dynamic $K$ selection, and strict $\mathrm{CR} < 0.08$ / eigengap blocking. The resulting $P(\text{top-1})$ probability quantifies **numerical ranking robustness under assumed score and weight dispersion**, and must not be conflated with physical manufacturing or clinical success rates.

---

## 6. Solid-State vs. Solution-State Scope & Customizability

- **Drug & Polymer Generalizability**: While the historical `v1.5.0` frozen benchmark targeted Indomethacin (`IND-001-2026`), **PharmaPolySCOPE v2.0.0** is fully **drug- and polymer-agnostic**—users can supply any SMILES-verified small-molecule API and any custom polymer/copolymer CSV via `pharmapolyscope screen` or the web UI, and supply custom $4 \times 4$ AHP preferences where formulation objectives differ.
- **Excluded Solution-State & Kinetic Phenomena**: PharmaPolySCOPE explicitly models **solid-state** miscibility, glass-transition elevation, and topological complementarity. Aqueous supersaturation maintenance ("spring-and-parachute" kinetics), polymer micellization, GI pH-shift enteric dissolution, solid-state proton transfer ($\Delta pK_a$), and process drying kinetics (spray-dryer outlet temperature, feed solvent effects) lie outside the solid-state model and require experimental testing (mDSC, PXRD, FTIR, pH-shift non-sink dissolution).

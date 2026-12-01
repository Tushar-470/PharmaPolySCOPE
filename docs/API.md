# API Reference Documentation

## `asd_mcda.drug`
- **`Drug`**: Immutable value object for API physicochemical profile.
  - `from_dict(data: dict) -> Drug`
  - `from_json(path: Path) -> Drug`
  - `estimate_tg() -> float`
  - `get_preferred_density() -> Tuple[float, str]`

## `asd_mcda.polymer`
- **`Polymer`**: Dataclass representing polymer carrier attributes.
- **`PolymerLibrary`**: Container collection for polymers.
  - `from_csv(path: Path, drug: Drug) -> PolymerLibrary`

## `asd_mcda.compatibility`
- **`HSPModel`**: Computes $R_a$, RED, $s_{\text{HSP}}$, and checks Gate 1.
- **`FloryHugginsModel`**: Computes Lindvig $\chi$, critical $\chi_c$, $s_{\chi}$.
- **`GordonTaylorModel`**: Computes $T_{g,\text{mix}}$ via Simha-Boyer $K$, Kwei $q$, $s_{\text{GT}}$.
- **`CompatibilityMatrix`**: Assembles $N \times 5$ raw score matrix $S$.

## `asd_mcda.v2` & Generalized CLI (`pharmapolyscope`)
- **`VariableKEngine`**: Dynamic-$K$ correlation PCA ($\ge 95\%$ variance), Davis–Kahan eigengap stability checks, external $4 \times 4$ physical-space AHP metric-tensor projection, and SP-PRP-TOPSIS ranking (`evaluate(...) -> VariableKDecisionSnapshot`).
- **`MonteCarloEngine`**: Per-replicate PCA re-decomposition and log-space AHP perturbation under strict $CR < 0.08$ and eigengap blocking (`run(...) -> MonteCarloSimulationResult`).
- **`MorrisSensitivityEngine`**: Trajectory-based elementary effects ($\mu, \mu^*, \sigma$) over compatibility scores and log-space AHP weights (`run(...) -> MorrisSensitivityResult`).
- **`pharmapolyscope_cli`**: Generalized entrypoint (`run_cli_screening(...)` / `pharmapolyscope screen --drug ... --polymers ...`) for arbitrary drug JSONs and polymer CSVs.

## Legacy Reference Modules (`v1.5.0-FOUR-CRITERION-FREEZE` — Frozen)
- **`PCAPreprocessor` / `CompositeCompatibilityIndex` / `FailureBoundaryMap`**: Preserved verbatim solely for v1.5 golden regression tests; excluded from active v2.0.0 production execution.

## `asd_mcda.uncertainty`
- **`MonteCarloUQ`**: Joint-distribution Monte Carlo ($N=10,000$) for decision confidence $P(\text{top-1})$.

## `asd_mcda.sensitivity`
- **`OATSensitivity`**: One-At-a-Time weight perturbations ($\times 0.5, \times 1.5$).
- **`MorrisSensitivity`**: Morris elementary effects ($\mu, \sigma$) screening.

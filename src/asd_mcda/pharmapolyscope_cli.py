"""Generalized Command-Line Interface for PharmaPolySCOPE.

Authoritative Variable-K SP-PRP-TOPSIS screening entrypoint supporting arbitrary
user-defined drug JSON profiles and polymer/excipient CSV libraries without
touching frozen v1.5 modules or v2 AST isolation guarantees.

Usage examples:
    pharmapolyscope screen \\
        --drug config/drugs/indomethacin.json \\
        --polymers data/verified_n8_polymers.csv \\
        --loading 0.30 \\
        --out results/custom_run

    pharmapolyscope version
"""

from __future__ import annotations

import argparse
import importlib.abc
import json
import sys
import typing
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import numpy as np
import pandas as pd


def _ensure_flory_huggins_compatibility() -> None:
    """Safely inject typing.Any into flory_huggins module without mutating builtins."""
    if "asd_mcda.compatibility.flory_huggins" in sys.modules:
        return

    class _FHMetaFinder(importlib.abc.MetaPathFinder):
        def find_spec(self, fullname, path, target=None):
            if fullname == "asd_mcda.compatibility.flory_huggins":
                for finder in sys.meta_path:
                    if finder is self:
                        continue
                    if hasattr(finder, "find_spec"):
                        spec = finder.find_spec(fullname, path, target)
                        if spec and spec.loader:
                            orig_loader = spec.loader

                            class _PatchedLoader:
                                def create_module(self, spec_arg):
                                    return orig_loader.create_module(spec_arg)

                                def exec_module(self, module):
                                    module.__dict__["Any"] = typing.Any
                                    orig_loader.exec_module(module)

                            spec.loader = _PatchedLoader()
                            return spec
            return None

    finder = _FHMetaFinder()
    sys.meta_path.insert(0, finder)
    try:
        import asd_mcda.compatibility.flory_huggins  # noqa: F401
    finally:
        if finder in sys.meta_path:
            sys.meta_path.remove(finder)


_ensure_flory_huggins_compatibility()

from asd_mcda.__version__ import __version__ as PACKAGE_VERSION
from asd_mcda.compatibility.flory_huggins import FloryHugginsModel
from asd_mcda.compatibility.gordon_taylor import GordonTaylorModel
from asd_mcda.compatibility.hsp_model import HSPModel
from asd_mcda.compatibility.matrix import CompatibilityMatrix
from asd_mcda.drug.drug_profile import Drug
from asd_mcda.polymer.polymer_library import PolymerLibrary
from asd_mcda.v2.engine import VariableKEngine
from asd_mcda.v2.models import CANONICAL_CRITERIA_ORDER
from asd_mcda.v2.provenance import (
    ENGINE_VERSION,
    METHODOLOGY_VERSION,
    to_canonical_json,
)
from asd_mcda.v2.sensitivity import MorrisSensitivityEngine
from asd_mcda.v2.uncertainty import MonteCarloEngine


# Authoritative 4x4 physical-space AHP pairwise matrix [s_HSP, s_chi, s_desc, s_GT]
DEFAULT_V2_AHP_MATRIX: np.ndarray = np.array(
    [
        [1.0, 2.0, 3.0, 2.0],
        [0.5, 1.0, 5.0, 2.0],
        [1.0 / 3.0, 0.2, 1.0, 0.5],
        [0.5, 0.5, 2.0, 1.0],
    ],
    dtype=np.float64,
)


def _normalize_drug_payload(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize optional shorthand/InputGenerator drug JSON keys into Drug.from_dict schema."""
    payload = dict(raw)
    aliases = {
        "drug_id": "entity_id",
        "generic_name": "name",
        "tm_k": "tm_K",
        "tg_k": "tg_K",
        "density_crystalline_g_cm3": "true_density_g_cm3",
        "hsp_delta_d": "delta_D",
        "hsp_delta_p": "delta_P",
        "hsp_delta_h": "delta_H",
        "molar_volume_cm3_mol": "molar_volume",
        "hsp_ro": "ro",
    }
    for target_key, alias_key in aliases.items():
        if target_key not in payload and alias_key in payload:
            payload[target_key] = payload[alias_key]
    if "validation_status" not in payload and "data_integrity_status" in payload:
        status_map = {"PASS": "validated", "CAUTION": "caution", "FAIL": "draft"}
        payload["validation_status"] = status_map.get(
            str(payload["data_integrity_status"]).upper(), "draft"
        )
    return payload


def _load_ahp_matrix(ahp_path: Optional[Path]) -> np.ndarray:
    """Load a user 4x4 AHP comparison matrix JSON or return the default v2 matrix."""
    if ahp_path is None:
        return DEFAULT_V2_AHP_MATRIX.copy()
    if not ahp_path.exists():
        raise FileNotFoundError(f"AHP matrix JSON not found: {ahp_path}")
    with open(ahp_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        if "matrix" in data:
            raw_mat = data["matrix"]
        elif "pairwise_matrix" in data:
            raw_mat = data["pairwise_matrix"]
        else:
            raise ValueError(
                f"AHP JSON must contain 'matrix' or 'pairwise_matrix'. Found keys: {list(data.keys())}"
            )
    elif isinstance(data, list):
        raw_mat = data
    else:
        raise ValueError("AHP JSON must be a 4x4 nested list or dict containing 'matrix'.")

    mat = np.asarray(raw_mat, dtype=np.float64)
    if mat.shape != (4, 4):
        raise ValueError(f"PharmaPolySCOPE v2 requires a 4x4 physical-space AHP matrix, got {mat.shape}.")
    return mat


def run_cli_screening(
    drug_path: Path,
    polymers_path: Path,
    ahp_path: Optional[Path] = None,
    loading: float = 0.30,
    seed: int = 42,
    mc_iterations: int = 10000,
    morris_trajectories: int = 10,
    variance_threshold: float = 0.95,
    mode: str = "exploratory",
    out_dir: Optional[Path] = None,
    red_threshold: float = 1.0,
) -> Dict[str, Any]:
    """Execute full Variable-K screening pipeline on arbitrary drug JSON & polymer CSV."""
    if not (0.0 < loading < 1.0):
        raise ValueError(f"--loading must be strictly between 0 and 1, got {loading}")
    if not drug_path.exists():
        raise FileNotFoundError(f"Drug JSON file not found: {drug_path}")
    if not polymers_path.exists():
        raise FileNotFoundError(f"Polymers CSV file not found: {polymers_path}")

    with open(drug_path, "r", encoding="utf-8") as f:
        raw_drug = json.load(f)
    drug_dict = _normalize_drug_payload(raw_drug)
    drug = Drug.from_dict(drug_dict)

    polymer_lib = PolymerLibrary.from_csv(polymers_path, drug)
    if len(polymer_lib.polymers) < 2:
        raise ValueError(
            f"Candidate cohort must contain at least 2 polymers for PCA standardization, found {len(polymer_lib.polymers)}."
        )

    mode_norm = mode.lower().strip()
    if mode_norm == "research":
        if drug.validation_status != "validated":
            raise ValueError(
                f"Research mode requires a validated drug profile (found '{drug.validation_status}'). Use --mode exploratory for draft inputs."
            )
        for p in polymer_lib.polymers:
            if p.validation_status != "validated":
                raise ValueError(
                    f"Research mode requires validated polymer profiles (polymer '{p.polymer_id}' has '{p.validation_status}'). Use --mode exploratory for draft inputs."
                )

    ahp_matrix = _load_ahp_matrix(ahp_path)

    comp_matrix = CompatibilityMatrix(
        drug=drug, polymer_library=polymer_lib, drug_loading_ww=loading
    )
    df_S = comp_matrix.build_matrix()
    scores = df_S[list(CANONICAL_CRITERIA_ORDER)].values.astype(np.float64)
    candidate_ids = df_S["polymer_id"].tolist()

    raw_polymers_df = pd.read_csv(polymers_path)
    polymers_records = raw_polymers_df.where(pd.notna(raw_polymers_df), None).to_dict(orient="records")

    engine = VariableKEngine()
    snapshot = engine.evaluate(
        scores=scores,
        pairwise_matrix=ahp_matrix,
        polymer_ids=candidate_ids,
        criteria_names=CANONICAL_CRITERIA_ORDER,
        drug_data=drug_dict,
        polymers_data=polymers_records,
        semantic_mode="standardized_space",
        variance_threshold=variance_threshold,
    )

    p_top1_map: Dict[str, float] = {}
    mc_res = None
    if mc_iterations > 0:
        mc_engine = MonteCarloEngine(engine=engine)
        mc_res = mc_engine.run(
            baseline_scores=scores,
            baseline_ahp_matrix=ahp_matrix,
            polymer_ids=candidate_ids,
            criteria_names=CANONICAL_CRITERIA_ORDER,
            num_replicates=mc_iterations,
            random_seed=seed,
            variance_threshold=variance_threshold,
        )
        p_top1_map = {r.polymer_id: float(r.p_top1) for r in mc_res.candidate_records}

    morris_res = None
    if morris_trajectories > 0:
        morris_engine = MorrisSensitivityEngine(engine=engine)
        morris_res = morris_engine.run(
            baseline_scores=scores,
            baseline_ahp_matrix=ahp_matrix,
            polymer_ids=candidate_ids,
            criteria_names=CANONICAL_CRITERIA_ORDER,
            num_trajectories=morris_trajectories,
            random_seed=seed,
            variance_threshold=variance_threshold,
        )

    hsp_model = HSPModel(drug, polymer_lib)
    fh_model = FloryHugginsModel(drug, polymer_lib)
    gt_model = GordonTaylorModel(drug, polymer_lib, loading)
    poly_map = {p.polymer_id: p for p in polymer_lib.polymers}
    score_lookup = df_S.set_index("polymer_id").to_dict(orient="index")

    ranking_rows: List[Dict[str, Any]] = []
    for idx, pid in enumerate(candidate_ids):
        poly = poly_map[pid]
        sc = score_lookup[pid]
        red_val = float(hsp_model.compute_red(poly))
        ra_val = float(hsp_model.compute_ra(poly))
        chi_val = float(fh_model.compute_chi(poly))
        chi_c = fh_model.compute_chi_critical(poly)
        tg_mix = float(gt_model.compute_tg_mix(poly, loading))
        p_t1 = float(p_top1_map.get(pid, 0.0))

        ranking_rows.append(
            {
                "rank": int(snapshot.metrics.ranks[idx]),
                "polymer_id": pid,
                "polymer_name": poly.polymer_name,
                "abbreviation": poly.abbreviation,
                "topsis_cl": round(float(snapshot.metrics.closeness_coefficients[idx]), 6),
                "distance_ideal_d_plus": round(float(snapshot.metrics.distance_to_ideal[idx]), 6),
                "distance_anti_ideal_d_minus": round(float(snapshot.metrics.distance_to_anti_ideal[idx]), 6),
                "p_top1": round(p_t1, 6) if mc_res else None,
                "p_top1_percent": round(p_t1 * 100.0, 2) if mc_res else None,
                "s_HSP": round(float(sc["s_HSP"]), 6),
                "s_chi": round(float(sc["s_chi"]), 6),
                "s_desc": round(float(sc["s_desc"]), 6),
                "s_GT": round(float(sc["s_GT"]), 6),
                "hsp_ra": round(ra_val, 4),
                "hsp_red": round(red_val, 4),
                "gate1_hsp_pass": bool(red_val <= red_threshold),
                "flory_huggins_chi": round(chi_val, 4),
                "flory_huggins_chi_c": round(float(chi_c), 4) if chi_c is not None else None,
                "gate2_fh_pass": bool(chi_val < chi_c) if chi_c is not None else None,
                "predicted_tg_mix_k": round(tg_mix, 2),
            }
        )

    ranking_rows.sort(key=lambda r: r["rank"])
    winner = ranking_rows[0]

    payload: Dict[str, Any] = {
        "analysis_id": snapshot.analysis_id,
        "analysis_fingerprint": snapshot.analysis_fingerprint,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "mode": mode_norm,
        "execution_tier": "AUTHORITATIVE_RESEARCH" if mode_norm == "research" else "EXPLORATORY_SCREENING",
        "package_version": PACKAGE_VERSION,
        "engine_version": ENGINE_VERSION,
        "methodology_version": METHODOLOGY_VERSION,
        "drug_id": drug.drug_id,
        "drug_name": drug.generic_name,
        "drug_loading_ww": loading,
        "random_seed": seed,
        "retained_k": int(snapshot.retained_k),
        "cumulative_variance": float(snapshot.pca.cumulative_variance),
        "eigenvalues": [float(v) for v in snapshot.pca.eigenvalues],
        "boundary_eigengap": float(snapshot.stability.boundary_eigengap),
        "subspace_stability_status": snapshot.stability_status,
        "ahp_weights": {
            crit: float(w) for crit, w in zip(snapshot.criteria_names, snapshot.ahp.weights)
        },
        "ahp_cr": float(snapshot.ahp.consistency_ratio),
        "selected_polymer_id": winner["polymer_id"],
        "selected_polymer": winner["polymer_name"],
        "ranking": ranking_rows,
        "mc_summary": (
            {
                "num_generated": int(mc_res.num_generated),
                "num_valid": int(mc_res.num_valid),
                "num_blocked": int(mc_res.num_blocked),
                "k_distribution": {str(k): float(v) for k, v in mc_res.k_distribution.items()},
            }
            if mc_res is not None
            else None
        ),
        "morris_top_factors": (
            [
                {
                    "factor_name": f.factor_name,
                    "mu": round(float(f.mu.get(winner["polymer_id"], 0.0)), 6),
                    "mu_star": round(float(f.mu_star.get(winner["polymer_id"], 0.0)), 6),
                    "sigma": round(float(f.sigma.get(winner["polymer_id"], 0.0)), 6),
                }
                for f in sorted(
                    morris_res.factors,
                    key=lambda item: float(item.mu_star.get(winner["polymer_id"], 0.0)),
                    reverse=True,
                )[:10]
            ]
            if morris_res is not None
            else None
        ),
    }

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(ranking_rows).to_csv(out_dir / "ranking.csv", index=False)
        df_S.to_csv(out_dir / "compatibility_scores.csv", index=False)
        with open(out_dir / "decision_report.json", "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        with open(out_dir / "provenance_manifest.json", "w", encoding="utf-8") as f:
            f.write(to_canonical_json(snapshot.provenance))
        _write_cli_markdown_report(out_dir / "decision_report.md", payload)

    return payload


def _write_cli_markdown_report(path: Path, payload: Dict[str, Any]) -> None:
    """Write a self-contained publication-style Markdown summary report."""
    lines: List[str] = [
        f"# PharmaPolySCOPE Screening Report: {payload['drug_name']} (`{payload['drug_id']}`)",
        "",
        f"- **Analysis ID**: `{payload['analysis_id']}`",
        f"- **Fingerprint**: `{payload['analysis_fingerprint']}`",
        f"- **Mode**: `{payload['mode']}` ({payload['execution_tier']})",
        f"- **Drug Loading**: {payload['drug_loading_ww'] * 100:.1f}% w/w",
        f"- **Retained PCA Subspace**: K = {payload['retained_k']} ({payload['cumulative_variance'] * 100:.2f}% variance; eigengap = {payload['boundary_eigengap']:.4f}, {payload['subspace_stability_status']})",
        f"- **AHP CR**: {payload['ahp_cr']:.4f}",
        f"- **Top-Ranked Computational Candidate**: **{payload['selected_polymer']}** (`{payload['selected_polymer_id']}`)",
        "",
        "> **Pre-Experimental Scope**: All rankings are in silico multi-criteria predictions requiring laboratory experimental validation (PXRD, mDSC, non-sink dissolution).",
        "",
        "## Candidate Ranking Table",
        "",
        "| Rank | Polymer ID | Name | TOPSIS $C_L$ | $P(\\text{top-1})$ | $s_{\\text{HSP}}$ | $s_\\chi$ | $s_{\\text{desc}}$ | $s_{\\text{GT}}$ | $\\chi$ / $\\chi_c$ | Pred. $T_{g,\\text{mix}}$ (K) |",
        "|:---:|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|",
    ]
    for r in payload["ranking"]:
        p_str = f"{r['p_top1_percent']:.1f}%" if r["p_top1_percent"] is not None else "—"
        cc_str = f"{r['flory_huggins_chi_c']:.3f}" if r["flory_huggins_chi_c"] is not None else "N/A"
        lines.append(
            f"| {r['rank']} | `{r['polymer_id']}` | {r['polymer_name']} | {r['topsis_cl']:.4f} | "
            f"{p_str} | {r['s_HSP']:.4f} | {r['s_chi']:.4f} | {r['s_desc']:.4f} | {r['s_GT']:.4f} | "
            f"{r['flory_huggins_chi']:.3f} / {cc_str} | {r['predicted_tg_mix_k']:.1f} |"
        )
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def _format_cli_table(payload: Dict[str, Any]) -> str:
    """Render concise console summary table."""
    lines = [
        "=" * 94,
        f" PharmaPolySCOPE v{ENGINE_VERSION} ({METHODOLOGY_VERSION}) — Drug- & Polymer-Agnostic CLI",
        "=" * 94,
        f" API / Drug   : {payload['drug_name']} ({payload['drug_id']}) @ {payload['drug_loading_ww']*100:.1f}% w/w",
        f" Mode         : {payload['execution_tier']} | Seed: {payload['random_seed']}",
        f" Subspace     : K = {payload['retained_k']} ({payload['cumulative_variance']*100:.2f}% var) | "
        f"Eigengap = {payload['boundary_eigengap']:.4f} ({payload['subspace_stability_status']}) | AHP CR = {payload['ahp_cr']:.4f}",
        "-" * 94,
        f" {'Rank':<4} {'Polymer ID':<14} {'Polymer Name':<26} {'C_L':<8} {'P(top1)':<8} {'chi':<7} {'Tg,mix(K)'}",
        "-" * 94,
    ]
    for r in payload["ranking"]:
        p_str = f"{r['p_top1_percent']:5.1f}%" if r["p_top1_percent"] is not None else "  N/A "
        lines.append(
            f" {r['rank']:<4} {r['polymer_id']:<14} {r['polymer_name'][:25]:<26} "
            f"{r['topsis_cl']:<8.4f} {p_str:<8} {r['flory_huggins_chi']:<7.3f} {r['predicted_tg_mix_k']:.1f}"
        )
    lines.append("=" * 94)
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pharmapolyscope",
        description="PharmaPolySCOPE: Drug- and polymer-agnostic computational screening CLI for Amorphous Solid Dispersions (Developed by Tushar Mathapati).",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"PharmaPolySCOPE v{ENGINE_VERSION} ({METHODOLOGY_VERSION}; legacy core v{PACKAGE_VERSION})",
    )

    subparsers = parser.add_subparsers(dest="command")

    ver_parser = subparsers.add_parser("version", help="Display version and engine specification metadata.")
    ver_parser.set_defaults(_cmd="version")

    screen_parser = subparsers.add_parser(
        "screen",
        help="Run computational polymer screening for any drug JSON and polymer library CSV.",
    )
    screen_parser.add_argument("--drug", required=True, type=Path, help="Path to API / drug JSON profile.")
    screen_parser.add_argument("--polymers", required=True, type=Path, help="Path to candidate polymers CSV.")
    screen_parser.add_argument("--ahp", default=None, type=Path, help="Optional path to custom 4x4 AHP matrix JSON.")
    screen_parser.add_argument("--loading", default=0.30, type=float, help="Target drug loading weight fraction w/w (default: 0.30).")
    screen_parser.add_argument("--seed", default=42, type=int, help="Deterministic RNG seed for Monte Carlo UQ and Morris SA (default: 42).")
    screen_parser.add_argument("--mc-iterations", default=10000, type=int, help="Monte Carlo replicates (0 disables UQ; default: 10000).")
    screen_parser.add_argument("--morris-trajectories", default=10, type=int, help="Morris trajectories (0 disables Morris SA; default: 10).")
    screen_parser.add_argument("--variance-threshold", default=0.95, type=float, help="PCA cumulative variance threshold for K selection (default: 0.95).")
    screen_parser.add_argument("--mode", choices=["research", "exploratory"], default="exploratory", help="Execution governance mode (default: exploratory).")
    screen_parser.add_argument("--out", default=None, type=Path, help="Output directory for ranking.csv, decision_report.json, decision_report.md.")
    screen_parser.add_argument("--quiet", action="store_true", help="Suppress stdout summary table.")
    screen_parser.set_defaults(_cmd="screen")

    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if getattr(args, "_cmd", None) == "version":
        print(f"PharmaPolySCOPE v{ENGINE_VERSION} | {METHODOLOGY_VERSION} | Core baseline v{PACKAGE_VERSION}")
        return 0

    if getattr(args, "_cmd", None) != "screen":
        parser.print_help()
        return 0

    try:
        payload = run_cli_screening(
            drug_path=args.drug,
            polymers_path=args.polymers,
            ahp_path=args.ahp,
            loading=args.loading,
            seed=args.seed,
            mc_iterations=args.mc_iterations,
            morris_trajectories=args.morris_trajectories,
            variance_threshold=args.variance_threshold,
            mode=args.mode,
            out_dir=args.out,
        )
        if not args.quiet:
            print(_format_cli_table(payload))
            if args.out is not None:
                print(f"Reports written to: {args.out}")
        return 0
    except Exception as exc:
        print(f"[ERROR] PharmaPolySCOPE screening failed ({exc.__class__.__name__}): {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

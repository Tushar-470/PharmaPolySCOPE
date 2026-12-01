"""Quickstart Example 01: Screen any custom API against any custom polymer library.

Run from repository root:
    python examples/01_quickstart_custom_drug.py
"""

from pathlib import Path
from asd_mcda.pharmapolyscope_cli import run_cli_screening


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    drug_json = repo_root / "templates" / "custom_drug_template.json"
    polymers_csv = repo_root / "data" / "verified_n8_polymers.csv"
    out_dir = Path("results_example_custom_api")

    report = run_cli_screening(
        drug_path=drug_json,
        polymers_path=polymers_csv,
        loading=0.25,
        seed=42,
        mc_iterations=2000,
        morris_trajectories=5,
        mode="exploratory",
        out_dir=out_dir,
    )

    print(f"Screened Drug : {report['drug_name']} ({report['drug_id']})")
    print(f"PCA Retained K: {report['retained_k']} ({report['cumulative_variance']*100:.2f}% variance)")
    print(f"Top Candidate : {report['selected_polymer']} ({report['selected_polymer_id']})")
    for row in report["ranking"]:
        print(
            f"  #{row['rank']} {row['polymer_name']:<16} C_L={row['topsis_cl']:.4f}  "
            f"P(top-1)={row['p_top1_percent']:.1f}%  chi={row['flory_huggins_chi']:.3f}  "
            f"Tg,mix={row['predicted_tg_mix_k']:.1f} K"
        )


if __name__ == "__main__":
    main()

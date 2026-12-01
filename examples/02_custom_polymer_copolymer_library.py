"""Example 02: Programmatic PolymerLibrary + VariableKEngine without CSV/JSON files.

Demonstrates custom homopolymers, mole-fraction weighted copolymers, and optional Mn.
"""

import numpy as np
from asd_mcda.compatibility.matrix import CompatibilityMatrix
from asd_mcda.drug.drug_profile import Drug
from asd_mcda.polymer.polymer_library import Polymer, PolymerLibrary
from asd_mcda.v2.engine import VariableKEngine
from asd_mcda.v2.models import CANONICAL_CRITERIA_ORDER
from asd_mcda.v2.uncertainty import MonteCarloEngine


def main() -> None:
    drug = Drug.from_dict(
        {
            "drug_id": "EX-API-02",
            "generic_name": "NifedipineExample",
            "canonical_smiles": "COC(=O)C1=C(C)NC(C)=C(C(=O)OC)C1c1ccccc1[N+](=O)[O-]",
            "molecular_weight_g_mol": 346.33,
            "tm_k": 446.15,
            "tg_k": 318.15,
            "density_crystalline_g_cm3": 1.35,
            "molar_volume_cm3_mol": 256.5,
            "hsp_delta_d": 18.8,
            "hsp_delta_p": 9.3,
            "hsp_delta_h": 7.9,
            "hsp_ro": 7.6,
            "validation_status": "draft",
        }
    )

    polymers = [
        Polymer.from_dict(
            {
                "polymer_id": "EX-P1",
                "polymer_name": "Custom PVP-Like",
                "abbreviation": "CPVP",
                "polymer_family": "vinylic",
                "polymer_class": "neutral",
                "mn_da": None,  # Mn optionality supported cleanly
                "tg_k": 426.8,
                "density_g_cm3": 1.20,
                "hsp_delta_d": 20.4,
                "hsp_delta_p": 13.7,
                "hsp_delta_h": 6.9,
                "monomer_smiles": "*CC(*)N1CCCC1=O",
            }
        ),
        Polymer.from_dict(
            {
                "polymer_id": "EX-P2",
                "polymer_name": "Custom Copovidone",
                "abbreviation": "CCOPO",
                "polymer_family": "vinylic",
                "polymer_class": "neutral",
                "mn_da": 45000.0,
                "tg_k": 378.15,
                "density_g_cm3": 1.20,
                "hsp_delta_d": 19.5,
                "hsp_delta_p": 11.2,
                "hsp_delta_h": 7.8,
                "monomer_smiles": "*CC(*)N1CCCC1=O|*CC(*)OC(=O)C",
                "copolymer_mole_fractions": "0.55|0.45",
            }
        ),
        Polymer.from_dict(
            {
                "polymer_id": "EX-P3",
                "polymer_name": "Custom Cellulosic Ester",
                "abbreviation": "CCELL",
                "polymer_family": "cellulosic",
                "polymer_class": "enteric",
                "mn_da": 18500.0,
                "tg_k": 393.15,
                "density_g_cm3": 1.28,
                "hsp_delta_d": 18.5,
                "hsp_delta_p": 11.2,
                "hsp_delta_h": 8.9,
                "monomer_smiles": "*OC1C(OC(=O)C)C(OC(=O)CCC(=O)O)C(COCC(C)O)C(O1)O*",
            }
        ),
    ]

    lib = PolymerLibrary(polymers=polymers, drug=drug)
    df_s = CompatibilityMatrix(drug=drug, polymer_library=lib, drug_loading_ww=0.30).build_matrix()

    ahp_4x4 = np.array(
        [
            [1.0, 2.0, 3.0, 2.0],
            [0.5, 1.0, 5.0, 2.0],
            [1 / 3, 0.2, 1.0, 0.5],
            [0.5, 0.5, 2.0, 1.0],
        ]
    )

    engine = VariableKEngine()
    snap = engine.evaluate(
        scores=df_s[list(CANONICAL_CRITERIA_ORDER)].values,
        pairwise_matrix=ahp_4x4,
        polymer_ids=df_s["polymer_id"].tolist(),
        criteria_names=CANONICAL_CRITERIA_ORDER,
    )
    mc = MonteCarloEngine(engine=engine).run(
        baseline_scores=df_s[list(CANONICAL_CRITERIA_ORDER)].values,
        baseline_ahp_matrix=ahp_4x4,
        polymer_ids=df_s["polymer_id"].tolist(),
        criteria_names=CANONICAL_CRITERIA_ORDER,
        num_replicates=1000,
        random_seed=42,
    )
    print(f"Analysis Fingerprint: {snap.analysis_fingerprint}")
    print(f"Retained K={snap.retained_k}, Valid MC={mc.num_valid}/{mc.num_generated}")
    for pid, cl, rk in zip(snap.metrics.ranked_polymer_ids, snap.metrics.closeness_coefficients, snap.metrics.ranks):
        print(f"  Rank {rk}: {pid}  C_L={cl:.4f}")


if __name__ == "__main__":
    main()

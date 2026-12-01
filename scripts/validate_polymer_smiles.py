#!/usr/bin/env python3
"""RDKit Polymer Repeat-Unit SMILES & Copolymer Composition Validator.

Implements the pre-screening validation harness and mass-to-mole conversion
arithmetic defined in docs/POLYMER_SMILES_METHODOLOGY.md against PharmaPolySCOPE's
production RDKit parser and copolymer descriptor engine.

Usage:
    python scripts/validate_polymer_smiles.py --csv data/verified_n8_polymers.csv
    python scripts/validate_polymer_smiles.py --csv templates/custom_polymers_template.csv
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import pandas as pd
import rdkit
from rdkit import Chem

from asd_mcda.polymer.polymer_library import Polymer
from asd_mcda.v2.chemistry import validate_polymer_repeat_units


def inspect_smiles(label: str, smiles: str) -> Dict[str, Any]:
    """Parse one fragment/SMILES with production RDKit and report graph metrics."""
    mol = Chem.MolFromSmiles(smiles, sanitize=True)
    if mol is None:
        raise ValueError(f"RDKit SMILES parse failed for '{label}': {smiles}")

    fragments = Chem.GetMolFrags(mol, asMols=False, sanitizeFrags=False)
    wildcard_count = sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() == 0)
    formal_charge = sum(atom.GetFormalCharge() for atom in mol.GetAtoms())
    canonical = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)

    return {
        "label": label,
        "canonical_smiles": canonical,
        "atoms": int(mol.GetNumAtoms()),
        "connected_components": int(len(fragments)),
        "wildcards": int(wildcard_count),
        "formal_charge": int(formal_charge),
    }


def mass_fractions_to_mole_fractions(
    mass_fractions: Sequence[float],
    repeat_unit_molar_masses: Sequence[float],
) -> List[float]:
    """Convert polymer repeat-unit mass fractions w_j to mole fractions x_j.

    Formula:
        n_j = w_j / M_j
        x_j = n_j / sum_k(n_k)
    """
    if len(mass_fractions) != len(repeat_unit_molar_masses) or not mass_fractions:
        raise ValueError("mass_fractions and repeat_unit_molar_masses must have identical non-zero length.")
    if any(w < 0 for w in mass_fractions) or abs(sum(mass_fractions) - 1.0) > 1e-3:
        raise ValueError(f"mass_fractions must be non-negative and sum to 1.0 (got {sum(mass_fractions):.6f}).")
    if any(m <= 0 for m in repeat_unit_molar_masses):
        raise ValueError("All repeat_unit_molar_masses must be strictly positive.")

    moles = [float(w) / float(m) for w, m in zip(mass_fractions, repeat_unit_molar_masses)]
    total_moles = sum(moles)
    return [n / total_moles for n in moles]


def validate_csv_library(csv_path: Path) -> List[Dict[str, Any]]:
    """Validate every polymer repeat-unit SMILES row in a candidate CSV library."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Polymer CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)
    results: List[Dict[str, Any]] = []
    for _, row in df.iterrows():
        rec = row.to_dict()
        pid = str(rec.get("polymer_id", ""))
        pname = str(rec.get("polymer_name", pid))
        raw_smiles = str(rec.get("monomer_smiles", ""))

        poly = Polymer.from_dict(rec)
        validate_polymer_repeat_units(poly)
        weighted_desc = poly.get_weighted_2d_descriptors()

        fragments = [s.strip() for s in raw_smiles.split("|") if s.strip()]
        frag_reports = [inspect_smiles(f"{pid}[{i}]", frag) for i, frag in enumerate(fragments)]

        results.append(
            {
                "polymer_id": pid,
                "polymer_name": pname,
                "mode": "pipe_weighted_copolymer" if poly.is_copolymer() else "single_graph_or_dot",
                "component_count": sum(fr["connected_components"] for fr in frag_reports),
                "wildcard_count": sum(fr["wildcards"] for fr in frag_reports),
                "weighted_hbd": round(float(weighted_desc["NumHDonors"]), 3),
                "weighted_hba": round(float(weighted_desc["NumHAcceptors"]), 3),
                "weighted_tpsa": round(float(weighted_desc["TPSA"]), 2),
                "weighted_arom": round(float(weighted_desc["NumAromaticRings"]), 3),
                "fragments": frag_reports,
            }
        )
    return results


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate polymer repeat-unit SMILES & composition inputs for PharmaPolySCOPE."
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=Path("data/verified_n8_polymers.csv"),
        help="Path to polymer CSV library (default: data/verified_n8_polymers.csv)",
    )
    args = parser.parse_args(argv)

    print(f"RDKit Version: {rdkit.__version__}")
    rows = validate_csv_library(args.csv)
    print(f"Validated {len(rows)} polymer rows cleanly from {args.csv}:")
    for r in rows:
        print(
            f"  [PASS] {r['polymer_id']:<14} {r['polymer_name'][:24]:<25} "
            f"mode={r['mode']:<23} comps={r['component_count']} wc={r['wildcard_count']} "
            f"HBD={r['weighted_hbd']} HBA={r['weighted_hba']} TPSA={r['weighted_tpsa']:.2f}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

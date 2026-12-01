"""Tests enforcing PharmaPolySCOPE polymer repeat-unit SMILES & composition contracts."""

from pathlib import Path
import pytest

from asd_mcda.polymer.polymer_library import Polymer
from asd_mcda.v2.chemistry import validate_polymer_repeat_units
from asd_mcda.v2.exceptions import ChemicalStructureError
from scripts.validate_polymer_smiles import (
    inspect_smiles,
    mass_fractions_to_mole_fractions,
    validate_csv_library,
)


def test_section9_repeat_unit_proxies_parse_cleanly():
    examples = {
        "PVP_repeat_proxy": ("[*]CC([*])N1CCCC1=O", 10, 2),
        "VA_repeat_proxy": ("[*]CC([*])OC(=O)C", 8, 2),
        "VCap_repeat_proxy": ("[*]CC([*])N1CCCCCC1=O", 12, 2),
        "EO_repeat_proxy": ("[*]OCC[*]", 5, 2),
        "MMA_repeat_proxy": ("[*]CC([*])(C)C(=O)OC", 9, 2),
        "DMAEMA_repeat_proxy": ("[*]CC([*])(C)C(=O)OCCN(C)C", 13, 2),
        "BMA_repeat_proxy": ("[*]CC([*])(C)C(=O)OCCCC", 12, 2),
    }
    for label, (smiles, expected_atoms, expected_wildcards) in examples.items():
        info = inspect_smiles(label, smiles)
        assert info["atoms"] == expected_atoms
        assert info["wildcards"] == expected_wildcards
        assert info["connected_components"] == 1
        assert info["formal_charge"] == 0


def test_verified_n8_and_custom_template_polymers_validate_cleanly():
    n8_rows = validate_csv_library(Path("data/verified_n8_polymers.csv"))
    assert len(n8_rows) == 8
    template_rows = validate_csv_library(Path("templates/custom_polymers_template.csv"))
    assert len(template_rows) == 2
    assert template_rows[1]["mode"] == "pipe_weighted_copolymer"


def test_validate_polymer_repeat_units_accepts_parsed_copolymer_list_and_blocks_bad():
    class ListPolymer:
        def __init__(self, pid, monomer_smiles):
            self.polymer_id = pid
            self.monomer_smiles = monomer_smiles

    good_list = ListPolymer("POL-LIST-OK", ["*CC(*)N1CCCC1=O", "*CC(*)OC(=O)C"])
    validate_polymer_repeat_units(good_list)

    bad_list = ListPolymer("POL-LIST-BAD", ["*CC(*)N1CCCC1=O", "C(C)(C)(C)(C)(C)"])
    with pytest.raises(ChemicalStructureError, match="POL-LIST-BAD"):
        validate_polymer_repeat_units(bad_list)


def test_mass_to_mole_conversion_and_scale_invariance():
    # Copovidone 60:40 w/w -> approx 0.537:0.463 molar
    vp_va = mass_fractions_to_mole_fractions([0.60, 0.40], [111.14, 86.09])
    assert pytest.approx(vp_va[0], abs=0.002) == 0.537
    assert pytest.approx(vp_va[1], abs=0.002) == 0.463

    # Soluplus 57:30:13 w/w -> approx 0.389:0.331:0.280 molar
    sol = mass_fractions_to_mole_fractions([0.57, 0.30, 0.13], [139.20, 86.09, 44.05])
    assert pytest.approx(sol[0], abs=0.002) == 0.389
    assert pytest.approx(sol[1], abs=0.002) == 0.331
    assert pytest.approx(sol[2], abs=0.002) == 0.280

    # Pipe-separated mole-fraction descriptors are invariant to doubling mole counts before normalization
    p1 = Polymer.from_dict(
        {
            "polymer_id": "SCALE-1",
            "polymer_name": "Copo1",
            "tg_k": 378.15,
            "density_g_cm3": 1.20,
            "hsp_delta_d": 19.5,
            "hsp_delta_p": 11.2,
            "hsp_delta_h": 7.8,
            "monomer_smiles": "*CC(*)N1CCCC1=O|*CC(*)OC(=O)C",
            "copolymer_mole_fractions": "0.537|0.463",
        }
    )
    p2 = Polymer.from_dict(
        {
            "polymer_id": "SCALE-2",
            "polymer_name": "Copo2",
            "tg_k": 378.15,
            "density_g_cm3": 1.20,
            "hsp_delta_d": 19.5,
            "hsp_delta_p": 11.2,
            "hsp_delta_h": 7.8,
            "monomer_smiles": "*CC(*)N1CCCC1=O|*CC(*)N1CCCC1=O|*CC(*)OC(=O)C|*CC(*)OC(=O)C",
            "copolymer_mole_fractions": "0.2685|0.2685|0.2315|0.2315",
        }
    )
    d1 = p1.get_weighted_2d_descriptors()
    d2 = p2.get_weighted_2d_descriptors()
    assert pytest.approx(d1["TPSA"], rel=1e-6) == d2["TPSA"]
    assert pytest.approx(d1["NumHAcceptors"], rel=1e-6) == d2["NumHAcceptors"]

"""Tests for the drug- & polymer-agnostic CLI and custom-cohort API/PDF workflows."""

import json
from pathlib import Path

from fastapi.testclient import TestClient
from pypdf import PdfReader

from asd_mcda.pharmapolyscope_cli import main as cli_main
from backend.main import app
from backend.services import engine_adapter

client = TestClient(app)


def test_cli_version_command(capsys):
    rc = cli_main(["version"])
    assert rc == 0
    captured = capsys.readouterr()
    assert "PharmaPolySCOPE" in captured.out
    assert "SP-PRP-TOPSIS" in captured.out


def test_cli_custom_drug_and_custom_polymer_library(tmp_path: Path):
    """Run pharmapolyscope screen end-to-end on synthetic custom drug & 3-polymer cohort."""
    drug_path = tmp_path / "custom_drug.json"
    drug_payload = {
        "drug_id": "CUST-API-101",
        "generic_name": "NaproxenTest",
        "canonical_smiles": "COc1ccc2cc(ccc2c1)[C@H](C)C(=O)O",
        "molecular_weight_g_mol": 230.26,
        "tm_k": 427.15,
        "tg_k": 278.15,
        "density_crystalline_g_cm3": 1.25,
        "molar_volume_cm3_mol": 184.2,
        "hsp_delta_d": 18.7,
        "hsp_delta_p": 5.6,
        "hsp_delta_h": 8.9,
        "hsp_ro": 7.8,
        "validation_status": "validated",
    }
    drug_path.write_text(json.dumps(drug_payload), encoding="utf-8")

    poly_csv = tmp_path / "custom_polymers.csv"
    poly_csv.write_text(
        "polymer_id,polymer_name,abbreviation,polymer_family,polymer_class,regulatory_status,"
        "mn_da,mw_da,pdi,tg_k,density_g_cm3,hsp_delta_d,hsp_delta_p,hsp_delta_h,"
        "monomer_smiles,copolymer_mole_fractions,validation_status\n"
        "P-TEST-1,PolyA,PA,vinylic,neutral,FDA_IID,45000,54000,1.2,420.0,1.22,18.9,6.0,9.1,*CC(*)N1CCCC1=O,,validated\n"
        "P-TEST-2,PolyB_NoMn,PB,acrylic,cationic,Ph.Eur.,,60000,1.3,345.0,1.15,16.5,3.2,6.4,*CC(*)C(=O)OC|*CC(*)C(=O)OCCN(C)C,0.5|0.5,validated\n"
        "P-TEST-3,PolyC,PC,cellulosic,enteric,USP_NF,25000,32000,1.28,395.0,1.28,19.4,9.8,11.2,*CC(*)OC(C)=O,,validated\n",
        encoding="utf-8",
    )

    out_dir = tmp_path / "out"
    rc = cli_main(
        [
            "screen",
            "--drug",
            str(drug_path),
            "--polymers",
            str(poly_csv),
            "--loading",
            "0.25",
            "--seed",
            "42",
            "--mc-iterations",
            "40",
            "--morris-trajectories",
            "3",
            "--mode",
            "research",
            "--out",
            str(out_dir),
            "--quiet",
        ]
    )
    assert rc == 0
    assert (out_dir / "ranking.csv").exists()
    assert (out_dir / "compatibility_scores.csv").exists()
    assert (out_dir / "decision_report.json").exists()
    assert (out_dir / "provenance_manifest.json").exists()
    assert (out_dir / "decision_report.md").exists()

    report = json.loads((out_dir / "decision_report.json").read_text(encoding="utf-8"))
    assert report["drug_id"] == "CUST-API-101"
    assert report["drug_name"] == "NaproxenTest"
    assert report["execution_tier"] == "AUTHORITATIVE_RESEARCH"
    assert len(report["ranking"]) == 3
    p_no_mn = next(r for r in report["ranking"] if r["polymer_id"] == "P-TEST-2")
    assert p_no_mn["flory_huggins_chi_c"] is None


def test_cli_research_mode_rejects_draft_inputs(tmp_path: Path):
    drug_path = tmp_path / "draft_drug.json"
    drug_path.write_text(
        json.dumps(
            {
                "drug_id": "DRF-1",
                "generic_name": "DraftMol",
                "canonical_smiles": "CC(=O)Oc1ccccc1C(=O)O",
                "tm_k": 408.15,
                "density_crystalline_g_cm3": 1.38,
                "molar_volume_cm3_mol": 130.5,
                "hsp_delta_d": 18.0,
                "hsp_delta_p": 8.0,
                "hsp_delta_h": 10.0,
                "hsp_ro": 7.5,
                "validation_status": "draft",
            }
        ),
        encoding="utf-8",
    )
    poly_csv = tmp_path / "polys.csv"
    poly_csv.write_text(
        "polymer_id,polymer_name,tg_k,density_g_cm3,hsp_delta_d,hsp_delta_p,hsp_delta_h,monomer_smiles,validation_status\n"
        "PA,PolyA,400,1.2,18,8,10,*CC(*)O,validated\n"
        "PB,PolyB,360,1.18,17,7,9,*CC(*)OC(C)=O,validated\n",
        encoding="utf-8",
    )
    rc_research = cli_main(
        [
            "screen",
            "--drug",
            str(drug_path),
            "--polymers",
            str(poly_csv),
            "--mode",
            "research",
            "--mc-iterations",
            "0",
            "--morris-trajectories",
            "0",
            "--quiet",
        ]
    )
    assert rc_research == 1

    rc_expl = cli_main(
        [
            "screen",
            "--drug",
            str(drug_path),
            "--polymers",
            str(poly_csv),
            "--mode",
            "exploratory",
            "--mc-iterations",
            "0",
            "--morris-trajectories",
            "0",
            "--quiet",
        ]
    )
    assert rc_expl == 0


def test_api_custom_drug_screening_and_drug_agnostic_pdf():
    """Verify full API + PDF pipeline works cleanly for any user-added custom drug."""
    custom_drug = {
        "drug_id": "CUST-DRUG-CLI-TEST",
        "generic_name": "CustomFlurbiprofenTest",
        "canonical_smiles": "CC(C(=O)O)c1ccc(-c2ccccc2)c(F)c1",
        "molecular_weight_g_mol": 244.26,
        "tm_k": 388.15,
        "tg_k": 268.15,
        "density_crystalline_g_cm3": 1.28,
        "molar_volume_cm3_mol": 190.8,
        "hsp_delta_d": 18.9,
        "hsp_delta_p": 5.2,
        "hsp_delta_h": 7.8,
        "hsp_ro": 7.5,
        "bcs_class": "II",
        "ionisation_state": "weak_acid",
        "validation_status": "draft",
    }
    client.delete("/api/drugs/CUST-DRUG-CLI-TEST")
    res_add = client.post("/api/drugs", json=custom_drug)
    assert res_add.status_code in (200, 201), res_add.text

    try:
        run_res = client.post(
            "/api/screening/run",
            json={
                "drug_id": "CUST-DRUG-CLI-TEST",
                "polymer_ids": ["POL-0003", "POL-0007", "POL-0008"],
                "mode": "exploratory",
                "drug_loading_ww": 0.30,
                "random_seed": 42,
            },
        )
        assert run_res.status_code == 200, run_res.text
        data = run_res.json()
        assert data["drug_id"] == "CUST-DRUG-CLI-TEST"
        assert data["drug_name"] == "CustomFlurbiprofenTest"
        for row in data["ranking"]:
            assert row["s_HSP"] is not None
            assert row["s_chi"] is not None
            assert row["s_desc"] is not None
            assert row["s_GT"] is not None

        pdf_path = engine_adapter.generate_full_screening_pdf(data["analysis_id"])
        assert pdf_path is not None and pdf_path.exists()
        assert pdf_path.name.startswith("CustomFlurbiprofenTest_ASD_Screening_")

        txt = "\n".join(page.extract_text() for page in PdfReader(str(pdf_path)).pages)
        assert "CustomFlurbiprofenTest" in txt
        assert "Indomethacin" not in txt
        assert "Soluplus" not in txt
    finally:
        client.delete("/api/drugs/CUST-DRUG-CLI-TEST")

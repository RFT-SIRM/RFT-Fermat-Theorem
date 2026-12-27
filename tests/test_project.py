from __future__ import annotations

import json
import unittest
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProjectIntegrityTests(unittest.TestCase):
    def test_registry_and_local_links(self) -> None:
        from scripts.check_project import validate_project

        self.assertEqual(validate_project(ROOT), [])

    def test_external_formalization_pin_is_immutable(self) -> None:
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        self.assertEqual(source["commit"], "6e837e75355538c7f80bab5b956861e86c4eacc2")
        self.assertEqual(source["local_replay"], "NOT_RUN")

    def test_no_local_full_proof_claim(self) -> None:
        claims = json.loads((ROOT / "data/claims.json").read_text(encoding="utf-8"))
        claim = next(item for item in claims["claims"] if item["id"] == "FLT-RFT-001")
        self.assertEqual(claim["status"], "NOT_ESTABLISHED")

    def test_local_lean_file_is_statement_bridge_only(self) -> None:
        source = (ROOT / "RFTFermat/Target.lean").read_text(encoding="utf-8")
        self.assertIn("positiveNat_iff_target", source)
        self.assertNotIn("fermat_last_theorem", source)


    def test_pre_release_metadata_versions_and_licenses_match(self) -> None:
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn('version: "0.1.0-pre"', citation)
        self.assertEqual(project["project"]["version"], "0.1.0a0")
        self.assertEqual(zenodo["version"], "0.1.0-pre")
        self.assertEqual(project["project"]["license"]["text"], "Apache-2.0")
        self.assertEqual(zenodo["license"], "Apache-2.0")


    def test_source_audit_claim_is_scoped(self) -> None:
        claims = json.loads((ROOT / "data/claims.json").read_text(encoding="utf-8"))
        claim = next(item for item in claims["claims"] if item["id"] == "FLT-SOURCE-001")
        self.assertEqual(claim["status"], "SOURCE_AUDITED")
        self.assertIn("anthropic-flt-lean", claim["sources"])
        self.assertIn("mathlib-external-flt", claim["sources"])
        self.assertIn("S3 is partial", claim["scope"])

    def test_external_mathlib_dependency_is_pinned(self) -> None:
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "mathlib-external-flt")
        self.assertEqual(source["commit"], "db584cd6d46c92f209a44c0f1c829460d327499d")
        files = {item["path"]: item["blob_sha"] for item in source["files"]}
        self.assertEqual(set(files), {
            "Mathlib/NumberTheory/FLT/Basic.lean",
            "Mathlib/NumberTheory/FLT/Four.lean",
            "Mathlib/NumberTheory/FLT/Three.lean",
        })
        self.assertTrue(all(len(sha) == 40 for sha in files.values()))

    def test_external_lean_source_file_hashes_are_valid(self) -> None:
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        self.assertGreater(len(source["files"]), 25)
        self.assertTrue(all(len(item["blob_sha"]) == 40 for item in source["files"]))


    def test_s1_s3_source_audit_is_present_and_bounded(self) -> None:
        audit = (ROOT / "proof_audit/STAGE_01_03_AUDIT.md").read_text(encoding="utf-8")
        self.assertIn("S1 — target and exponent reduction", audit)
        self.assertIn("S2 — Frey package", audit)
        self.assertIn("S3 — residual irreducibility", audit)
        self.assertIn("partially audited", audit.lower())
        self.assertIn("complete dependency graph remains open", audit.lower())

    def test_s4_s6_document_is_only_a_source_map(self) -> None:
        source_map = (ROOT / "proof_audit/STAGE_04_06_SOURCE_MAP.md").read_text(encoding="utf-8")
        self.assertIn("upstream source-path summary only", source_map)
        self.assertIn("declaration-level audit remains open", source_map)
        self.assertIn("not a local replay", source_map)


    def test_s3_large_prime_inventory_does_not_overstate_audit(self) -> None:
        inventory = (ROOT / "proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md").read_text(encoding="utf-8")
        self.assertIn("16f282e721fd66e1593db1149266834bfd99af1a", inventory)
        self.assertIn("mechanical identifier inventory", inventory)
        self.assertIn("does not change the status of S3", inventory)
        claims = json.loads((ROOT / "data/claims.json").read_text(encoding="utf-8"))
        claim = next(item for item in claims["claims"] if item["id"] == "FLT-SOURCE-001")
        self.assertIn("p >= 17", claim["scope"])
        self.assertIn("dependency graph remains open", claim["scope"].lower())
        self.assertTrue(claim["remaining_obligations"])
        self.assertIn("Continue S3", claim["next_step"])


    def test_six_stage_audit_status_is_acceptance_gated(self) -> None:
        audit = json.loads((ROOT / "data/audit-status.json").read_text(encoding="utf-8"))
        statuses = {stage["id"]: stage["status"] for stage in audit["stages"]}
        self.assertEqual(statuses, {
            "S1": "SOURCE_AUDITED",
            "S2": "SOURCE_AUDITED",
            "S3": "PARTIALLY_SOURCE_AUDITED",
            "S4": "SOURCE_MAP_ONLY",
            "S5": "SOURCE_MAP_ONLY",
            "S6": "SOURCE_MAP_ONLY",
        })
        s3 = next(stage for stage in audit["stages"] if stage["id"] == "S3")
        self.assertTrue(s3["remaining_obligations"])
        boundaries = " ".join(audit["global_boundaries"]).lower()
        self.assertIn("no new proof", boundaries)
        self.assertIn("not been rebuilt", boundaries)
        self.assertIn("statement equivalence only", boundaries)

    def test_audit_status_references_real_stage_documents(self) -> None:
        audit = json.loads((ROOT / "data/audit-status.json").read_text(encoding="utf-8"))
        for stage in audit["stages"]:
            self.assertTrue((ROOT / stage["document"]).is_file())
            if "inventory" in stage:
                self.assertTrue((ROOT / stage["inventory"]).is_file())
            if "declaration_snapshot" in stage:
                self.assertTrue((ROOT / stage["declaration_snapshot"]).is_file())


    def test_vector_banner_is_valid_svg(self) -> None:
        import xml.etree.ElementTree as ET
        banner = ROOT / "docs/assets/fermat-research-banner.svg"
        root = ET.parse(banner).getroot()
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(root.attrib.get("width"), "1600")
        self.assertEqual(root.attrib.get("height"), "460")
        self.assertTrue(root.attrib.get("aria-labelledby"))


if __name__ == "__main__":
    unittest.main()

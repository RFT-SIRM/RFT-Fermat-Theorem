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
        self.assertTrue({
            "Mathlib/NumberTheory/FLT/Basic.lean",
            "Mathlib/NumberTheory/FLT/Four.lean",
            "Mathlib/NumberTheory/FLT/Three.lean",
            "Mathlib/NumberTheory/ModularForms/NormTrace.lean",
            "Mathlib/NumberTheory/ModularForms/DimensionFormulas/LevelOne.lean",
            "Mathlib/NumberTheory/ModularForms/LevelOne/DimensionFormula.lean",
        }.issubset(files))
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
        self.assertIn("full p ≥ 17 dependency graph remains open", audit.lower())

    def test_s4_s6_audit_preserves_exact_scope_and_dependencies(self) -> None:
        audit = (ROOT / "proof_audit/STAGE_04_06_AUDIT.md").read_text(encoding="utf-8")
        self.assertIn("S4 — semistable modularity", audit)
        self.assertIn("S5 — level lowering to level two", audit)
        self.assertIn("S6 — vanishing at level two", audit)
        self.assertIn("AtPNewLowering", audit)
        self.assertIn("v_q(Delta_Frey_integral) = 2*p*v_q(a*b*c)", audit)
        self.assertIn("has not been rebuilt", audit)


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
        self.assertIn("S3 root-contract matrix", claim["next_step"])


    def test_s3_root_evidence_matrix_matches_exact_pinned_wrappers(self) -> None:
        matrix = (ROOT / "proof_audit/S3_ROOT_EVIDENCE_MATRIX.md").read_text(encoding="utf-8")
        self.assertIn("FreyPackage.Mazur_Frey", matrix)
        self.assertIn("17 ≤ P.p", matrix)
        self.assertIn("mazurStepThree_not_inZeroComponentAt", matrix)
        self.assertIn("frey_exists_inertia_not_fixed_at_two", matrix)
        self.assertIn("S3 remains PARTIALLY_SOURCE_AUDITED", matrix)
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        by_path = {item["path"]: item["blob_sha"] for item in source["files"]}
        expected = {
            "Theorems/Thm_FreyPackage_frey_no_cofixed_large.lean": "8a7b6f2bbccdb1cbe5f91e9ffab5c127f5cc3bf4",
            "Theorems/Thm_FreyPackage_Mazur_Frey_of_a_mod_eight.lean": "9ee637b4e76c36d0c3bc30e79343130983ad13ea",
            "Theorems/Thm_FreyPackage_frey_no_cofixed_of_a_mod_eight.lean": "3cf723e5eeb0b8115866e55dab3bde5ef241bf2f",
            "Theorems/Thm_FreyPackage_frey_reducible_hasCofixedLine.lean": "17feeec2346da9d8b051ce73666c11d50a32ad74",
            "Theorems/Thm_FreyPackage_frey_no_cofixed_small.lean": "de035b3700dd399d375f168efa346afbc0e3c9bc",
            "Theorems/Thm_FreyPackage_frey_no_cofixed_eleven.lean": "759c572124017f1221af929d59274c6e2cb6e8cf",
        }
        for path, sha in expected.items():
            self.assertEqual(by_path.get(path), sha)

    def test_six_stage_audit_status_is_acceptance_gated(self) -> None:
        audit = json.loads((ROOT / "data/audit-status.json").read_text(encoding="utf-8"))
        statuses = {stage["id"]: stage["status"] for stage in audit["stages"]}
        self.assertEqual(statuses, {
            "S1": "SOURCE_AUDITED",
            "S2": "SOURCE_AUDITED",
            "S3": "PARTIALLY_SOURCE_AUDITED",
            "S4": "PARTIALLY_SOURCE_AUDITED",
            "S5": "PARTIALLY_SOURCE_AUDITED",
            "S6": "SOURCE_AUDITED",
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

        statuses = {stage["id"]: stage["status"] for stage in audit["stages"]}
        self.assertEqual(statuses["S4"], "PARTIALLY_SOURCE_AUDITED")
        self.assertEqual(statuses["S5"], "PARTIALLY_SOURCE_AUDITED")
        self.assertEqual(statuses["S6"], "SOURCE_AUDITED")


    def test_vector_banner_is_valid_svg(self) -> None:
        import xml.etree.ElementTree as ET
        banner = ROOT / "docs/assets/fermat-research-banner.svg"
        root = ET.parse(banner).getroot()
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(root.attrib.get("width"), "1600")
        self.assertEqual(root.attrib.get("height"), "460")
        self.assertTrue(root.attrib.get("aria-labelledby"))

    def test_badge_family_matches_light_rh_geometry(self) -> None:
        import xml.etree.ElementTree as ET

        badge_names = (
            "flt-target.svg", "frey-route.svg", "galois-audit.svg",
            "modularity.svg", "level-lowering.svg", "lean-bridge.svg",
            "pinned-source.svg", "classical-audit.svg", "evidence-ledger.svg",
            "ci-workflow.svg",
        )
        ns = {"svg": "http://www.w3.org/2000/svg"}

        def luminance(hex_color: str) -> float:
            rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [
                channel / 12.92 if channel <= 0.04045
                else ((channel + 0.055) / 1.055) ** 2.4
                for channel in rgb
            ]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        for name in badge_names:
            root = ET.parse(ROOT / "docs/badges" / name).getroot()
            self.assertEqual(root.attrib.get("width"), "168", name)
            self.assertEqual(root.attrib.get("height"), "34", name)
            self.assertEqual(root.attrib.get("viewBox"), "0 0 168 34", name)
            self.assertIsNotNone(root.find("svg:rect[@rx='8']", ns), name)
            gradient = root.find("svg:defs/svg:linearGradient[@id='badge-bg']", ns)
            self.assertIsNotNone(gradient, name)
            stops = gradient.findall("svg:stop", ns)
            self.assertEqual(len(stops), 2, name)
            for stop in stops:
                color = stop.attrib.get("stop-color", "")
                self.assertRegex(color, r"^#[0-9A-Fa-f]{6}$", name)
                self.assertGreaterEqual(luminance(color), 0.60, name)

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        badge_lines = [line for line in readme.splitlines() if '<img src="docs/badges/' in line]
        self.assertEqual(len(badge_lines), 10)
        self.assertTrue(all('width="151" height="31"' in line for line in badge_lines))
        badge_names_in_readme = [
            line.split('src="docs/badges/', 1)[1].split('"', 1)[0].split("?", 1)[0]
            for line in badge_lines
        ]
        self.assertEqual(len(set(badge_names_in_readme)), 10)

    def test_s4_s6_declaration_snapshot_blob_hashes_match_registry(self) -> None:
        snapshot = (ROOT / "proof_audit/STAGE_04_06_DECLARATION_SNAPSHOT.md").read_text(encoding="utf-8")
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        registered = {item["path"]: item["blob_sha"] for item in source["files"]}
        blocks = snapshot.split("\n### ")[1:]
        self.assertEqual(len(blocks), 8)
        for block in blocks:
            lines = block.splitlines()
            path_line = next(line for line in lines if line.startswith("**File:**"))
            blob_line = next(line for line in lines if line.startswith("**Blob SHA:**"))
            registry_line = next(line for line in lines if line.startswith("**Registry pin:**"))
            path = path_line.split("`")[1]
            blob = blob_line.split("`")[1]
            registry_pin = registry_line.split("`")[1]
            self.assertEqual(blob, registry_pin)
            self.assertEqual(registered.get(path), blob)


if __name__ == "__main__":
    unittest.main()

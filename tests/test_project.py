from __future__ import annotations

import json
import unittest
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


if __name__ == "__main__":
    unittest.main()

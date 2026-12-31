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


    def test_release_metadata_versions_and_licenses_match(self) -> None:
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        lakefile = (ROOT / "lakefile.lean").read_text(encoding="utf-8")
        self.assertIn('version: "0.1.0"', citation)
        self.assertIn("affiliation: RFT-SIRM", citation)
        self.assertEqual(project["project"]["version"], "0.1.0")
        self.assertEqual(zenodo["version"], "0.1.0")
        self.assertIn('version := v!"0.1.0"', lakefile)
        self.assertEqual(project["project"]["license"]["text"], "Apache-2.0")
        self.assertEqual(zenodo["license"], "Apache-2.0")
        self.assertEqual(zenodo["access_right"], "open")
        self.assertEqual(zenodo["upload_type"], "software")

    def test_zenodo_creator_and_github_related_identifier(self) -> None:
        zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
        self.assertIn({
            "name": "Zaprudnov, Evgeny",
            "affiliation": "RFT-SIRM",
            "orcid": "0009-0007-8052-390X",
        }, zenodo["creators"])
        self.assertIn({
            "identifier": "https://github.com/RFT-SIRM/RFT-Fermat-Theorem",
            "relation": "isSupplementTo",
            "resource_type": "software",
        }, zenodo["related_identifiers"])

    def test_documented_external_source_pin_count_matches_registry(self) -> None:
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        external = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        count = len(external["files"])
        self.assertEqual(count, 3786)
        self.assertIn(f"**{count:,} external FLT source pins**", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn(f"| External FLT source blobs | {count:,} |", (ROOT / "CURRENT_STATUS.md").read_text(encoding="utf-8"))
        self.assertIn(f"**{count:,} external FLT source pins**", (ROOT / "proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md").read_text(encoding="utf-8"))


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


    def test_s3_direct_support_crosswalk_matches_exact_pinned_sources(self) -> None:
        matrix = (ROOT / "proof_audit/S3_ROOT_EVIDENCE_MATRIX.md").read_text(encoding="utf-8")
        self.assertIn("KummerPackageV5", matrix)
        self.assertIn("TorsBijFor", matrix)
        self.assertIn("valuation_pow_eq_of_torsion_of_not_inZeroComponentAt", matrix)
        self.assertIn("S3 remains PARTIALLY_SOURCE_AUDITED", matrix)
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        by_path = {item["path"]: item["blob_sha"] for item in source["files"]}
        expected = {
            "Theorems/Thm_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean": "2db2c94a33da372d748d9d447332761553075216",
            "P2M/Sol/S_ModularCurve_eisensteinQuotientInvariantsFiniteAt_heckeModuleBar_of_fg_of_isTorsion.lean": "64ad79223d5aacd99cb6eafa4abfea60ad08a399",
            "Theorems/Thm_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean": "9601de53c08ce803933bb3cea57ec742baa8c502",
            "P2M/Sol/S_ModularCurve_cuspidalClassSurvives_heckeModuleBar_of_inputs.lean": "63c3b4a6ba141e13561fb9e71ae33251d4222d19",
            "Theorems/Thm_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean": "34f4e25e2e7b3516bb26b6a54ffce72d407fd1ea",
            "P2M/Sol/S_ModularCurve_eisensteinIdeal_smul_cuspidalClass_heckeModuleBar.lean": "f9298012564dd0c1f2b6b6bd181358e20fa205bc",
            "Theorems/Thm_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean": "322627667c6b5a034178f524aea5e27070babe30",
            "P2M/Sol/S_ModularCurve_eisensteinKernelSubmodule_disjoint_eisensteinTorsion_heckeModuleBar.lean": "86b71e3b426f307d50e7824fc2f18a8dc541e5c9",
            "Theorems/Thm_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean": "8ac0876bdb2f4948c258d4b978f7f3efd65cf5e7",
            "P2M/Sol/S_ModularCurve_mazurQuotientSpecialization_heckeModuleBar_of_doorV2.lean": "20170f2d0de50a6b528b2aa4db3fdef2c3fd2a34",
            "Theorems/Thm_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean": "df7ff12c66cfed943d6a7a354acc3c0a444b5b74",
            "P2M/Sol/S_ModularCurve_exists_jZeroGoodReductionSpecialization_doorPredicates.lean": "27e11aae2b96f7c0ba93e25cdf4fc5be862b7992",
            "Theorems/Thm_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean": "49c5ee36b51a3f220878622b87894f84e0b7d913",
            "P2M/Sol/S_ModularCurve_exists_jKummerRow_admissibleChain_bounded_heckeModuleBar_v5.lean": "c195b82774152561e7b02f9fa77f19db1b8f289b",
            "Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean": "d1397b4a786ab8b8183f8d7d6e7513b8194d4958",
            "P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar.lean": "0c0b32a71499702136da3547615671d819912198",
            "Theorems/Thm_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean": "60ead3cc368f484f6620cfcaed5d81f7f8637fb0",
            "P2M/Sol/S_ModularCurve_eisensteinQuotientRational_isTorsion_heckeModuleBar_of_perPrimeFinite.lean": "454492f9a51b6481ab98e8d3ce842e6656760fdf",
            "Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean": "28c7449a6c1d483406bab16512d6f979b74b5d69",
            "P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_of_prime.lean": "d1780e42d832598b2c70051d9248edd1d34d0c6b",
            "Theorems/Thm_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean": "cb3373b4e90b1ecb9319b2b70b5eb6deb1c9043c",
            "P2M/Sol/S_ModularCurve_heckeDivBar_cuspidalDivisor_self_of_prime.lean": "4075f691e7f8cdd246c563bc92c28baf957ddab2",
            "Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass.lean": "02f20507603a1d3655173781c09fa0cc605980a6",
            "P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass.lean": "4b2a46fe2f546473f3eb3746e11532f89b3d0f88",
            "Theorems/Thm_ModularCurve_heckePic0Bar_cuspidalClass_self.lean": "399c07644d39ee42d6d64f50026a01421c874705",
            "P2M/Sol/S_ModularCurve_heckePic0Bar_cuspidalClass_self.lean": "11b346e690a434cd078a09f018ce7f94ebbe7dbd",
            "Theorems/Thm_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean": "d3a11369d406cc8dd079c62cb68ef15f8ebc53e4",
            "P2M/Sol/S_WeierstrassCurve_veluQuotient_oddOrderSummingSet_discriminant_prod_veluU_pow.lean": "0c42a9282f1033d6d64cc213bb1f7c7c52b17d1e",
            "Theorems/Thm_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean": "1172edb13853373e316d635746fb06321b1872d4",
            "P2M/Sol/S_WeierstrassCurve_valuation_prod_veluU_oddOrderSummingSet_of_multiplicative.lean": "ab3a0dd4ff56f94ffde05be3e8aa3101d9c6929d",
            "Theorems/Thm_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean": "ea773524e0a277cc460da87cb4b9e59932f86057",
            "P2M/Sol/S_WeierstrassCurve_valuation_veluQuotient_oddOrderSummingSet_c4_of_multiplicative.lean": "3cc425db800fb824f7030fb6592f50b7f6b8dde8",
            "Theorems/Thm_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean": "72a10fb796ab0b6100d5d0d7e307722fcc00012d",
            "P2M/Sol/S_WeierstrassCurve_exists_criticalCentre_of_multiplicativeReduction.lean": "e3a454fddddd39651f2791c4a538ec90c9e926d4",
            "Theorems/Thm_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean": "2abcea2bade6b27952678df48b5fe02d9b888cab",
            "P2M/Sol/S_WeierstrassCurve_valuation_pow_eq_of_torsion_of_not_inZeroComponentAt.lean": "94e0bb0c302237deddfc439eca64e6321c1f553c",
            "Theorems/Thm_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean": "4258bbee3a3bf608dc124fb3105a45116f2f78d0",
            "P2M/Sol/S_WeierstrassCurve_valuation_discriminant_eq_of_criticalCentre.lean": "44b470a7f315fed83d13d4896c70308bb1754d63",
            "Theorems/Thm_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean": "9fd9e11ec7f60c7347b5fe9acf78e6f7013e8b18",
            "P2M/Sol/S_WeierstrassCurve_inZeroComponentAt_add_of_level_eq_of_branch_ne.lean": "3d072d79d3734a624a6571e2af048f28b902b5d6",
            "Theorems/Thm_ModularCurve_moduliPointExists_jQuotVelu_of_mult_two.lean": "fb10d2f9caca49fd2e816757bf92393ebc70f701",
            "P2M/Sol/S_ModularCurve_moduliPointExists_jQuotVelu_of_mult_two.lean": "e9e776579e5cd983151c88a29bc0d3d151caa68a",
            "Definitions/Def_ModularCurve_JZeroGoodReductionV2.lean": "1e38caad7bad75b851724e5f6d8bf91688ed26fa",
            "Definitions/Def_ModularCurve_StepThreeDoorPredicates.lean": "d334d837c36c1223b055d934fe38c79ee9f2817c",
            "Definitions/Def_MazurAdmissible_GaloisModule.lean": "f97a1aafbc240bb60d21be894f8e175983ef95ce",
            "Definitions/Def_ModularCurve_JZeroNeronPrimaryTorsionSheaf.lean": "3b44af7bb798e21de036d4460c89e4a07688d13a",
            "Definitions/Def_ModularCurve_FppfKummerInterface.lean": "56ec2f71e1fd1b44008a5dac5551755e42d46d86",
        }
        for path, sha in expected.items():
            self.assertEqual(by_path.get(path), sha)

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

    def test_s4_direct_support_crosswalk_matches_exact_pinned_sources(self) -> None:
        matrix = (ROOT / "proof_audit/S4_ROOT_EVIDENCE_MATRIX.md").read_text(encoding="utf-8")
        self.assertIn("W3Glue.exists_curveBridgeResidual", matrix)
        self.assertIn("quadratic field", matrix.lower())
        self.assertIn("S4 remains PARTIALLY_SOURCE_AUDITED", matrix)
        pins = json.loads((ROOT / "data/source-pins.json").read_text(encoding="utf-8"))
        source = next(item for item in pins["sources"] if item["id"] == "anthropic-flt-lean")
        by_path = {item["path"]: item["blob_sha"] for item in source["files"]}
        expected = {
            "Theorems/Thm_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean": "45a4edb2d3c2cf5ae08e153be5de8c0a6256ba92",
            "P2M/Sol/S_FLT_No2BridgeWiring_weightOneNewformExists_levelAtThree_not_cube_dvd.lean": "eba88fdc95d240c88f2a297ec571bb09f2853a35",
            "Theorems/Thm_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean": "122befe0ba0e03ee32c449616ee798df8f4416d8",
            "P2M/Sol/S_FLT_AbstractIntegralStructure_exists_weight_two_eigenform_congruent_of_isLatticeRealized.lean": "e9a2553778fa0e5972a5ee4e315264ea571951f2",
            "Theorems/Thm_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean": "7612ad9d43ac304212b63b1e7c3cecaccef862e5",
            "P2M/Sol/S_WeierstrassCurve_exists_heckeGaloisRepDatum_of_isResiduallyModularOfLevel_capped.lean": "be00efb9b05a43c125740c713f29aa4176fe9d60",
            "Theorems/Thm_CuspForm_exists_galoisRep_of_point.lean": "ed0943eaf4c1f491fbd5f7f6e92c89c14c01d076",
            "P2M/Sol/S_CuspForm_exists_galoisRep_of_point.lean": "875c3e5b98af6211ef1b3f89854ae619be60bb60",
            "Theorems/Thm_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean": "26109fa50b03405cd685fbd35ea1af9d8edff490",
            "P2M/Sol/S_CuspForm_exists_heckeGaloisRepDatum_pi_eq_and_isUnramifiedAt_of_exists_galoisRep_of_point.lean": "d15e2a857db2c5341db766977ee8f396e18402a6",
            "Theorems/Thm_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean": "026368351a6dbc1aeb0b11841f3070a922846b2c",
            "P2M/Sol/S_CuspForm_HeckeGaloisRepDatum_residual_isEquiv_baseChangeAlong_residualGaloisRepOf.lean": "876297e79256732ca20475e5c887ca80b78feafa",
            "Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean": "ce476ec47dcfa8fa4a3312a0eb1d9cd7d0b35ae5",
            "P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_ordinaryCondition.lean": "d6cd383acdb5431be7fab8db109da9041e34b35d",
            "Theorems/Thm_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean": "137a7074444c6ab04c0222779b44538f8b5a8263",
            "P2M/Sol/S_WeierstrassCurve_ofResidualGaloisRep_residualGaloisRepOf_flatCondition_of_ne_two.lean": "752feb6225bd2242c85bf9143a19f9bd8448fed6",
            "Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean": "05b25a5878aca1582969e675f454312967185918",
            "P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_inertia_moves_torsion_of_eq_three_capped_of_not_cube_dvd.lean": "d44b4a6d3d4dd433d892b3ab0d66f001a0d268f0",
            "Theorems/Thm_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean": "11d545f6b4a297a23e1849266f9ed46fc6f9f7f4",
            "P2M/Sol/S_WeierstrassCurve_exists_finite_extension_heckeGaloisRepDatum_patchingDatum_of_isResiduallyModular_of_level_of_not_sq_dvd_capped_of_not_cube_dvd.lean": "38e3b293456308ee261125a5cde4c9bd7425fc16",
            "Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean": "deb07e59fec99fd5aa6aacc801108c6d407cc370",
            "P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_ordinaryCondition_of_isSemistableModel.lean": "94e4a4329a77696d9c5972522f0c20584c06bbf0",
            "Theorems/Thm_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean": "ce77239eddcc58ce75b69748f39abba74cb6047a",
            "P2M/Sol/S_WeierstrassCurve_nonempty_deformationRingData_flatCondition_of_isSemistableModel.lean": "459626e722c4be652ee8cee69215aeae4f127d93",
            "Theorems/Thm_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean": "44ff7aadab1dc3590d99455ffe211c8072f0cf7f",
            "P2M/Sol/S_GaloisRep_DeformationRingData_exists_surjective_algHom_of_heckeGaloisRepDatum.lean": "55a1cf73bf3ecc9a4d9fbbdc9e9041a785169ac4",
            "Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean": "b52039f2b391e688a91dd39d8a23c39ed2378572",
            "P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_of_patchingDatum.lean": "8ed7bc6c8911cb52bda73cc11496fbc5158c6828",
            "Theorems/Thm_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean": "7fc80b9d100d6f66bd0565d2e559a3444630f669",
            "P2M/Sol/S_WeierstrassCurve_isModularModelOfLevel_conductorLevel_of_not_cube_dvd_of_modRepIsIrreducible_of_not_sq_dvd.lean": "4e34038171064df8cbc87a816196d5917ed49b47",
            "Theorems/Thm_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean": "95c8cdbbb32c2df23b2f3d80b30ba970021221f9",
            "P2M/Sol/S_WeierstrassCurve_isModularModelOfExactConductorLevel_of_level_conductorLevel.lean": "a629924b126f355f88527560130477734c948005",
            "Definitions/Def_GaloisRep_DeformationRingData.lean": "96516e01f35e9b2ebff11ec480480054826003c3",
            "Definitions/Def_CuspForm_HeckeGaloisRepDatum.lean": "4c2fe87db4cf09766c1f480ca1421af15a28a4a3",
            "Definitions/Def_Algebra_PatchingDatum.lean": "9556a753af871ed626420f3c3ce63a2a8920cb56",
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

    def test_bounded_source_audit_snapshot_records_interfaces_and_boundaries(self) -> None:
        snapshot = (ROOT / "proof_audit/BOUNDED_SOURCE_AUDIT_SNAPSHOT.md").read_text(encoding="utf-8")
        for required in (
            "FreyPackage.Mazur_Frey",
            "EisensteinQuotientInvariantsFiniteAt",
            "CuspidalClassSurvives",
            "MazurQuotientSpecialization",
            "TateCuspCriterion",
            "moduliPointExists_jQuotVelu_of_mult_two",
            "Wiles 0.2",
            "Ribet Theorem 5.3",
            "S2_Gamma0_2_eq_zero",
            "47 theorem modules",
            "DEFERRED_NOT_DEFAULT_NEXT_TASK",
        ):
            self.assertIn(required, snapshot)
        audit = json.loads((ROOT / "data/audit-status.json").read_text(encoding="utf-8"))
        statuses = {stage["id"]: stage["status"] for stage in audit["stages"]}
        self.assertEqual(statuses["S3"], "PARTIALLY_SOURCE_AUDITED")
        self.assertEqual(statuses["S4"], "PARTIALLY_SOURCE_AUDITED")
        self.assertEqual(statuses["S5"], "PARTIALLY_SOURCE_AUDITED")

if __name__ == "__main__":
    unittest.main()

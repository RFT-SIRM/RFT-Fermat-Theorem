#!/usr/bin/env python3
"""Validate source pins, claims, local links, and pre-release metadata."""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
VALID_STATUSES = {
    "ESTABLISHED_DEFINITION",
    "EXTERNAL_FORMALIZATION",
    "EXTERNAL_VERIFICATION",
    "LEAN_CHECKED_LOCAL",
    "LEAN_CHECKED_IMPORTED",
    "HUMAN_RECONSTRUCTED",
    "WRITTEN_PROOF",
    "EXACT_CERTIFICATE",
    "NUMERICALLY_REPRODUCED",
    "SOURCE_AUDITED",
    "PROPOSED",
    "OPEN",
    "NOT_ESTABLISHED",
    "REFUTED",
}
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
REQUIRED_FILES = (
    "README.md",
    "docs/assets/fermat-research-banner.svg",
    "docs/badges/flt-target.svg",
    "docs/badges/frey-route.svg",
    "docs/badges/galois-audit.svg",
    "docs/badges/modularity.svg",
    "docs/badges/level-lowering.svg",
    "docs/badges/lean-bridge.svg",
    "docs/badges/pinned-source.svg",
    "docs/badges/classical-audit.svg",
    "docs/badges/evidence-ledger.svg",
    "docs/badges/ci-workflow.svg",
    "CHARTER.md",
    "FLT_STATEMENT.md",
    "CURRENT_STATUS.md",
    "METHODOLOGY.md",
    "CLAIMS_AND_EVIDENCE.md",
    "ROADMAP.md",
    "OPEN_PROBLEMS.md",
    "references/PINNED_SOURCES.md",
    "proof_audit/PROOF_SPINE.md",
    "proof_audit/STAGE_01_03_AUDIT.md",
    "proof_audit/S3_ROOT_EVIDENCE_MATRIX.md",
    "proof_audit/STAGE_04_06_SOURCE_MAP.md",
    "proof_audit/STAGE_04_06_AUDIT.md",
    "proof_audit/S3_LARGE_PRIME_CALL_INVENTORY.md",
    "RFTFermat/Target.lean",
    "CITATION.cff",
    "pyproject.toml",
    ".zenodo.json",
    "CHANGELOG.md",
    "LICENSE",
    "NOTICE",
)


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object.")
    return value


def validate_release_metadata(root: Path, errors: list[str]) -> None:
    """Keep package, citation and Zenodo release metadata in sync."""
    try:
        project_doc = tomllib.loads(
            (root / "pyproject.toml").read_text(encoding="utf-8")
        )
        zenodo_doc = load_json(root / ".zenodo.json")
        citation_text = (root / "CITATION.cff").read_text(encoding="utf-8")
        citation_lines = citation_text.splitlines()

        citation_version = None
        citation_license = None
        citation_title = None
        for line in citation_lines:
            if line.startswith("version:"):
                citation_version = line.split(":", 1)[1].strip().strip('"').strip("'")
            elif line.startswith("license:"):
                citation_license = line.split(":", 1)[1].strip().strip('"').strip("'")
            elif line.startswith("title:"):
                citation_title = line.split(":", 1)[1].strip().strip('"').strip("'")

        if citation_version is None:
            errors.append("CITATION.cff must define a version.")
            return
        version_parts = citation_version.split(".")
        if len(version_parts) != 3 or not all(part.isdigit() for part in version_parts):
            errors.append(
                "CITATION.cff version must be a stable semantic version (MAJOR.MINOR.PATCH)."
            )

        project = project_doc["project"]
        python_version = project["version"]
        zenodo_version = zenodo_doc.get("version")
        if python_version != citation_version or zenodo_version != citation_version:
            errors.append(
                "Release version mismatch: "
                f"CITATION.cff={citation_version!r}, "
                f"pyproject.toml={python_version!r}, .zenodo.json={zenodo_version!r}"
            )

        lakefile = (root / "lakefile.lean").read_text(encoding="utf-8")
        expected_lake_version = f'version := v!"{citation_version}"'
        if expected_lake_version not in lakefile:
            errors.append(
                "Version mismatch between CITATION.cff and lakefile.lean; "
                f"expected {expected_lake_version!r}."
            )

        if zenodo_doc.get("title") != citation_title or not citation_title:
            errors.append("CITATION.cff and .zenodo.json titles must be present and identical.")
        if "affiliation: RFT-SIRM" not in citation_text:
            errors.append("CITATION.cff affiliation must use the public label RFT-SIRM.")

        python_license = project.get("license", {}).get("text")
        if citation_license != "Apache-2.0":
            errors.append("CITATION.cff license must be Apache-2.0.")
        if python_license != "Apache-2.0" or zenodo_doc.get("license") != "Apache-2.0":
            errors.append("pyproject.toml and .zenodo.json licenses must both be Apache-2.0.")

        if zenodo_doc.get("upload_type") != "software":
            errors.append(".zenodo.json upload_type must be 'software'.")
        if zenodo_doc.get("access_right") != "open":
            errors.append(".zenodo.json access_right must be 'open'.")
        if zenodo_doc.get("language") != "eng":
            errors.append(".zenodo.json language must be 'eng'.")
        if not zenodo_doc.get("creators"):
            errors.append(".zenodo.json must define at least one creator.")
        else:
            expected_creator = {
                "name": "Zaprudnov, Evgeny",
                "affiliation": "RFT-SIRM",
                "orcid": "0009-0007-8052-390X",
            }
            if expected_creator not in zenodo_doc["creators"]:
                errors.append(".zenodo.json creator identity must match the public RFT-SIRM author metadata.")

        related = zenodo_doc.get("related_identifiers", [])
        if not any(
            item.get("identifier") == "https://github.com/RFT-SIRM/RFT-Fermat-Theorem"
            and item.get("relation") == "isSupplementTo"
            and item.get("resource_type") == "software"
            for item in related
        ):
            errors.append(".zenodo.json must identify the GitHub software repository as a related work.")
        if not zenodo_doc.get("keywords"):
            errors.append(".zenodo.json must define at least one keyword.")
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        errors.append(f"Release metadata validation failed: {exc}")

def validate_audit_status(root: Path, errors: list[str]) -> None:
    """Keep the published six-stage status aligned with its source-audit record."""
    try:
        audit = load_json(root / "data/audit-status.json")
        stages = audit.get("stages", [])
        statuses = {stage.get("id"): stage.get("status") for stage in stages}
        expected = {
            "S1": "SOURCE_AUDITED",
            "S2": "SOURCE_AUDITED",
            "S3": "PARTIALLY_SOURCE_AUDITED",
            "S4": "PARTIALLY_SOURCE_AUDITED",
            "S5": "PARTIALLY_SOURCE_AUDITED",
            "S6": "SOURCE_AUDITED",
        }
        if statuses != expected:
            errors.append("data/audit-status.json must preserve the acceptance-gated S1-S6 status map.")
        for stage in stages:
            document = stage.get("document")
            if not isinstance(document, str) or not (root / document).is_file():
                errors.append(f"Audit stage {stage.get('id')} references a missing document: {document}")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"Audit-status validation failed: {exc}")

def validate_project(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"Missing required file: {relative}")

    validate_release_metadata(root, errors)
    validate_audit_status(root, errors)

    try:
        pins_doc = load_json(root / "data/source-pins.json")
        claims_doc = load_json(root / "data/claims.json")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return errors + [f"Cannot read project registry JSON: {exc}"]

    sources = pins_doc.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("data/source-pins.json must contain a non-empty sources list.")
        sources = []

    source_ids: set[str] = set()
    for source in sources:
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            errors.append("Every source pin must have a non-empty id.")
            continue
        if source_id in source_ids:
            errors.append(f"Duplicate source id: {source_id}")
        source_ids.add(source_id)
        commit = source.get("commit")
        if commit is not None and not SHA_RE.fullmatch(str(commit)):
            errors.append(f"Invalid immutable commit for source {source_id}: {commit}")
        file_pins = source.get("files", [])
        if not isinstance(file_pins, list):
            errors.append(f"File pins for source {source_id} must be a list.")
            continue
        seen_paths: set[str] = set()
        for file_pin in file_pins:
            file_path = file_pin.get("path")
            blob_sha = file_pin.get("blob_sha")
            if not isinstance(file_path, str) or not file_path:
                errors.append(f"Source {source_id} has a file pin without a path.")
                continue
            if file_path in seen_paths:
                errors.append(f"Source {source_id} has duplicate file pin: {file_path}")
            seen_paths.add(file_path)
            if not SHA_RE.fullmatch(str(blob_sha or "")):
                errors.append(f"Source {source_id} has an invalid blob SHA for {file_path}.")

    claims = claims_doc.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("data/claims.json must contain a non-empty claims list.")
        claims = []

    claim_ids: set[str] = set()
    for claim in claims:
        claim_id = claim.get("id")
        if not isinstance(claim_id, str) or not claim_id:
            errors.append("Every claim must have a non-empty id.")
            continue
        if claim_id in claim_ids:
            errors.append(f"Duplicate claim id: {claim_id}")
        claim_ids.add(claim_id)

        status = claim.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"Invalid status for {claim_id}: {status}")

        for source_id in claim.get("sources", []):
            if source_id not in source_ids:
                errors.append(f"Unknown source id {source_id} in claim {claim_id}")

        if not isinstance(claim.get("scope"), str) or not claim["scope"]:
            errors.append(f"Claim {claim_id} has no scope.")
        if not isinstance(claim.get("remaining_obligations"), list):
            errors.append(f"Claim {claim_id} remaining_obligations must be a list.")
        if not isinstance(claim.get("next_step"), str) or not claim["next_step"]:
            errors.append(f"Claim {claim_id} has no next_step.")

    for markdown in root.rglob("*.md"):
        try:
            content = markdown.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"Cannot read {markdown.relative_to(root)}: {exc}")
            continue

        for raw_target in LINK_RE.findall(content):
            target = raw_target.strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//"):
                continue
            relative = unquote(parsed.path)
            if not relative:
                continue
            candidate = (markdown.parent / relative).resolve()
            if not candidate.exists():
                errors.append(
                    f"Broken local link in {markdown.relative_to(root)}: {target}"
                )

    return errors


def main() -> int:
    errors = validate_project()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Project registry, metadata, immutable source pins and local Markdown links: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

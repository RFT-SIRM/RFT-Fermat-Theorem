#!/usr/bin/env python3
"""Validate source pins, the claims registry and local Markdown links."""

from __future__ import annotations

import json
import re
import sys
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
    "PROPOSED",
    "OPEN",
    "NOT_ESTABLISHED",
    "REFUTED",
}
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
LINK_RE = re.compile(r"(?<!!)\\[[^\\]]+\\]\\(([^)]+)\\)")
REQUIRED_FILES = (
    "README.md",
    "CHARTER.md",
    "FLT_STATEMENT.md",
    "CURRENT_STATUS.md",
    "METHODOLOGY.md",
    "CLAIMS_AND_EVIDENCE.md",
    "ROADMAP.md",
    "OPEN_PROBLEMS.md",
    "references/PINNED_SOURCES.md",
    "proof_audit/PROOF_SPINE.md",
    "RFTFermat/Target.lean",
)


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_project(root: Path = ROOT) -> list[str]:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"Missing required file: {relative}")

    try:
        pins_doc = load_json(root / "data/source-pins.json")
        claims_doc = load_json(root / "data/claims.json")
    except (OSError, json.JSONDecodeError) as exc:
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
        if commit is not None and not SHA_RE.fullmatch(commit):
            errors.append(f"Invalid immutable commit for source {source_id}: {commit}")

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
    print("Project registry, immutable source pins and local Markdown links: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Check the durable authoring route and its volatile-state boundary.

This gate intentionally checks the contracts between the project entry point,
authoring documents, the cold-start rubric, and the active handoff. It does not
try to prove that a model can author good cards; that remains a Human/agent
review question covered by the rubric.
"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "START_HERE.md",
    "docs/CONTENT_AUTHORING.md",
    "docs/CONTENT_STYLE_HIEP_HOANG.md",
    "docs/CONTENT_QUALITY_PLAYBOOK.md",
    "docs/AI_AUTHORING_ACCEPTANCE_TEST.md",
    "40-State/CURRENT_STATE.md",
    "50-Evidence/EVIDENCE_INDEX.md",
    "gates/gates.json",
    "80-Handoffs/NEXT_AI_PROMPT.md",
]

ROUTING_TARGETS = [
    "docs/CONTENT_AUTHORING.md",
    "docs/CONTENT_STYLE_HIEP_HOANG.md",
    "docs/CONTENT_QUALITY_PLAYBOOK.md",
    "docs/AI_AUTHORING_ACCEPTANCE_TEST.md",
    "40-State/CURRENT_STATE.md",
    "50-Evidence/EVIDENCE_INDEX.md",
    "gates/gates.json",
    "80-Handoffs/NEXT_AI_PROMPT.md",
]

AUTHORING_REQUIREMENTS = {
    "docs/CONTENT_AUTHORING.md": [
        "exactly one complete retrieval question",
        "transfer_prompt",
        "transfer_answer",
        "source reference",
        "versioned revision",
    ],
    "docs/CONTENT_STYLE_HIEP_HOANG.md": [
        "exactly one complete retrieval question",
        "compact recall seed",
        "transfer_prompt",
        "transfer_answer",
        "true lexemes require Hiệp's item approval",
    ],
    "docs/AI_AUTHORING_ACCEPTANCE_TEST.md": [
        "exactly one simple/direct/clear question",
        "genuinely different analogous situation",
        "true new words/phrases",
        "additive revisions",
        "focused and cumulative gates",
    ],
    "docs/CONTENT_QUALITY_PLAYBOOK.md": [
        "One card has one retrieval target",
        "Audit the root and major branches first",
        "True lexeme records",
        "Source, research and resource adoption",
        "Review before publication",
        "Checkpoint discipline",
    ],
}

# These documents are durable navigation/contracts or the active handoff. The
# current state file, evidence, source captures and superseded handoffs are
# deliberately outside this scan because they are their own lifecycle owners.
STABLE_BOUNDARY_FILES = [
    "START_HERE.md",
    "docs/PRODUCT_SPEC.md",
    "docs/LEARNING_ALGORITHM.md",
    "docs/KNOWLEDGE_GRAPH.md",
    "docs/ARCHITECTURE.md",
    "docs/CONTENT_AUTHORING.md",
    "docs/CONTENT_STYLE_HIEP_HOANG.md",
    "docs/CONTENT_QUALITY_PLAYBOOK.md",
    "docs/CURRICULUM_EXPANSION_ROADMAP.md",
    "docs/COLLECTIONS_AND_AUTHORING.md",
    "80-Handoffs/NEXT_AI_PROMPT.md",
]

VOLATILE_MARKERS = [
    re.compile(r"\bVITE_STUDY_MODE\b"),
    re.compile(r"\bsessionStorage\b"),
    re.compile(r"\b(?:English|Web Systems|built-in|study)\s+(?:currently\s+)?(?:contains|adds|therefore contains|has)\s+\d{1,4}\b", re.I),
    re.compile(r"\b(?:exactly|all|total(?:ing)?|containing)\s+\d{1,4}\s+(?:published\s+|source-linked\s+|owner-approved\s+)?cards?\b", re.I),
    re.compile(r"\b\d{1,4}\s+(?:Core|Empower|Web Systems|approved|published|studyable)\s+cards?\b", re.I),
    re.compile(r"\b(?:zero|0)\s+pending\s+(?:true\s+)?(?:lexeme|word|phrase|review)", re.I),
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def add_missing(result: list[str], path: str, text: str, phrases: list[str]) -> None:
    for phrase in phrases:
        if phrase not in text:
            result.append(f"{path}: missing required authoring-memory phrase {phrase!r}")


def check() -> dict[str, list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required routed file: {relative}")

    start_path = ROOT / "START_HERE.md"
    if start_path.is_file():
        start_text = start_path.read_text(encoding="utf-8")
        links = {target.split("#", 1)[0].strip() for target in LINK_RE.findall(start_text)}
        for target in ROUTING_TARGETS:
            if target not in links:
                errors.append(f"START_HERE.md does not route to {target}")
        if "Put counts, active versions, approval totals, runtime mode and current blockers only in `40-State/CURRENT_STATE.md`." not in start_text:
            errors.append("START_HERE.md must name CURRENT_STATE.md as the volatile owner")

    for relative, phrases in AUTHORING_REQUIREMENTS.items():
        path = ROOT / relative
        if path.is_file():
            add_missing(errors, relative, path.read_text(encoding="utf-8"), phrases)

    state = ROOT / "40-State/CURRENT_STATE.md"
    if state.is_file():
        state_text = state.read_text(encoding="utf-8")
        if "Current State" not in state_text:
            errors.append("40-State/CURRENT_STATE.md is not recognizable as the volatile state owner")
        if "last_verified:" not in state_text:
            errors.append("40-State/CURRENT_STATE.md must expose last_verified")

    for relative in STABLE_BOUNDARY_FILES:
        path = ROOT / relative
        if not path.is_file():
            continue
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for marker in VOLATILE_MARKERS:
                if marker.search(line):
                    errors.append(
                        f"{relative}:{line_no}: volatile count/mode duplicated in stable boundary: {line.strip()}"
                    )
                    break

    handoff = ROOT / "80-Handoffs/NEXT_AI_PROMPT.md"
    if handoff.is_file():
        handoff_text = handoff.read_text(encoding="utf-8")
        if "40-State/CURRENT_STATE.md" not in handoff_text:
            errors.append("active handoff must route changing facts to CURRENT_STATE.md")
        if "80-Handoffs/LUNA_CONTENT_COMPLETION_PROMPT.md" not in handoff_text:
            errors.append("active handoff must route the bounded Luna programme")

    info.append(f"Checked {len(REQUIRED_FILES)} routed files and {len(STABLE_BOUNDARY_FILES)} stable boundaries")
    info.append("Cold-start model capability remains unproven; this gate covers deterministic repository contracts only")
    return {"errors": errors, "warnings": warnings, "info": info}


def main() -> int:
    result = check()
    for message in result["info"]:
        print(f"[INFO] {message}")
    for message in result["warnings"]:
        print(f"[WARN] {message}")
    if result["errors"]:
        print(f"[FAIL] authoring memory contract: {len(result['errors'])} error(s)")
        for message in result["errors"]:
            print(f" - {message}")
        return 1
    print("[PASS] authoring route, one-question contract, volatile owner and cold-start rubric")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

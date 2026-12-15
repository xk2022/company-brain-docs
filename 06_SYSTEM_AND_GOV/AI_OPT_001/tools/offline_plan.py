#!/usr/bin/env python3
"""Offline source-read planner. No model, network, tools or work-record writes."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = "9304428d5d71dc64a44d06147c760a6032fbb8bf"
BASE_TREE = "97c41c82d280601474b5255639937e2760a6cb80"
ROLES = ["GM", "HEADHUNTER", "SALES", "MARKETING", "PRODUCT_MANAGER", "DESIGNER", "PROJECT_MANAGER", "CUSTOMER_SUCCESS", "ARCHITECT", "PLATFORM_ENGINEER", "PRODUCT_ENGINEER", "DEVOPS", "FINANCE", "ADMIN", "AI_GOVERNANCE", "QA", "SECURITY"]
MANDATORY = ["README.md", "00_CHARTER/CORPORATE_CHARTER.md", "00_CHARTER/AUTHORITY_AND_APPROVAL.md", "00_CHARTER/SECURITY_AND_PRIVACY.md", "00_CHARTER/DOCUMENT_GOVERNANCE.md", "01_EXECUTIVE/GM_SYSTEM_PROMPT.md", "01_EXECUTIVE/GM_OPERATING_MANUAL.md", "01_EXECUTIVE/TASK_INTAKE_GATE.md"]
SHARED = ["00_CHARTER/V2_COMMON_CONTRACT.md", "02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md"]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def source(path):
    # A fixed Git object is a content identifier, never an ACL / effectivity proof.
    data = git("show", f"{BASE}:{path}")
    return {"repo": "xk2022/company-brain-docs", "path": path, "commit": BASE,
            "blob": git("rev-parse", f"{BASE}:{path}").decode().strip(),
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}


def make_plan(request):
    role = request.get("role")
    if role not in ROLES:
        raise ValueError("unknown role; no automatic substitute")
    if request.get("domain") != "company":
        return {"decision": "STOP_DEPENDENT_OPERATION", "reason": "CROSS_DOMAIN_NOT_AUTHORIZED", "reads": [], "execution_enabled": False}
    skills = request.get("skills", [])
    if not isinstance(skills, list) or len(skills) > 2:
        raise ValueError("pick necessary 0–2 skill slices; split task rather than silently truncate")
    allowed_skills = set(git("ls-tree", "-r", "--name-only", BASE, "03_SKILLS/").decode().splitlines()) - {"03_SKILLS/README.md"}
    if any(s not in allowed_skills for s in skills):
        raise ValueError("skill absent from fixed candidate")
    paths = MANDATORY + SHARED + [f"02_ORGANIZATION/roles/{role}.md"] + skills
    # Source identity is fixed. Visibility, grant, approval, effectivity and hold
    # freshness are separate assertions, supplied only by synthetic fixtures here.
    proof = request.get("proof", {})
    same_context = bool(request.get("context_id")) and request.get("context_id") == proof.get("context_id")
    assertions = ["mandatory_read_completed", "scope_valid", "effectivity_unchanged", "approval_current", "hold_checked", "original_record_revision_current"]
    identity_keys = ["task_ref", "role", "domain", "purpose", "repo_ref", "environment", "unique_execution_owner"]
    same_identity = all(request.get(k) is not None and request.get(k) == proof.get("identity", {}).get(k) for k in identity_keys)
    evidence_keys = ["grant_ref", "effectivity_ref", "approval_ref", "hold_ref", "visibility_evidence_ref"]
    evidence_present = all(proof.get("evidence", {}).get(k) for k in evidence_keys)
    globally_reusable = same_context and same_identity and evidence_present and all(proof.get(k) is True for k in assertions)
    risk = request.get("risk", "normal")
    force = risk in {"authority_unclear", "major_decision", "security_incident"}
    reads = []
    for path in dict.fromkeys(paths):
        ref = source(path)
        prior = proof.get("sources", {}).get(path, {})
        reusable = globally_reusable and not force and prior.get("blob") == ref["blob"] and prior.get("content_visible") is True
        reads.append({**ref, "mode": "REUSE_VISIBLE_CONTENT" if reusable else "READ_FULL_ORIGINAL",
                      "basis": "SYNTHETIC_CONTEXT_PROOF" if reusable else "COLD_OR_INVALIDATED_OR_BACKCHECK"})
    return {"candidate_base": BASE, "base_tree": BASE_TREE, "role": role, "unique_execution_owner": role,
            "decision": "LOCAL_READ_PLAN_ONLY", "simulation_only": True,
            "reads": reads, "full_original_backcheck": force,
            "external_required": [{"repo": "xk2022/xplore-kaleidoscope", "path": "20_memory/01_COMPANY/operating-status.md", "status": "NOT_VERIFIED", "purpose": "current company startup applicability; frozen local source cannot prove current status/hold"}],
            "execution_enabled": False, "grants_created": [], "bot_assignments_changed": False,
            "runtime_status": "NOT_VERIFIED", "reason": "GROK_QUOTA_EXHAUSTED",
            "note": "This plan neither grants authority nor replaces mandatory originals. Missing current source/scope evidence stops dependent Runtime operations; local document work can continue."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path, help="synthetic JSON only; do not supply secrets")
    args = parser.parse_args()
    print(json.dumps(make_plan(json.loads(args.request.read_text())), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

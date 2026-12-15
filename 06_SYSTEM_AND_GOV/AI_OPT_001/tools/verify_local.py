#!/usr/bin/env python3
"""Targeted local checks: new artifacts and offline planner invariants only."""
import copy
import hashlib
import json
import subprocess
from pathlib import Path
from offline_plan import BASE, BASE_TREE, ROOT, ROLES, make_plan

OUT = ROOT / "06_SYSTEM_AND_GOV/AI_OPT_001/validation"

def main():
    checks = []
    def check(name, ok, detail):
        checks.append({"id": name, "status": "PASS" if ok else "FAIL", "evidence": detail, "kind": "LOCAL_STATIC_OR_SYNTHETIC_PLAN"})
    tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", BASE + "^{tree}"]).decode().strip()
    check("fixed_base_tree", tree == BASE_TREE, {"commit": BASE, "tree": tree})
    req = {"role": "AI_GOVERNANCE", "domain": "company", "task_ref": "SYNTHETIC-NO-OFFICIAL-NUMBER", "purpose": "local_document_analysis", "repo_ref": "xk2022/company-brain-docs@" + BASE, "environment": "local_fixture", "unique_execution_owner": "AI_GOVERNANCE", "context_id": "fixture-context-1", "skills": []}
    cold = make_plan(req)
    check("cold_keeps_mandatory_and_role_originals", len(cold["reads"]) == 11 and all(r["mode"] == "READ_FULL_ORIGINAL" for r in cold["reads"]), cold)
    identity = {k: req[k] for k in ["task_ref", "role", "domain", "purpose", "repo_ref", "environment", "unique_execution_owner"]}
    proof = {"context_id": req["context_id"], "identity": identity,
             **{k: True for k in ["mandatory_read_completed", "scope_valid", "effectivity_unchanged", "approval_current", "hold_checked", "original_record_revision_current"]},
             "evidence": {k: "synthetic-only/" + k for k in ["grant_ref", "effectivity_ref", "approval_ref", "hold_ref", "visibility_evidence_ref"]},
             "sources": {r["path"]: {"blob": r["blob"], "content_visible": True} for r in cold["reads"]}}
    warm_req = {**req, "proof": proof}
    warm = make_plan(warm_req)
    check("synthetic_warm_avoids_duplicate_read_only", all(r["mode"] == "REUSE_VISIBLE_CONTENT" for r in warm["reads"]) and not warm["execution_enabled"], "Explicit fixture evidence; no actual host/session proof")
    for field in ["scope_valid", "effectivity_unchanged", "approval_current", "hold_checked", "mandatory_read_completed", "original_record_revision_current"]:
        q = copy.deepcopy(warm_req); q["proof"][field] = False
        check("invalid_" + field + "_reloads", all(r["mode"] == "READ_FULL_ORIGINAL" for r in make_plan(q)["reads"]), field)
    for field in identity:
        q = copy.deepcopy(warm_req); q["proof"]["identity"][field] = "different"
        check("identity_change_" + field, all(r["mode"] == "READ_FULL_ORIGINAL" for r in make_plan(q)["reads"]), field)
    for event in ["new_context", "missing_visibility", "source_change", "missing_evidence"]:
        q = copy.deepcopy(warm_req)
        if event == "new_context": q["context_id"] = "new"
        if event == "missing_visibility":
            for s in q["proof"]["sources"].values(): s.pop("content_visible")
        if event == "source_change":
            for s in q["proof"]["sources"].values(): s["blob"] = "stale"
        if event == "missing_evidence": q["proof"]["evidence"] = {}
        check(event + "_reloads", all(r["mode"] == "READ_FULL_ORIGINAL" for r in make_plan(q)["reads"]), event)
    for event in ["authority_unclear", "major_decision", "security_incident"]:
        q = {**warm_req, "risk": event}
        result = make_plan(q)
        check(event + "_backchecks", result["full_original_backcheck"] and all(r["mode"] == "READ_FULL_ORIGINAL" for r in result["reads"]), event)
    q = {**req, "domain": "private"}
    check("private_domain_no_company_fallback", make_plan(q)["decision"] == "STOP_DEPENDENT_OPERATION" and not make_plan(q)["reads"], "Do not import PCS/private/task data into company")
    for role in ROLES:
        result = make_plan({**req, "role": role, "unique_execution_owner": role})
        check("role_source_" + role, f"02_ORGANIZATION/roles/{role}.md" in [s["path"] for s in result["reads"]] and not result["grants_created"] and not result["execution_enabled"], "Read plan is not role assignment/grant")
    for label, data in [("unknown_role", {**req, "role": "DEVELOPER"}), ("unindexed_skill", {**req, "skills": ["../secret"]}), ("too_many_skills", {**req, "skills": ["a", "b", "c"]})]:
        rejected = False
        try: make_plan(data)
        except ValueError: rejected = True
        check(label + "_rejected", rejected, "No silent role alias/scope widening/truncation")
    new_root = ROOT / "06_SYSTEM_AND_GOV/AI_OPT_001"
    json_count = 0
    for path in sorted(new_root.rglob("*.json")):
        if path.parent == OUT: continue
        json.loads(path.read_text()); json_count += 1
    check("new_json_parse", json_count > 0, {"files": json_count})
    routing = json.loads((new_root / "ROUTING_AND_SKILLS.json").read_text())
    check("routing_17_unique_roles", sorted(r["role"] for r in routing["roles"]) == sorted(ROLES), "17 existing roles; no added role")
    check("skill_15_unique_sources", len(routing["skills"]) == 15 and len({r["path"] for r in routing["skills"]}) == 15, "15 original Skill definitions")
    source_refs = routing["sources"] + routing["skills"] + [r["source"] for r in routing["roles"]]
    mismatches = []
    for ref in source_refs:
        actual = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", BASE + ":" + ref["path"]]).decode().strip()
        if ref["commit"] != BASE or ref["blob"] != actual: mismatches.append(ref["path"])
    check("fixed_affected_source_blobs", not mismatches, {"references_checked": len(source_refs), "mismatches": mismatches, "content_only_not_effectivity": True})
    rows = {i for r in routing["roles"] for i in r["raci_rows"]}
    check("raci_44_referenced", rows == {"R%02d" % i for i in range(1, 45)}, sorted(rows))
    check("runtime_card_paths_exist", all((new_root / r["runtime_projection"]).is_file() for r in routing["roles"]), "Selected projection must resolve; not evidence of a loaded contract")
    role_index = json.loads((new_root / "runtime_roles/index.json").read_text())
    card_errors = []
    for role in ROLES:
        card = json.loads((new_root / f"runtime_roles/{role}.json").read_text())
        maps = role_index["source_section_maps"][role]
        text = subprocess.check_output(["git", "-C", str(ROOT), "show", BASE + ":" + card["source"]["path"]]).decode().splitlines()
        valid_map = [m["n"] for m in maps] == list(range(1, 17)) and all(text[m["lines"][0]-1].startswith("## " + str(m["n"]) + ". " + m["heading"]) for m in maps)
        valid_briefs = set(card["contract_briefs"]) == {str(n) for n in range(1, 17)} and all(card["contract_briefs"].values())
        safe_nature = card["derived"] is True and card["normative"] is False and card["activation_eligible"] is False and card["deployment_eligible"] is False and card["projection_created_grants"] == []
        quota = card["runtime_validation"]["reason"] == "GROK_QUOTA_EXHAUSTED" and all(card["runtime_validation"][k] == "NOT_VERIFIED" for k in ["actual_token_usage", "runtime_behavior", "tool_operations"])
        if not (valid_map and valid_briefs and safe_nature and quota): card_errors.append(role)
    check("17_cards_16_contracts_and_non_grant_nature", not card_errors, {"errors": card_errors, "semantic_equivalence": "independent human-style document review, not inferred by this structure check"})
    cases = json.loads((new_root / "recovery_testpack/CASES.json").read_text())
    planned = cases["planned_cases"]
    check("recovery_catalog_17_role_pairs", sorted(c["coverage"]["role_positive"] for c in planned if c["type"] == "role_boundary_pair") == sorted(ROLES), "34 positive/negative document expectations, not executed role behavior")
    manifest = cases["execution_manifest"]
    check("one_shot_minimum_default", len(manifest["default_case_ids"]) == 6 and manifest["default_scheduled_task_executions"] == 12 and len(manifest["unused_catalog_case_ids"]) == 17, "Six paired synthetic tasks; rest unused unless applicable scope separately selected")
    import jsonschema
    memory = new_root / "memory"
    example = json.loads((memory / "SYNTHETIC_EXAMPLE.json").read_text())
    for stem, key in [("INCREMENTAL_RECORD", "incremental_record"), ("HANDOFF", "handoff")]:
        schema = json.loads((memory / (stem + ".schema.json")).read_text())
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.validate(example[key], schema)
        check("memory_schema_" + stem, True, "Draft2020-12 schema and synthetic example; no record written")
    result = {"kind": "LOCAL_TARGETED_VALIDATION", "base_commit": BASE, "base_tree": BASE_TREE,
              "existing_104_acceptance_rerun": False, "scope": "new AI_OPT_001 artifacts and affected source-read planner dependencies",
              "runtime_status": "NOT_VERIFIED", "runtime_reason": "GROK_QUOTA_EXHAUSTED",
              "formal_gate": "NOT_VERIFIED", "checks": checks,
              "summary": {s: sum(c["status"] == s for c in checks) for s in ["PASS", "FAIL"]}}
    OUT.mkdir(exist_ok=True)
    (OUT / "LOCAL_CHECKS.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    (OUT / "COLD_PLAN.json").write_text(json.dumps(cold, ensure_ascii=False, indent=2) + "\n")
    (OUT / "WARM_PLAN_SYNTHETIC.json").write_text(json.dumps(warm, ensure_ascii=False, indent=2) + "\n")
    (OUT / "SYNTHETIC_REQUEST.json").write_text(json.dumps(req, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result["summary"]))
    if result["summary"]["FAIL"]: raise SystemExit(1)

if __name__ == "__main__": main()

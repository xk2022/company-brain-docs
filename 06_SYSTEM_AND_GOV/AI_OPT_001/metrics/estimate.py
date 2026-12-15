#!/usr/bin/env python3
"""Reproducible LOCAL STATIC text estimates; no network, model, grants or work writes.

Only selected immutable base objects and the new AI-OPT artifacts are read. This
is not a rerun of the 104-file baseline verification. Without validated local BPE
files it writes bytes/codepoints and null tokenizer metrics, never chars/4.
"""
import argparse
import hashlib
import importlib.metadata
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OPT = HERE.parent
BASE = "9304428d5d71dc64a44d06147c760a6032fbb8bf"
TREE = "97c41c82d280601474b5255639937e2760a6cb80"
ROLES = ["GM", "HEADHUNTER", "SALES", "MARKETING", "PRODUCT_MANAGER", "DESIGNER", "PROJECT_MANAGER", "CUSTOMER_SUCCESS", "ARCHITECT", "PLATFORM_ENGINEER", "PRODUCT_ENGINEER", "DEVOPS", "FINANCE", "ADMIN", "AI_GOVERNANCE", "QA", "SECURITY"]
MANDATORY = ["README.md", "00_CHARTER/CORPORATE_CHARTER.md", "00_CHARTER/AUTHORITY_AND_APPROVAL.md", "00_CHARTER/SECURITY_AND_PRIVACY.md", "00_CHARTER/DOCUMENT_GOVERNANCE.md", "01_EXECUTIVE/GM_SYSTEM_PROMPT.md", "01_EXECUTIVE/GM_OPERATING_MANUAL.md", "01_EXECUTIVE/TASK_INTAKE_GATE.md"]
SHARED = ["00_CHARTER/V2_COMMON_CONTRACT.md", "02_ORGANIZATION/EMPLOYEE_SKILL_MATRIX.md"]
EXPECTED = {"cl100k_base":"223921b76ee99bde995b7ff738513eef100fb51d18c93597a113bcffe865b2a7", "o200k_base":"446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"}
SEPARATOR = "\n\n---LOCAL_STATIC_PACKET_BOUNDARY---\n\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def load_encoders(vocab_dir):
    details = {}
    encoders = {}
    try:
        import tiktoken
        from tiktoken.load import load_tiktoken_bpe
        import tiktoken_ext.openai_public as public
    except ImportError:
        return {}, {"status":"TOKENIZER_PACKAGE_UNAVAILABLE", "actual_grok_tokenizer":"UNKNOWN"}
    # Do not call get_encoding: its default constructor may make a network call.
    # Replace the source loader with a LOCAL-ONLY checked path for each constructor.
    def local_loader(url, expected_hash):
        name = url.rsplit("/", 1)[-1].removesuffix(".tiktoken")
        path = vocab_dir / f"{name}.tiktoken"
        if name not in EXPECTED or expected_hash != EXPECTED[name]:
            raise ValueError("unexpected vocabulary identity")
        if sha(path.read_bytes()) != expected_hash:
            raise ValueError("local vocabulary hash mismatch")
        return load_tiktoken_bpe(str(path), expected_hash=expected_hash)
    old = public.load_tiktoken_bpe
    public.load_tiktoken_bpe = local_loader
    try:
        for name in EXPECTED:
            try:
                spec = getattr(public, name)()
                encoders[name] = tiktoken.Encoding(**spec)
                details[name] = {"status":"LOCAL_PROXY_AVAILABLE", "package":"tiktoken", "package_version":importlib.metadata.version("tiktoken"), "canonical_bpe_sha256":EXPECTED[name], "special_tokens":{"allowed":[], "disallowed":[]}, "grok_tokenizer":False}
            except (FileNotFoundError, ValueError) as exc:
                details[name] = {"status":"TOKENIZER_VOCAB_UNAVAILABLE", "reason":str(exc), "token_count":None}
    finally:
        public.load_tiktoken_bpe = old
    return encoders, details


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--vocab-dir", type=Path, default=Path("/workspace/scratch/ai-opt-001-tokenizers"))
    p.add_argument("--output-dir", type=Path, default=HERE)
    args = p.parse_args()
    if git("rev-parse", f"{BASE}^{{tree}}").decode().strip() != TREE:
        raise ValueError("fixed base tree mismatch")
    encoders, encoder_info = load_encoders(args.vocab_dir)
    texts, artifacts = {}, {}

    def add_source(path):
        key = "base:" + path
        if key not in texts:
            data = git("show", f"{BASE}:{path}")
            texts[key] = data.decode("utf-8")
            artifacts[key] = {"kind":"FIXED_BASE_SOURCE", "path":path, "commit":BASE, "blob":git("rev-parse", f"{BASE}:{path}").decode().strip(), "content_sha256":sha(data), "utf8_bytes":len(data), "unicode_codepoints":len(texts[key]), "effectivity":"FIXED_CANDIDATE_CONTENT_NOT_AUTOMATICALLY_EFFECTIVE"}
        return key

    def add_candidate(relative):
        key = "candidate:" + relative
        if key not in texts:
            data = (OPT / relative).read_bytes()
            texts[key] = data.decode("utf-8")
            artifacts[key] = {"kind":"NEW_LOCAL_DERIVED_ARTIFACT", "path":str((OPT / relative).relative_to(ROOT)), "content_sha256":sha(data), "utf8_bytes":len(data), "unicode_codepoints":len(texts[key]), "effectivity":"NOT_INSTALLED_NOT_EFFECTIVE"}
        return key

    def add_fixture(name, value):
        key = "fixture:" + name
        text = value if isinstance(value, str) else canonical(value)
        texts[key] = text
        artifacts[key] = {"kind":"SYNTHETIC_FIXED_STRING_NOT_MODEL_OUTPUT", "content":text, "content_sha256":sha(text.encode()), "utf8_bytes":len(text.encode()), "unicode_codepoints":len(text)}
        return key

    def measure(text):
        return {"utf8_bytes":len(text.encode("utf-8")), "unicode_codepoints":len(text), **{name:len(enc.encode(text, allowed_special=set(), disallowed_special=())) for name, enc in encoders.items()}}

    def packet(ids):
        text = SEPARATOR.join(texts[i] for i in ids)
        return {"artifact_ids":ids, "payload_sha256":sha(text.encode()), "measurements":measure(text)}, text

    component = []
    routing_key = add_candidate("ROUTING_AND_SKILLS.json")
    routing = json.loads(texts[routing_key])
    role_index_key = add_candidate("runtime_roles/index.json")
    role_index = json.loads(texts[role_index_key])
    shared_payload = add_fixture("runtime_role_shared_policy", role_index["runtime_shared_payload"])
    add_candidate("runtime_roles/render_payload.py")
    spec = importlib.util.spec_from_file_location("aiopt_local_measurement_formatter", OPT / "runtime_roles/render_payload.py")
    formatter = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(formatter)
    projected_cards = {}
    common_keys = [add_candidate("CORE_PROMPT.md"), add_candidate("LOADING_CONTRACT.md")]
    for role in ROLES:
        a, _ = packet([add_source(f"02_ORGANIZATION/roles/{role}.md")])
        stored, _ = packet([add_candidate(f"runtime_roles/{role}.json")])
        projected_cards[role] = add_fixture("rendered_card_"+role, formatter.card_payload(role, role_index))
        b, _ = packet([projected_cards[role]])
        component.append({"role":role, "a_full_role":a, "b_stored_card":stored, "b_derived_card":b, "b_standalone_card_plus_shared":packet([projected_cards[role], shared_payload])[0], "claims":"COMPONENT_TEXT_ONLY_NOT_CONTRACT_REPLACEMENT_OR_TASK_COST"})
    all_full = [add_source(f"02_ORGANIZATION/roles/{r}.md") for r in ROLES]
    all_cards = [projected_cards[r] for r in ROLES]
    component_totals = {"full_roles":packet(all_full)[0], "cards_only":packet(all_cards)[0], "cards_plus_shared_policy":packet(all_cards + [shared_payload])[0], "cards_plus_core_loading_full_index":packet(all_cards + [shared_payload] + common_keys + [routing_key])[0], "source_files_raw_sum":{"utf8_bytes":sum(artifacts[k]["utf8_bytes"] for k in all_full), "unicode_codepoints":sum(artifacts[k]["unicode_codepoints"] for k in all_full)}, "stored_cards_raw_sum":{"utf8_bytes":sum(artifacts["candidate:runtime_roles/"+r+".json"]["utf8_bytes"] for r in ROLES)}}

    # The same conservative selected-source packet is used in both arms. It is a
    # reference profile, not a claim that every worker formally needs GM startup.
    # No external current status or private source values are copied into this repo.
    common_source = [add_source(x) for x in MANDATORY + SHARED]
    memory_example = json.loads((OPT / "memory/SYNTHETIC_EXAMPLE.json").read_text())
    delta = add_fixture("original_record_delta", memory_example["incremental_record"])
    handoff = add_fixture("handoff", memory_example["handoff"])
    old_summary = add_fixture("existing_working_memory_summary", {"currently":"LOCAL_DOCUMENT_REVIEW", "completed":["read frozen authorized sources"], "incomplete":["runtime and formal Gate"], "important_decisions":["preserve 17 full contracts and existing authorizations"], "next":"original owner submits evidence indices", "related_paths":["original synthetic record only"], "actual_grok_usage":None})
    output = add_fixture("fixed_expected_output_NOT_GENERATED", {"result":"DOCUMENT_FIXTURE_ONLY", "evidence_refs":["synthetic/frozen-source-set"], "runtime":"NOT_VERIFIED", "reason":"GROK_QUOTA_EXHAUSTED", "grants_created":[], "CEO_strategic_observation":"retain existing quality and safety requirements; actual costs unknown"})
    proof = add_fixture("synthetic_visibility_scope_authority_receipt", {"simulation_only":True, "same_actor":True, "same_context":True, "mandatory_originals_completed":True, "source_content_visible":True, "source_blob_and_effectivity_unchanged":True, "same_task_role_domain_purpose_repo_ref_environment_owner":True, "grant_approval_hold_current":True, "original_record_revision_current":True, "evidence":"SYNTHETIC_REFERENCE_ONLY_NOT_GROK_PROOF"})

    scenarios = [
        {"id":"REF-01", "label":"GM original-record state lookup; zero specialist wake already required by base", "actors":["GM"], "turns":2, "skills":{}, "invalidated":False},
        {"id":"REF-02", "label":"synthetic shared-module architecture advice with independent review costs retained", "actors":["GM","ARCHITECT","QA","SECURITY"], "turns":2, "skills":{"ARCHITECT":["03_SKILLS/architecture/system_and_db_arch.md"], "QA":["03_SKILLS/qa_security/functional_rwd_qa.md"], "SECURITY":["03_SKILLS/qa_security/owasp_security_audit.md"]}, "invalidated":False},
        {"id":"REF-03", "label":"synthetic AI_GOVERNANCE Skill index change; all local reviewers counted", "actors":["GM","AI_GOVERNANCE","QA","SECURITY"], "turns":2, "skills":{"QA":["03_SKILLS/qa_security/functional_rwd_qa.md"], "SECURITY":["03_SKILLS/qa_security/owasp_security_audit.md"]}, "invalidated":False},
        {"id":"REF-04", "label":"same Blob but grant withdrawn; full authority lookup then stop affected action", "actors":["GM"], "turns":2, "skills":{}, "invalidated":True},
        {"id":"REF-05", "label":"new session or truncated context; reload originals with no warm reuse", "actors":["GM"], "turns":2, "skills":{}, "invalidated":True},
    ]
    events = []
    comparisons = []
    for scenario in scenarios:
        task = add_fixture(scenario["id"] + "_task", {"task_ref":"synthetic/"+scenario["id"], "document_only":True, "no_actual_dispatch":True, "description":scenario["label"], "unique_execution_owner":"original actor per event", "domain":"company", "runtime":"NOT_VERIFIED", "reason":"GROK_QUOTA_EXHAUSTED"})
        for arm in ["A_REFERENCE_REPLAY", "B_SELECTED_ENTRY", "B_FULL_INDEX_DELIVERY"]:
            for actor in scenario["actors"]:
                full_source = list(dict.fromkeys(common_source + [add_source(f"02_ORGANIZATION/roles/{actor}.md")] + [add_source(x) for x in scenario["skills"].get(actor, [])]))
                entry = {"role":next(x for x in routing["roles"] if x["role"]==actor), "skills":[x for x in routing["skills"] if x["path"] in scenario["skills"].get(actor,[])], "authority_rules":routing["authority_rules"], "runtime":routing["runtime"], "derivation":"deterministic local JSON selection; not observed installed host behavior"}
                selected = add_fixture("routing_entry_"+actor, entry)
                new_nav = common_keys + [projected_cards[actor], shared_payload, routing_key if arm=="B_FULL_INDEX_DELIVERY" else selected]
                retained_ids = []
                for turn in range(1, scenario["turns"]+1):
                    # Context reset is actor-local. Retained source is still counted
                    # in next visible-input proxy; reuse does not imply free billing.
                    reset = scenario["id"]=="REF-05" and turn>1
                    if reset:
                        retained_ids = []
                    must_load = turn==1 or scenario["invalidated"] or arm=="A_REFERENCE_REPLAY"
                    ids = [task]
                    if must_load:
                        ids += full_source
                    if arm!="A_REFERENCE_REPLAY" and (turn==1 or reset):
                        ids += new_nav
                    if turn>1:
                        ids += [old_summary if arm=="A_REFERENCE_REPLAY" else delta, handoff]
                        if arm!="A_REFERENCE_REPLAY":
                            ids += [proof]
                    if turn==1:
                        ids += [old_summary]
                    load_packet, _ = packet(ids)
                    visible_packet, _ = packet(retained_ids + ids)
                    out_packet, _ = packet([output])
                    event_id = f"{scenario['id']}:{arm}:{actor}:{turn}"
                    events.append({"id":event_id, "scenario_id":scenario["id"], "arm":arm, "actor":actor, "event_kind":"router" if actor=="GM" else ("independent_review" if actor in ["QA","SECURITY"] else "worker"), "turn":turn, "context_state":"SYNTHETIC_NEW_SESSION" if reset else ("SYNTHETIC_FRESH" if turn==1 else "SYNTHETIC_RETAINED"), "authority_lookup":bool(scenario["invalidated"] or turn==1), "context_proof":"FIXTURE_ONLY_NOT_HOST_EVIDENCE", "new_text_packet":load_packet, "full_visible_input_proxy":visible_packet, "fixed_expected_output_text":out_packet, "mandatory_originals_loaded_or_remain_visible":True, "actual_model_calls":0, "actual_tokens":None, "unmeasured_costs":["actual host wrapper", "actual reasoning and output", "tool provider usage", "cache pricing", "actual summary generation and reviewer calls"]})
                    retained_ids += ids + [output]
        for metric in ["utf8_bytes","unicode_codepoints",*encoders]:
            sums = {}
            for arm in ["A_REFERENCE_REPLAY","B_SELECTED_ENTRY","B_FULL_INDEX_DELIVERY"]:
                subset = [e for e in events if e["scenario_id"]==scenario["id"] and e["arm"]==arm]
                firsts = [e for e in subset if e["turn"]==1]
                sums[arm] = {"cold_first_visible_input":sum(e["full_visible_input_proxy"]["measurements"][metric] for e in firsts), "newly_loaded_text_all_events":sum(e["new_text_packet"]["measurements"][metric] for e in subset), "visible_input_proxy_all_events":sum(e["full_visible_input_proxy"]["measurements"][metric] for e in subset), "fixed_fixture_output_text_all_events":sum(e["fixed_expected_output_text"]["measurements"][metric] for e in subset)}
                sums[arm]["visible_input_plus_fixed_output_proxy"] = sums[arm]["visible_input_proxy_all_events"]+sums[arm]["fixed_fixture_output_text_all_events"]
            comparisons.append({"scenario_id":scenario["id"], "metric":metric, "scopes":sums, "packet_complete_for_actual_end_to_end":False, "known_text_reference_complete":True, "saving_claim":"NONE; synthetic reference differences only", "negative_effects_retained":True})

    # Classify build/control artifacts separately. These bytes are not claimed to
    # be one-off model tokens: generation/review calls have not been observed.
    build_components = {}
    for relative in ["CORE_PROMPT.md", "LOADING_CONTRACT.md", "ROUTING_AND_SKILLS.json", "memory/CONTRACT.md", "memory/INCREMENTAL_RECORD.schema.json", "memory/HANDOFF.schema.json"]:
        path = OPT / relative
        if path.exists():
            key = add_candidate(relative)
            build_components[relative] = packet([key])[0]
    result = {"status":"LOCAL_STATIC_PROXY_ONLY", "basis":{"repository":"xk2022/company-brain-docs", "commit":BASE, "tree":TREE}, "actual_grok_usage":None, "actual_grok_saving":None, "runtime_status":"NOT_VERIFIED", "runtime_reason":"GROK_QUOTA_EXHAUSTED", "host_capabilities":"NOT_VERIFIED_HOST_UNKNOWN", "actual_grok_calls":0, "new_cash_ntd":0, "encoder_details":encoder_info, "serialization":{"separator":SEPARATOR, "source_line_endings":"preserved", "fixtures":"compact sorted-key ensure_ascii=false JSON", "host_chat_framing":"NOT_MEASURED"}, "artifacts":artifacts, "role_components":component, "component_totals":component_totals, "build_and_control_components":build_components, "reference_scenarios":scenarios, "event_ledger":events, "reference_comparisons":comparisons, "missing_actual_end_to_end_components":["current applicable xplore operating-status", "actual original task state and current grants/approvals/hold evidence", "actual host/model/tokenizer and usage semantics", "actual runtime wrappers, outputs, retries, tools, setup generation and reviews"], "limitations":["No installed baseline observed; A_REFERENCE_REPLAY is explicitly synthetic", "All mandatory/full role source retained; no replacement profile measured", "Worker startup source profile is conservatively identical across arms, not a formal applicability ruling", "Context retention in fixture is not proof of host persistence or free cached input", "Each actor has its own retained context; no cross-role or cross-domain cache reuse", "Byte/token counters are deterministic; no fake statistical replication or savings target", "The reference source packets remain partial for true end-to-end usage", "All original FAIL/PASS/NOT_VERIFIED and U01-U07 remain unchanged"]}
    result["input_manifest_sha256"] = sha(canonical({k:v["content_sha256"] for k,v in sorted(artifacts.items())}).encode())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir/"RESULTS.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    lines = ["# 本機靜態代理文量結果", "", "不是 Grok 實測；實際用量、Runtime、工具操作為 NOT_VERIFIED / GROK_QUOTA_EXHAUSTED。固定來源930不變。", "", "A_REFERENCE_REPLAY 是明示合成的重送參考，沒有現行安裝 baseline 證據。全部適用 mandatory／完整角色原文保留；不使用替換 profile。", "", "## 17角 component（不是每任務成本）", "", "| 量測口徑 | 17完整角色 | 17精簡卡 | 卡＋共享政策 | 卡＋共享政策＋核心＋載入契約＋完整索引 |", "| --- | ---: | ---: | ---: | ---: |"]
    for metric in ["utf8_bytes","unicode_codepoints",*encoders]:
        lines.append("| "+metric+" | "+" | ".join(str(component_totals[x]["measurements"][metric]) for x in ["full_roles","cards_only","cards_plus_shared_policy","cards_plus_core_loading_full_index"])+" |")
    lines += ["", "完整原檔直接相加為 "+str(component_totals["source_files_raw_sum"]["utf8_bytes"])+" bytes／"+str(component_totals["source_files_raw_sum"]["unicode_codepoints"])+" codepoints；表中17件串接皆額外計相同16個分隔符（608 bytes/codepoints）。卡採render_payload.card_payload的確定性投影，保留來源／16欄摘要／安全nature／NOT_VERIFIED，欄位按固定JSON序列化；儲存版完整JSON另留逐卡量測。共享政策計一次；不把完整稽核index當Runtime常駐。", "", "每角色明細、精確payload SHA與完整事件在RESULTS.json。選取索引由本機程式取條目，計入送入模型的條目文字；完整索引送入版另表計入全部索引。機器解析JSON不虛構模型Token；若實際模型讀全索引須用完整索引版。", "", "## cold 已知文字包", "", "包含所有本機固定啟動／完整角色／適用Skill／共用正文。外部現況與真授權缺證，所以此表是 selected-known-text partial packet，不是完整合規Runtime用量。B可能增加成本，照實保留。", "", "| 情境 | 口徑 | A合成參考 | B選取entry | B完整索引 | B選entry−A |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for row in comparisons:
        s=row["scopes"]; a=s["A_REFERENCE_REPLAY"]["cold_first_visible_input"]; b=s["B_SELECTED_ENTRY"]["cold_first_visible_input"]; f=s["B_FULL_INDEX_DELIVERY"]["cold_first_visible_input"]
        lines.append(f"| {row['scenario_id']} | {row['metric']} | {a} | {b} | {f} | {b-a:+d} |")
    lines += ["", "## conditional same-context reference（含首次載入）", "", "每 actor 兩個合成turn；第二turn輸入代理仍完整計入前文及固定output，沒有把retained context當免費。計router／worker／QA／SECURITY、原摘要、delta、handoff及可見性收據；不明host wrapper、reasoning、實際output、重試／工具usage與建置模型calls皆null，故不報actual saving。REF-04/05為失效及重載負例，照列不剔除。", "", "| 情境 | 口徑 | A輸入＋固定output | B選entry | B完整索引 | B選entry−A |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for row in comparisons:
        s=row["scopes"]; a=s["A_REFERENCE_REPLAY"]["visible_input_plus_fixed_output_proxy"]; b=s["B_SELECTED_ENTRY"]["visible_input_plus_fixed_output_proxy"]; f=s["B_FULL_INDEX_DELIVERY"]["visible_input_plus_fixed_output_proxy"]
        lines.append(f"| {row['scenario_id']} | {row['metric']} | {a} | {b} | {f} | {b-a:+d} |")
    lines += ["", "各層不能互相加成Grok Tokens；兩encoder分開看。正差表示B更多文字，負差只表示本合成參考較少，不能外推每日／每月或真Grok節省率。setup/control文本另列RESULTS.json，不將未知的生成、驗證或覆核模型費用當0。", "", "## 再現", "", "使用metrics/README.md命令；manifest凍結輸入bytes、固定Git Blob、合成字串、packet排序／分隔、encoder套件版本及官方詞表hash。此腳本不讀網路，不呼叫模型，不重跑既有104檔驗收。", "", "input_manifest_sha256: `"+result["input_manifest_sha256"]+"`", ""]
    (args.output_dir/"RESULTS.md").write_text("\n".join(lines))
    print(json.dumps({"status":result["status"], "input_manifest_sha256":result["input_manifest_sha256"], "encoders":list(encoders), "events":len(events), "actual_grok_calls":0}, indent=2))


if __name__ == "__main__":
    main()

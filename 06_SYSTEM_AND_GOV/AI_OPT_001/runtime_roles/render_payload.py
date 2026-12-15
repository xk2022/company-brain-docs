#!/usr/bin/env python3
"""Local measurement formatter. It does not load/activate a Bot or call a model."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_index():
    return json.loads((ROOT / "index.json").read_text())


def card_payload(role, index):
    item = next(x for x in index["cards"] if x["role_id"] == role)
    raw = (ROOT / item["path"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != item["sha256"]:
        raise ValueError("Card differs from local audit manifest; stop formatting")
    card = json.loads(raw)
    if set(card["contract_briefs"]) != {str(n) for n in range(1, 17)}:
        raise ValueError("Incomplete 16-section projection")
    return {
        "role_id": role,
        "derived": True,
        "normative": False,
        "planning_only": True,
        "activation": False,
        "deployment": False,
        "projection_created_grants": [],
        "source": card["source"],
        "contract_source_status": card["contract_source_status"],
        "contract_briefs": card["contract_briefs"],
        "shared_policy": card["shared_policy"],
        "source_section_map": card["source_section_map"],
        "unverified": {
            "effective_authorization": "NOT_VERIFIED",
            "mandatory_fulltext_in_current_context": "NOT_VERIFIED",
            "actual_token_usage_runtime_and_tool_operations": "NOT_VERIFIED",
            "reason": "GROK_QUOTA_EXHAUSTED",
        },
    }


def main():
    index = read_index()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=[x["role_id"] for x in index["cards"]])
    parser.add_argument("--all", action="store_true", help="All 17 card components, shared once")
    parser.add_argument("--component", choices=["bundle", "card", "shared"], default="bundle",
                        help="card/shared alone are measurement components, not usable Runtime packets")
    args = parser.parse_args()
    if args.component != "shared" and (bool(args.role) == bool(args.all)):
        parser.error("Choose exactly one of --role or --all")
    shared = index["runtime_shared_payload"]
    if args.component == "shared":
        payload = {"measurement_only": True, "shared": shared}
    else:
        roles = [x["role_id"] for x in index["cards"]] if args.all else [args.role]
        cards = [card_payload(role, index) for role in roles]
        payload = {"measurement_only": True, "runtime_executed": False, "cards": cards}
        if args.component == "bundle":
            payload["shared"] = shared
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()

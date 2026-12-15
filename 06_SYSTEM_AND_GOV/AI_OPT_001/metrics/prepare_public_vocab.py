#!/usr/bin/env python3
"""Offline conversion of supplied public HF ByteLevel JSON to verified tiktoken BPE.

This program never fetches anything. Supply public files explicitly; do not pass
private model files. The output hash must match tiktoken's canonical expected hash.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path

SPECS = {
    "cl100k_base": (100256, "223921b76ee99bde995b7ff738513eef100fb51d18c93597a113bcffe865b2a7"),
    "o200k_base": (199998, "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"),
}


def convert(name, supplied_json, output_dir):
    limit, expected = SPECS[name]
    raw = supplied_json.read_bytes()
    model = json.loads(raw)["model"]
    if model["type"] != "BPE":
        raise ValueError("requires public BPE/ByteLevel vocabulary")
    bs = list(range(33, 127)) + list(range(161, 173)) + list(range(174, 256))
    cs = bs[:]
    n = 0
    for b in range(256):
        if b not in bs:
            bs.append(b)
            cs.append(256 + n)
            n += 1
    inverse = {chr(c): b for b, c in zip(bs, cs)}
    ranks = {rank: bytes(inverse[c] for c in token)
             for token, rank in model["vocab"].items() if rank < limit}
    if sorted(ranks) != list(range(limit)):
        raise ValueError("noncanonical rank coverage")
    encoded = b"".join(base64.b64encode(ranks[i]) + b" " + str(i).encode() + b"\n"
                       for i in sorted(ranks))
    actual = hashlib.sha256(encoded).hexdigest()
    if actual != expected:
        raise ValueError(f"canonical hash mismatch: {actual}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{name}.tiktoken"
    target.write_bytes(encoded)
    return {"encoder": name, "public_json_sha256": hashlib.sha256(raw).hexdigest(),
            "canonical_bpe_sha256": actual, "canonical_bpe_bytes": len(encoded),
            "canonical_hash_verified": True, "network_requests": 0}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("encoder", choices=SPECS)
    p.add_argument("supplied_public_json", type=Path)
    p.add_argument("output_dir", type=Path)
    args = p.parse_args()
    print(json.dumps(convert(args.encoder, args.supplied_public_json, args.output_dir), indent=2))


if __name__ == "__main__":
    main()

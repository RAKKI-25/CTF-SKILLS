#!/usr/bin/env python3
"""Static analysis of a NuInvest-style SPA bundle to enumerate the /rlp attack surface.

Drop-in companion to ctf-bugbounty-toolkit. Reads the downloaded SPA JS chunks
(investir_main.js, investir_19.js) and extracts:
  - the rlp_* route keys and their i18n translation ids
  - the productId / eletronicSignature per-resource call pattern
  - the handler signature (parameter shape)
  - the fixed-income product terms present

Usage:
  python3 scripts/analyze_rlp.py <investir_main.js> <investir_19.js> [--out <json>]

Prints a structured summary to stdout and writes the JSON to --out (default: rlp_surface.json).
"""
import json, re, sys, argparse

def load(path):
    with open(path, "r", errors="replace") as f:
        return f.read()

def main():
    p = argparse.ArgumentParser(description="Analyze SPA bundles for /rlp attack surface.")
    p.add_argument("main", help="Path to investir_main.js")
    p.add_argument("v19", help="Path to investir_19.js (or secondary chunk)")
    p.add_argument("--out", default="rlp_surface.json", help="Output JSON path")
    args = p.parse_args()

    txt = load(args.main) + "\n" + load(args.v19)

    rlp_keys = sorted(set(re.findall(r"\b(rlp[a-z]+)\b", txt)))

    # i18n key -> translation id
    route_entries = {}
    for m in re.finditer(r"(rlp[a-z]+):\"([^\"]+)\"", txt):
        k, v = m.group(1), m.group(2)
        route_entries[k] = v

    # per-resource API call context (productId + eletronicSignature)
    product_calls = []
    for m in re.finditer(r".{40}productId.{80}", txt):
        s = re.sub(r"\s+", " ", m.group(0))[:160]
        if any(x in s.lower() for x in ["rlp", "eletronic", "aderir", "cancel", "ea.d", "ea.h"]):
            product_calls.append(s)

    # handler signature (tHandler = function(e, t, n, r, o) {...})
    handler_sig = ""
    for m in re.finditer(r"([a-z_]+Handler)\s*=\s*function\([^)]{0,120}", txt):
        handler_sig = m.group(0)[:200]
        break

    # confirmed fixed-income terms
    terms = {}
    for t in ["Renda Fixa", "LCI", "LCA", "CDB", "CR"]:
        c = txt.count(t)
        if c:
            terms[t] = c

    summary = {
        "rlp_keys": rlp_keys,
        "route_entries": route_entries,
        "product_calls": product_calls[:5],
        "handler_signature": handler_sig,
        "confirmed_fixed_income_terms": terms,
        "meta": {
            "source": ["investir_main.js", "investir_19.js"],
            "method": "static grep of SPA JS bundles",
            "note": "route keys are i18n translation strings, NOT literal URLs. "
                    "Live Capture (mitmproxy) is required to see the real /rlp/* endpoints."
        }
    }

    with open(args.out, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
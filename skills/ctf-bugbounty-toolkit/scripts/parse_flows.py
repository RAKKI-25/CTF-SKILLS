#!/usr/bin/env python3
"""Parse a mitmproxy .mitm JSONL flow export and print a concise report.
Designed to be invoked from the ctf-bugbounty-toolkit INTERCEPT/MITM
section after a Live Capture session.

Usage:
  python3 scripts/parse_flows.py <flows.mitm|flows.jsonl> [--scope .nuinvest.com.br] [--mask]

Prints one line per in-scope request, with method/status/url and any
flagged signals. Intended to be the analysis companion to the
bugbounty_mitm_addon.py capture addon.
"""
import json, sys, argparse
from collections import Counter

def parse(path):
    flows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                flows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return flows

def main():
    p = argparse.ArgumentParser(description="Parse mitmproxy flow export.")
    p.add_argument("path", help="Path to flows.mitm or flows.jsonl")
    p.add_argument("--scope", default=".nuinvest.com.br",
                   help="In-scope host suffix")
    p.add_argument("--mask", action="store_true",
                   help="Mask sensitive values in output")
    args = p.parse_args()
    flows = parse(args.path)
    in_scope = [f for f in flows if args.scope in f.get("url", "")]
    print(f"Total flows: {len(flows)}, in-scope ({args.scope}): {len(in_scope)}")
    methods = Counter(f["method"] for f in in_scope)
    print("Methods:", dict(methods))
    seen = set()
    for f in in_scope:
        url = f["url"].split("?")[0].split("#")[0]
        key = (f["method"], url)
        if key in seen:
            continue
        seen.add(key)
        status = f.get("status", "")
        flag = ""
        if f["method"] in ("POST","PUT","PATCH","DELETE"):
            orig = f.get("request",{}).get("headers",{}).get("origin","")
            if not orig:
                flag = " [CSRF?]"
        print(f"{f['method']:5} {str(status):>3} {url[:100]}{flag}")

if __name__ == "__main__":
    main()

# SPA JS-bundle endpoint enumeration
# Session: NuInvest bug bounty (2026-08-31)
# Discovered by inspecting the real SPA bundles to map the hidden backend
# API surface that the SPA's route definitions imply.
#
# When a single-page app exposes named route keys and translation namespaces
# (e.g. `investir_prateleira_entrarrlp`, `investir_rlp_*`) but the backend
# API surface is not obvious from passive recon, the JS bundles are the
# ground truth: every named route maps to a backend endpoint, and every
# `Object(fn)(a.productId, ...)` call reveals a per-resource API.
#
# Commands (run from the engagement dir, with the downloaded bundle):
#
#   1. Download the SPA shell and its JS chunks:
#      curl -s https://<app>/<spa-path> -o shell.html
#      # then extract every .js src/href and fetch each chunk:
#      grep -oiE '(src|href)="[/][^"]+\.js"' shell.html | sort -u
#      curl -s "https://<app>/<chunk1>" -o chunk1.js
#
#   2. Find named route keys (the "shelf entries" the user can navigate to):
#      grep -aoE 'investir_[a-z]+' chunk.js | sort -u
#      # -> each key like `rlpaderir` implies a backend route /api/rlp/aderir
#
#   3. Find translation namespaces (reveals the feature module name):
#      grep -aoE '[a-z]+:[^}]{0,40}rlp[a-z]+' chunk.js | sort -u
#      -> `investir_rlp_*` = the Renda Fixa / LCI / LCA / CDB / CR module
#
#   4. Find per-resource API calls (productId, accountId, etc.):
#      grep -aoE 'Object\([a-z]+\)\([a-z]+\.productId[^)]+\)' chunk.js
#      -> confirms the backend receives a per-resource identifier
#
#   5. Find route-path mappings (the actual URL strings):
#      grep -aoE '"[^"]*[a-z][^"]*"' chunk.js | grep -iE 'rlp|api|invest' | sort -u
#
#   6. Find navigation/state-management calls that reveal routes:
#      grep -aoE 'navigate\([^)]+\)|push\([^)]+\)|replace\([^)]+\)' chunk.js | sort -u
#
#   7. (Proven this session) Extract rlp_* keys and i18n ids:
#      grep -aoE '\b(rlp[a-z]+)\b' investir_main.js investir_19.js | sort -u
#      grep -aoE '(rlp[a-z]+):"([^"]+)"' investir_main.js investir_19.js | sort -u
#      grep -aoE '.{40}productId.{80}' investir_main.js investir_19.js | head
#      # -> each rlp_* key implies a backend route; the productId call confirms
#         the resource identifier pattern (ea.D / ea.H).
#      # Use the bundled script: python3 scripts/analyze_rlp.py <main.js> <19.js>
#      # -> produces rlp_surface.json with keys, route_entries, product_calls,
#         handler_signature, confirmed_fixed_income_terms.
#
# Interpretation (per-step, don't skip):
#   1. Each named route key implies a matching backend endpoint — treat it
#      as a candidate API surface to enumerate (from an owned account).
#   2. Each translation namespace (e.g. `investir_rlp_*`) groups related
#      endpoints under one feature — enumerate all keys in that namespace.
#   3. Every `Object(fn)(resourceId, ...)` call means the backend accepts a
#      resource identifier — test whether the caller can access resources
#      they don't own (IDOR candidate).
#   4. Any step that is CSRF-sensitive (state-changing) and the SPA fires
#      it via a plain fetch with only a Bearer token is a CSRF candidate —
#      verify the server checks `Origin`.
#
# Example from this session (NuInvest):
#   Route keys found: rlpineriradesao, rlpdeclararciencia, rlpaderir,
#     rlpsucesso, rlpdeclararcerteza, rlpiniciacancelamento,
#     rlpcancelamento, rlpcancelamentosucesso
#   Plus the product call: Object(ea.D)(a.productId, {eletronicSignature:a.eletronicSignature})
#   Implication: backend has /api/rlp/iniciaradesao, /api/rlp/aderir,
#     /api/rlp/cancelamento, etc., each taking a productId — IDOR surface.
#   Fixed-income terms: Renda Fixa (2), LCI (31), LCA (24), CDB (40), CR (169).
#
# Pitfall: don't claim these as bugs without enumerating the real HTTP
# surface from an owned account. The keys prove the SPA has a workflow;
# the backend's actual behavior (authz, data scope) is what makes or
# breaks the finding. See confirmed_yet_not_proved-rlp.md.
#
# Live Capture (SPA actually fires the routes) — the bridge from
# static analysis to a real vuln. Static analysis tells you which
# routes the SPA CAN fire; the Live Capture tells you which it DOES
# fire (and with what parameters). This is the critical second step
# — most SPA attack surfaces stop at step 5 and never fire.
#
# Setup:
#   1. Start mitmproxy (see ctf-bugbounty-toolkit INTERCEPT/MITM
#      section; the bundled addon flags [CSRF?]/[WEAKCSP]/[TOKLEAK]).
#   2. Trust the CA: browser/OS trusts ~/.mitmproxy/mitmproxy-ca-cert.pem.
#   3. Set browser proxy to 127.0.0.1:8080, log in, navigate to the
#      SPA shelf/workflow you found in step 7 above (e.g. the RLP shelf
#      `investir_prateleira_entrarrlp`). Click through every step.
#   4. The addon logs only in-scope requests; watch the live log for
#      [CSRF?]/[WEAKCSP]/[TOKLEAK]/[HOSTINJ] flags.
#   5. After the session, parse the mitm capture with:
#      mitmproxy -r <engagement>/mitm/flows.mitm -s scripts/parse_flows.py
#      (or your own jq/python filter on the .mitm / jsonl export).
#   6. If headless Chromium is blocked by Turnstile (0 /rlp/* calls):
#      use a non-headless browser (visible window) or a Turnstile bypass.
#      NOT headless.
#
# Important caveats:
#   - Cloudflare Turnstile may block headless Chromium. If the SPA JS
#     never executes behind the proxy, the capture will have 0 /rlp/*
#     calls — confirm the JS actually fired before drawing conclusions.
#     Workaround: a non-headless browser (visible window) the user can
#     watch, or a Turnstile bypass; not headless.
#   - Route keys are i18n translation strings (e.g. `rlpaderir` ->
#     `investir_rlp_autenticacao_aderir`), NOT literal URLs. The
#     `/api/rlp/aderir` path is built dynamically by the router.
#     Static analysis never exposes the real URL — Live Capture is
#     the only way to see it.
#   - `navigate`/`push`/`replace` calls are often inside React Router
#     config, not directly grep-able with simple patterns. Pair grep
#     with a JS AST parser (e.g. `jsparser`) if simple grep misses them.
#
# Related skills / tools:
#   - ctf-bugbounty-toolkit WEB section (grep, rg, ffuf)
#   - ctf-bugbounty-toolkit INTERCEPT / MITM section (mitmproxy to observe
#     which of these routes the browser actually fires)
#   - ctf-bugbounty-toolkit CONFIRMED-YET-NOT-PROVED discipline
#   - ctf-bugbounty-toolkit scripts/analyze_rlp.py — automate step 7

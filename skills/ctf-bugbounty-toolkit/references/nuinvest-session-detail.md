# NuInvest bug bounty — session detail (2026-08-31)
# Session-specific facts discovered while working the engagement.
# Not a standalone skill — companion to ctf-bugbounty-toolkit.
#
# Target: *.nuinvest.com.br (Nubank Brasil / Bugcrowd)
# In-scope findings: F-01..F-06 (see confirmed_findings.md)

## Engagement facts
- Dual CDN observed throughout: Cloudflare edge -> CloudFront/AWS S3 origin
  (headers: x-cache: Hit from cloudfront; x-amz-*; via: 1.1 ...cloudfront.net)
- crt.sh CT enumeration returned HTTP 502 at test time — no CT subdomain
  list generated; do NOT claim the surface is fully enumerated.
- The /investir SPA uses Cloudflare Turnstile (visible on /autenticacao)
  which blocks headless Chromium — SPA JS never fires behind the proxy.
  Mitigation: non-headless browser (visible window) or Turnstile bypass.

## F-04 evidence (weak CSP + localStorage token)
- CSP: `frame-ancestors nuinvest.com.br *.nuinvest.com.br nubank.com.br *.nubank.com.br` only
  — no script-src/default-src/object-src/base-uri.
- `investir_main.js` + `investir_19.js`:
  - `localStorage.getItem("access_token")`
  - axios interceptor auto-attaches `Authorization: Bearer <token>`
  - `addEventListener("message", ...)` x2 — ZERO `event.origin` checks
- `grep -aoE "event.origin" investir_main.js investir_19.js` returned 0 matches.

## F-06 /rlp surface (confirmed attack surface, NOT proved)
- Route namespace: `investir_rlp_*` under `investir_rlp_*` i18n.
- Route keys: rlpiniciaradesao, rlpdeclararciencia, rlpdeclararcerteza,
  rlpaderir, rlpsucesso, rlpiniciarcancelamento, rlpcancelamento,
  rlpcancelamentosucesso.
- Product call: `Object(ea.D)(a.productId, {eletronicSignature:a.eletronicSignature})`
  (adhere) and `Object(ea.H)(a.productId, {eletronicSignature:a.eletronicSignature})`
  (cancel).
- Fixed-income terms in bundle: Renda Fixa (2), LCI (31), LCA (24), CDB (40), CR (169).
- See references/spa-endpoint-enumeration.md §Live Capture for the probe pattern.

## HERMES-RESEARCH-PROXY correlation id
- Used as X-Correlation-Id on all MITM-related curl requests in this session
  so evidence captures can be tied back to this specific engagement run.

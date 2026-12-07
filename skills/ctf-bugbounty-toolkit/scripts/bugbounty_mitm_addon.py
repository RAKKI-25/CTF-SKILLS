"""
Reusable scope-limited MITM capture addon for authorized bug-bounty work.
Drop-in for `mitmdump -s this_file.py -p 8080 -w flows.mitm`.

SAFETY / SCOPE:
- Only hosts whose name ends with SCOPE_SUFFIX are logged in detail. Everything
  else is passed through and NOT inspected (stops you accidentally capturing
  out-of-scope / third-party traffic).
- Credential values (Authorization, Cookie, CSRF tokens, Set-Cookie) are MASKED
  in the live log. The raw .mitm file still contains them for the researcher to
  inspect locally — store it safely, it is sensitive.
- No modification of requests/responses is performed here. This is capture +
  signal only. To test (CSRF/param tampering) replay/edit flows with a SEPARATE
  script against YOUR OWN account only.

Flags printed live:
  [CSRF?]   state-changing request with no Origin header (CSRF surface)
  [WEAKCSP] response CSP lacks script-src/default-src (script execution free)
  [TOKLEAK] a Bearer token sent to an out-of-scope host
  [HOSTINJ] Host header != actual TLS host
"""
SCOPE_SUFFIX = ".nuinvest.com.br"  # <-- change per engagement
SENSITIVE = ("authorization", "cookie", "x-csrftoken", "x-xsrf-token", "set-cookie")

def _mask(name: str, value: str) -> str:
    if name.lower() in SENSITIVE:
        v = value.strip()
        return f"{v[:8]}...<masked:{len(v)}b>"
    return value

def _hdrs(h):
    return {k: _mask(k, v) for k, v in h.items()}

def in_scope(host: str) -> bool:
    return host.lower().endswith(SCOPE_SUFFIX)

def request(flow):
    host = flow.request.host
    if not in_scope(host):
        return
    m, url = flow.request.method, flow.request.url
    if m in ("POST", "PUT", "PATCH", "DELETE") and "origin" not in flow.request.headers:
        flow.log.warn(f"[CSRF?] {m} {url} (no Origin header)")
    host_hdr = flow.request.headers.get("host", "")
    if host_hdr and host_hdr.split(":")[0].lower() != host.lower():
        flow.log.warn(f"[HOSTINJ] Host:{host_hdr} vs {host} on {m} {url}")
    auth = flow.request.headers.get("authorization", "")
    if auth.lower().startswith("bearer ") and not in_scope(host):
        flow.log.error(f"[TOKLEAK] Bearer sent to out-of-scope {host}")
    flow.log.info(f"REQ  {m} {url}")
    for k, v in _hdrs(flow.request.headers).items():
        flow.log.info(f"      {k}: {v}")
    ct = flow.request.headers.get("content-type", "")
    if any(x in ct for x in ("json", "form", "xml")):
        b = flow.request.content or b""
        try:
            flow.log.info(f"      BODY: {b[:500].decode('utf-8','replace')}")
        except Exception:
            pass

def response(flow):
    host = flow.request.host
    if not in_scope(host):
        return
    flow.log.info(f"RES  {flow.response.status_code} {flow.request.method} {flow.request.url}")
    for k, v in _hdrs(flow.response.headers).items():
        flow.log.info(f"      {k}: {v}")
    csp = flow.response.headers.get("content-security-policy", "")
    if csp and "script-src" not in csp and "default-src" not in csp:
        flow.log.warn(f"[WEAKCSP] {flow.request.url} no script/default-src: {csp[:80]}")

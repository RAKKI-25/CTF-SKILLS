# Google Dorking Bible & Exposed Data Queries

> Adapted from `rawfilejson/awesome-osint-arsenal` (MIT License). Use strictly for passive open-source intelligence, attack-surface auditing of authorized targets, and CTF investigations. Do not access, download, or exploit unauthorized sensitive systems discovered via search engines.

---

## Core Search Operators

| Operator | Purpose | Example |
|---|---|---|
| `site:` | Restrict results to a domain or TLD | `site:example.com admin` |
| `inurl:` | Match terms in the URL path | `inurl:admin login` |
| `intitle:` | Match terms in the HTML title | `intitle:"index of" passwords` |
| `intext:` | Match terms in page body | `intext:"username" "password"` |
| `allintext:` | Require all terms in page body | `allintext:username password email` |
| `filetype:` | Filter by indexed file extension | `filetype:pdf "confidential"` |
| `ext:` | Alternate extension filter | `ext:sql "dump"` |
| `cache:` | View search engine cached snapshot | `cache:example.com` |

---

## High-Value OSINT & Attack-Surface Dorks

| Investigation Goal | Query Template |
|---|---|
| Directory listings | `site:target.com intitle:"index of"` |
| Exposed SQL schemas/dumps | `site:target.com filetype:sql "CREATE TABLE" "INSERT INTO"` |
| Exposed config files | `site:target.com (ext:conf OR ext:cnf OR ext:yaml) "password"` |
| Exposed environment files | `site:target.com intitle:"index of" ".env"` |
| Exposed `.git` directories | `site:target.com intitle:"index of" ".git"` |
| Open FTP indexes | `site:target.com intitle:"index of" inurl:ftp` |
| Public PDFs / metadata targets | `site:target.com filetype:pdf` |
| Exposed PHP diagnostics | `site:target.com ext:php intitle:phpinfo` |
| Exposed application logs | `site:target.com filetype:log ("password" OR "username" OR "error")` |

---

## Exposed Credential & Secret Audit Dorks (Authorized Scope Only)

Use these patterns during authorized defensive audits or CTFs to verify whether secrets have leaked into public search indexes:

| Exposure Pattern | Query Template |
|---|---|
| Public spreadsheets with emails | `site:target.com allintext:"@target.com" filetype:xlsx` |
| Exposed CSV exports | `site:target.com filetype:csv "email"` |
| Pastebin mentions | `site:pastebin.com "target.com"` |
| Exposed `.env` secret keys | `site:target.com filetype:env ("DB_PASSWORD" OR "API_KEY" OR "SECRET")` |
| Exposed `.htpasswd` | `site:target.com filetype:htpasswd htpasswd` |
| Exposed Jenkins dashboards | `site:target.com intitle:"Dashboard [Jenkins]" inurl:"/login"` |
| Public GitHub secret patterns | `site:github.com "target.com" ("API_KEY" OR "api_secret") filetype:env` |
| AWS key prefix patterns | `site:target.com filetype:pem ("AKIA" OR "ASIA")` |

---

## Dork Databases & Automation Tools

| Tool | Type | Reference |
|---|---|---|
| Google Hacking Database (GHDB) | Curated dork catalog | https://www.exploit-db.com/google-hacking-database |
| DorkSearch | Web dork builder | https://dorksearch.com/ |
| Pagodo | Automated GHDB scanner (CLI) | `https://github.com/opsdisk/pagodo` |
| GooFuzz | Google dorking fuzz/enumeration (CLI) | `https://github.com/m3n0sd0n4ld/GooFuzz` |
| uncover | Multi-engine query CLI (Shodan, Censys, FOFA) | `go install github.com/projectdiscovery/uncover/cmd/uncover@latest` |

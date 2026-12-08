---
name: osint-agent-skills
description: Comprehensive OSINT investigation frameworks, methodology playbooks, CLI and API tool registries, and intelligence report templates.
---

# OSINT Agent Skills & Playbook Framework

A complete structured framework for Open Source Intelligence (OSINT) investigations, automated reconnaissance, evidence logging, and intelligence report synthesis.

## Quick Reference & Components

- **Techniques Catalog** (`./knowledge/techniques/`):
  - `dns-recon.md`: DNS enumeration, record auditing, mail server discovery.
  - `certificate-transparency.md`: crt.sh and CT log analysis for subdomains and domain associations.
  - `username-enumeration.md`: Multi-platform handle discovery and persona correlation.
  - `email-pivoting.md`: Breach correlation, PGP keys, deliverability, and identity linking.
  - `shodan-techniques.md`: Host scanning, banners, exposed services, and SSL cert queries.
  - `wayback-investigation.md`: Web archive mining, diffs, exposed endpoints, and historical leaks.
  - `google-dorks.md`: Advanced search operators for document harvesting, filetypes, and logins.
  - `reverse-image-search.md`: Image pivoting, EXIF forensics, and visual attribution.
  - `facial-recognition.md`: Facial matching guidelines and verification standards.
  - `metadata-extraction.md`: Document analysis (PDF, DOCX, EXIF) for author and software leakage.
  - `graph-generation.md`: Visual relationship graphing with DOT and Mermaid.
  - `awesome-osint-arsenal.md`: Category index and highlights for the 725-tool Awesome OSINT Arsenal (`rawfilejson/awesome-osint-arsenal`, MIT).
  - `dorking-bible.md`: Google Dorking operators, exposed-data audit queries, and dorking CLI references.

- **Investigation Templates** (`./templates/`):
  - `reports/domain-profile.md`: Domain intelligence dossier.
  - `reports/person-profile.md`: Individual/person profile report.
  - `reports/threat-actor-profile.md`: Threat actor dossier and infrastructure mapping.
  - `reports/intelligence-report.md`: Formal intelligence synthesis report.
  - `reports/timeline.md`: Chronological sequence of events.
  - `evidence/chain-of-custody.md`: Cryptographic and procedural evidence log.
  - `investigation-plan/plan-template.md`: Structured investigation scoping.

- **Tool & API Catalogs** (`./tools/` & `./scripts/`):
  - `free-tools.yaml`: Registry of free and keyless OSINT web APIs.
  - `apis.yaml`: Commercial and premium OSINT APIs (Shodan, VirusTotal, Censys, SecurityTrails).
  - `cli-tools.yaml`: Command-line tools (Sherlock, Maigret, Holehe, theHarvester, etc.).
  - `mcp-tools.json`: Catalog of MCP tool schemas for LLM agents.
  - `awesome-osint-arsenal.json`: Extended 725-tool OSINT, DFIR, Geolocation, Corporate, and Threat Intel catalog (`python scripts/search-arsenal.py -q <term>`).

- **Ethics & OPSEC** (`./ethics/`):
  - `agent-opsec.md`: Safe queries, rate limits, proxying, and leaving zero footprint.
  - `anti-hallucination.md`: Verification protocols to prevent speculative claims.
  - `legal-frameworks.md`: Compliance with privacy laws, CFAA, and terms of service.

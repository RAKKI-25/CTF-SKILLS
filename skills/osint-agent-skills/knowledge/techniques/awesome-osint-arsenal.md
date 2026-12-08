# Awesome OSINT Arsenal Catalog Guide

> Integrated from [rawfilejson/awesome-osint-arsenal](https://github.com/rawfilejson/awesome-osint-arsenal) (MIT License, Copyright (c) 2026 rawfilejson).
> Contains **725** curated OSINT, DFIR, Threat Intelligence, Geolocation, Corporate, Privacy, and Authorized Recon tools across **26** categories.
> *(27 non-OSINT phishing-kit, RAT, C2 implant, and DoS entries from the upstream repo were excluded to align with `ethics/code-of-conduct.md`.)*

## Querying the Catalog

Do not load the full JSON file into context manually. Use `scripts/search-arsenal.py`:

```bash
python scripts/search-arsenal.py --list-categories
python scripts/search-arsenal.py --category geolocation --limit 30
python scripts/search-arsenal.py --query telegram --method git
python scripts/search-arsenal.py --query "reverse whois" --json
```

## Category Index

| Category | Count | Highlights |
|---|---:|---|
| `blue-team-defensive` | 24 | Atomic Red Team, MITRE CALDERA, Chainsaw, Cortex (TheHive), Elastic Stack (ELK), Falco |
| `bug-bounty` | 12 | Public Bug Bounty Programs (chaos), Bugbase, Bugcrowd, Disclose.io, HackerOne, HackTrophy |
| `company-business` | 13 | Aleph (OCCRP), BinCheck, Blockchain.com, Companies House (UK), Crunchbase, Etherscan |
| `crypto-blockchain` | 18 | Arkham Intelligence, Bitquery, Blockchain.com Explorer, Blockchair, Breadcrumbs, BscScan |
| `dark-web` | 15 | Ahmia, Aleph Open Search, Dark.fail, DarkScrape, DarkSearch, DuckDuckGo Onion |
| `data-breach` | 37 | BreachDirectory, BreachForums Status, CeWL, CheckLeaked, CredenShow, Crunch |
| `digital-forensics` | 16 | Binary Ninja, Cutter, Dissect, Eric Zimmerman's Tools, FTK Imager, Ghidra |
| `document-metadata` | 24 | Archive.today, Autopsy, Binwalk, Bulk Extractor, CachedView, CyberChef |
| `domain-ip-network` | 111 | AbuseIPDB, Aircrack-ng, altdns, Amass, anew, Aquatone |
| `email-phone` | 34 | CallerIDTest, Email-Checker, EmailAnalyzer, EmailHeader-Analyzer, EmailRep, EmailRep.io |
| `frameworks` | 12 | FinalRecon, Hackingtool, Harpoon, Maltego, Mitaka, Oblivion |
| `geolocation` | 26 | Canary Tokens, F4map, FIRMS, Geocreepy, GeoGuessr, GeoHints |
| `hardware-hacking` | 16 | Alfa Network Adapters, Attify Badge, Bus Pirate, Firmadyne, firmwalker, flashrom |
| `image-facial` | 37 | AI or Not, Aletheia (image forensics), BeenVerified, DeepFace, Depix, ExifTool |
| `iot-devices` | 16 | Apktool, BinaryEdge, Frida, GreyNoise CLI, GreyNoise Visualizer, Hunter.how |
| `learning-resources` | 20 | 0xdf hacks stuff, awesome-hacking-resources, awesome-incident-response, awesome-malware-analysis, awesome-pentest, BTFM: Blue Team Field Manual |
| `malware-threat-intel` | 31 | abuse.ch Hunting, AlienVault OTX, ANY.RUN, APT Groups and Operations, BrightCloud URL/IP Lookup, Cisco Talos Intelligence |
| `misc` | 22 | ChatGPT, Claude, DeepSeek, Disboard, Discord History Tracker, DiscordBee |
| `people-identity` | 26 | Apollo.io, BackgroundChecks.com, Black Book Online, Castrick, Clearbit Connect, Clustrmaps |
| `red-team-offensive` | 26 | AD Attack & Defense, Arjun, BloodHound, BloodHound CE, Certipy, CrackMapExec |
| `search-dorking` | 29 | Baidu, Brave Search, BrightCloud Threat Intelligence, Censys CLI, Commander Search, dork-cli |
| `threat-intel-platforms` | 14 | Anomali ThreatStream, CrowdStrike Falcon Intelligence, Digital Shadows SearchLight, EclecticIQ Intelligence Center, Flashpoint, Intel471 |
| `training-ctf` | 21 | BugBountyHunter, CTFtime, Cybrary, DVWA, Hacker101, Hack The Box |
| `username-social` | 82 | Arctic Shift, Blackbird, BrandWatch, CheckUser, CheckUserNames, Telemetr |
| `vehicle-aviation-maritime` | 18 | ADS-B Exchange, AutoCheck, Court Listener, FAXVIN, FlightAware, FlightRadar24 |
| `vpn-privacy` | 25 | Algo VPN, Anonsurf, BleachBit, Brave Browser, CalyxVPN, IVPN |

## High-Value Category Highlights

### Username & Social Media OSINT (`username-social`, 82 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Arctic Shift | Tool for accessing large dumps of Reddit data via API/web | `git` | `git clone https://github.com/ArthurHeitmann/arctic_shift.git` (https://github.com/ArthurHeitmann/arctic_shift) |
| Blackbird | Fast username search tool across 600+ websites | `pip` | `pip install blackbird-osint` |
| BrandWatch | Social listening platform | `manual` | 💰 Paid |
| CheckUser | Search username across multiple social networks | `web` | https://checkuser.vercel.app |
| CheckUserNames | Check username across multiple platforms | `manual` | CheckUserNames |
| Telemetr | Telegram channel/group analytics | `web` | https://telemetr.io |
| Digital Footprint Check | Free username check on hundreds of sites | `web` | https://www.digitalfootprintcheck.com/free-checker.html |
| DiscordHistory | Search public Discord servers and messages | `web` | https://disboard.org |
| Discord Lookup | Look up Discord user info via ID | `web` | https://discordlookup.com |
| ExportData | Historical tweet, follower, and trend export tool | `web` | https://www.exportdata.io |
| Foller.me | Twitter analytics — bio, languages, hashtags, mentions | `web` | https://foller.me |
| github_monitor | Real-time tracking of GitHub user activity and repo changes | `git` | `git clone https://github.com/misiektoja/github_monitor.git` (https://github.com/misiektoja/github_monitor) |
| Gitrecon | GitHub OSINT reconnaissance | `pip` | `pip install gitrecon` |
| Google Alerts | Free web monitoring | `manual` | ✅ Free |
| GoSearch | Fast username search tool in Go | `go` | `go install github.com/ibnaleem/gosearch@latest` |
| *+67 more* | Run `python scripts/search-arsenal.py -c username-social -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Email & Phone Intelligence (`email-phone`, 34 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| CallerIDTest | Reverse phone lookup | `web` | https://calleridtest.com/ |
| Email-Checker | Email validation tool | `web` | https://email-checker.net/ |
| EmailAnalyzer | Analyze suspicious .eml files | `git` | `git clone https://github.com/keraattin/EmailAnalyzer` (https://github.com/keraattin/EmailAnalyzer) |
| EmailHeader-Analyzer | CLI email header parser + OSINT | `git` | `git clone https://github.com/Giritharram/EmailHeader-Analyzer-CLI-Python` (https://github.com/Giritharram/EmailHeader-Analyzer-CLI-Python) |
| EmailRep | Email address reputation and risk scoring | `manual` | EmailRep |
| EmailRep.io | Free email reputation API by Sublime Security | `web` | https://emailrep.io |
| Epieos | Get info linked to any email address | `manual` | Epieos |
| GetContact | See how number is saved by others | `web` | https://getcontact.com/ |
| GetNotify | Email open tracking + geolocation | `web` | https://getnotify.com/ |
| GHunt | Investigate Google emails and documents | `pip` | `pip3 install ghunt` |
| h8mail | Email OSINT & breach hunting | `pip` | `pip install h8mail` |
| Hlr-Lookups | HLR phone number lookup | `web` | https://www.hlr-lookups.com/ |
| Hunter.io | Find professional email addresses by domain | `manual` | Hunter.io |
| Ignorant | Check phone registrations on sites | `pip` | `pip install ignorant` |
| Infoga | Email OSINT gathering | `git` | `git clone https://github.com/m4ll0k/Infoga` (https://github.com/m4ll0k/Infoga) |
| *+19 more* | Run `python scripts/search-arsenal.py -c email-phone -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Domain, IP & Network Recon (`domain-ip-network`, 111 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| AbuseIPDB | IP address reputation database | `manual` | AbuseIPDB |
| Aircrack-ng | Wi-Fi security auditing suite | `apt` | `apt install aircrack-ng` |
| altdns | Generates permutations, alterations and mutations of subdomains | `pip` | `pip3 install py-altdns` (https://github.com/infosec-au/altdns) |
| Amass | In-depth DNS enumeration and network mapping | `go` | `go install github.com/owasp-amass/amass/v4/...@master` |
| anew | Append lines from stdin to a file only if not already there | `go` | `go install github.com/tomnomnom/anew@latest` (https://github.com/tomnomnom/anew) |
| Aquatone | Visual inspection of websites across hosts (HTTP screenshots, attack-surface flyovers) | `go` | `go install github.com/michenriksen/aquatone@latest` (https://github.com/michenriksen/aquatone) |
| ARIN WHOIS | IP registration database | `web` | https://whois.arin.net/ |
| assetfinder | Find domains and subdomains related to a given domain | `go` | `go install github.com/tomnomnom/assetfinder@latest` (https://github.com/tomnomnom/assetfinder) |
| AutoRecon | Multi-threaded network reconnaissance and enumeration framework | `pip` | `pip3 install git+https://github.com/Tib3rius/AutoRecon.git` (https://github.com/Tib3rius/AutoRecon) |
| Axiom | Dynamic infra framework for parallel cloud-based recon | `git` | `git clone https://github.com/pry0cc/axiom.git` (https://github.com/pry0cc/axiom) |
| BBOT | Recursive internet scanner for attack surface | `pip` | `pip3 install bbot` |
| Bettercap | MITM framework (ARP, DNS, HTTP) | `apt` | `apt install bettercap` |
| BeVigil | Search subdomains, URLs, parameters from mobile applications | `web` | https://bevigil.com/search |
| BGP Toolkit | BGP/ASN/IP intelligence | `web` | https://bgp.he.net/ |
| BGP.tools | Modern BGP toolkit for network reconnaissance | `web` | https://bgp.tools |
| *+96 more* | Run `python scripts/search-arsenal.py -c domain-ip-network -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Geolocation, Maps & Imagery (`geolocation`, 26 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Canary Tokens | Tracking tokens (URL, email, DNS, files) | `web` | https://canarytokens.org/ |
| F4map | 3D interactive world map | `manual` | F4map |
| FIRMS | NASA fire/thermal hotspots | `manual` | FIRMS |
| Geocreepy | Geolocation aggregator — pulls geotagged posts across networks | `web` | http://www.geocreepy.com |
| GeoGuessr | Geolocation training game | `web` | https://geoguessr.com/ |
| GeoHints | Browser-based satellite/streetview geolocation training & investigation | `web` | https://geohints.com |
| GeoSpy | AI-powered image geolocation | `manual` | GeoSpy |
| GeoSpy Pro | Premium AI image geolocation by Graylark | `web` | https://geospy.ai/pro |
| Google Earth Pro | Advanced satellite imagery | `manual` | Google Earth Pro |
| Grabify | IP grabber & URL shortener | `web` | https://grabify.link/ |
| IP-API | IP geolocation API | `web` | http://ip-api.com/ |
| IPLogger | IP logging URL shortener | `web` | https://iplogger.org/ |
| KartaView | Street-level imagery (OpenStreetCam) | `manual` | KartaView |
| Mapillary | Street-level imagery | `manual` | Mapillary |
| Maxar | Commercial satellite imagery | `web` | https://maxar.com/ |
| *+11 more* | Run `python scripts/search-arsenal.py -c geolocation -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Image Forensics & Facial/Media Verification (`image-facial`, 37 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| AI or Not | Detect AI-generated images | `web` | https://aiornot.com/ |
| Aletheia (image forensics) | Detect manipulated/AI-generated images | `web` | https://www.aletheia.ai |
| BeenVerified | People search & background check | `manual` | BeenVerified |
| DeepFace | AI face analysis (age, gender, emotion) | `pip` | `pip install deepface` |
| Depix | Recover pixelated text from screenshots | `git` | `git clone https://github.com/beurtschipper/Depix` (https://github.com/beurtschipper/Depix) |
| ExifTool | Complete metadata extraction from images/docs | `apt` | `apt install libimage-exiftool-perl` |
| FaceCheck.ID | Face recognition search engine | `manual` | FaceCheck.ID |
| facerecognition | Python face recognition library | `pip` | `pip install face_recognition` |
| FaceSeek | AI-powered reverse face search | `manual` | FaceSeek |
| Fake Image Detector | AI-based fake image detection | `web` | https://www.fakeimagedetector.com/ |
| FastPeopleSearch | Free people finder | `manual` | FastPeopleSearch |
| Flickr | Photo-sharing — geosearch + license + camera EXIF intact | `web` | https://www.flickr.com |
| FOCA | Metadata extraction from documents | `git` | `git clone https://github.com/ElevenPaths/FOCA` (https://github.com/ElevenPaths/FOCA) |
| Forensically | Online image forensics suite | `manual` | Forensically |
| Forensically Beta | Online image forensics — clone detection, level sweep | `web` | https://29a.ch/photo-forensics |
| *+22 more* | Run `python scripts/search-arsenal.py -c image-facial -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Corporate, Financial & Public Records (`company-business`, 13 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Aleph (OCCRP) | Global corporate & public records | `manual` | Aleph (OCCRP) |
| BinCheck | Bank card BIN lookup | `web` | https://bincheck.io/ |
| Blockchain.com | Bitcoin explorer | `web` | https://blockchain.com/explorer |
| Companies House (UK) | UK company register | `manual` | Companies House (UK) |
| Crunchbase | Company/startup database | `manual` | Crunchbase |
| Etherscan | Ethereum blockchain explorer | `manual` | Etherscan |
| ICIJ Offshore Leaks | Panama/Pandora/Paradise Papers | `manual` | ICIJ Offshore Leaks |
| LEI Search | Legal Entity Identifier lookup | `web` | https://search.gleif.org/ |
| OpenCorporates | Global corporate database | `manual` | OpenCorporates |
| opencorporates-cli | Command-line client for OpenCorporates API | `pip` | `pip3 install opencorporates` (https://github.com/octohedron/opencorporates) |
| OpenSanctions | Consolidated database of sanctioned entities across 200+ sources | `web` | https://opensanctions.org |
| Orbit | Bitcoin address investigator | `git` | `git clone https://github.com/s0md3v/Orbit` (https://github.com/s0md3v/Orbit) |
| SEC EDGAR | US company filings | `manual` | SEC EDGAR |

### Vehicle, Aviation, Maritime & Court Records (`vehicle-aviation-maritime`, 18 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| ADS-B Exchange | Unfiltered flight tracking data | `manual` | ADS-B Exchange |
| AutoCheck | Vehicle history reports | `web` | https://autocheck.com/ |
| Court Listener | Free US court opinion search | `web` | https://courtlistener.com/ |
| FAXVIN | Free VIN decoder and vehicle history | `manual` | FAXVIN |
| FlightAware | Flight tracking and data platform | `manual` | FlightAware |
| FlightRadar24 | Real-time flight tracking | `manual` | FlightRadar24 |
| FOIA.gov | Freedom of Information Act portal | `web` | https://foia.gov/ |
| MarineTraffic | Real-time ship tracking | `manual` | MarineTraffic |
| NICB VINCheck | Stolen vehicle check | `web` | https://www.nicb.org/vincheck |
| OpenRailwayMap | Worldwide rail network map — rolling stock, infrastructure, signals | `web` | https://www.openrailwaymap.org |
| PACER | US federal court records | `web` | https://pacer.uscourts.gov/ |
| Public Transport Maps | 20+ online public transport maps by country | `web` | https://cipher387.github.io/public_transport_maps/ |
| Transit Visualisation Client | Real-time public transport across 700+ cities | `web` | https://tracker.geops.ch |
| Vehicle Number Search Toolbox | Search 14 country license plates from one page | `web` | https://cipher387.github.io/venicle_number_search_toolbox/ |
| VesselFinder | Free AIS vessel tracking | `manual` | VesselFinder |
| *+3 more* | Run `python scripts/search-arsenal.py -c vehicle-aviation-maritime -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Cryptocurrency & Blockchain Tracing (`crypto-blockchain`, 18 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Arkham Intelligence | On-chain intel — labels, entities, historical flows | `web` | https://www.arkhamintelligence.com |
| Bitquery | Blockchain data APIs for on-chain investigation | `web` | https://bitquery.io |
| Blockchain.com Explorer | Bitcoin blockchain explorer | `manual` | Blockchain.com Explorer |
| Blockchair | Universal blockchain explorer & search | `manual` | Blockchair |
| Breadcrumbs | Free crypto investigation platform — visualize transaction flows | `web` | https://breadcrumbs.app |
| BscScan | Binance Smart Chain explorer — same UX as Etherscan | `web` | https://bscscan.com |
| Chainabuse | Public crypto-scam reporting database | `web` | https://www.chainabuse.com |
| Chainalysis | Blockchain analytics & investigation | `manual` | Chainalysis |
| Chainalysis Reactor | Premium blockchain investigation platform | `web` | https://www.chainalysis.com/product/reactor/ |
| Dune Analytics | SQL queries over indexed blockchain data | `web` | https://dune.com |
| Elliptic | Crypto financial-crime detection and investigation | `web` | https://www.elliptic.co |
| etherscan-py | Python wrapper for Etherscan API | `pip` | `pip3 install etherscan-python` (https://github.com/pcko1/etherscan-python) |
| MetaSleuth | Free + paid crypto transaction tracing tool | `web` | https://metasleuth.io |
| OXT (OpenXt) | Bitcoin transaction graph explorer with clustering | `web` | https://oxt.me |
| OXT.me | Bitcoin transaction graph analysis | `manual` | OXT.me |
| *+3 more* | Run `python scripts/search-arsenal.py -c crypto-blockchain -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Document, Archive & Metadata Forensics (`document-metadata`, 24 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Archive.today | Web archive — saves snapshots even when robots.txt blocks Wayback | `web` | https://archive.ph |
| Autopsy | Full digital forensics platform | `apt` | `apt install autopsy` |
| Binwalk | Firmware analysis & extraction | `apt` | `apt install binwalk` |
| Bulk Extractor | Extract features from disk images | `apt` | `apt install bulk-extractor` |
| CachedView | View Google/Bing/Yandex cached versions of any page | `web` | https://cachedview.com |
| CyberChef | Data analysis swiss army knife | `manual` | CyberChef |
| DocumentCloud | Platform for analyzing, annotating, publishing documents | `web` | https://www.documentcloud.org |
| Epstein Exposed | Searchable database of 2M+ DOJ Epstein case docs and network graphs | `web` | https://epsteinexposed.com |
| Foremost | File carving (recover deleted files) | `apt` | `apt install foremost` |
| Get-Metadata.com | Online EXIF extractor — handles .DOCX/.PDF too | `web` | https://www.get-metadata.com |
| git-hound | Find sensitive data exposed via GitHub code search | `go` | `go install github.com/tillson/git-hound@latest` (https://github.com/tillson/git-hound) |
| gitleaks | Detect secrets, credentials, and API keys in git repos | `go` | `go install github.com/gitleaks/gitleaks/v8@latest` (https://github.com/gitleaks/gitleaks) |
| Memento Time Travel | Federated search across multiple web archives | `web` | https://timetravel.mementoweb.org |
| Metadata2Go | Free online metadata extractor for any file | `web` | https://www.metadata2go.com |
| Metagoofil | Document metadata harvester from public docs | `pip` | `pip install metagoofil` |
| *+9 more* | Run `python scripts/search-arsenal.py -c document-metadata -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Search Engines & Dorking Tools (`search-dorking`, 29 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Baidu | Major Chinese search engine — essential for China-focused OSINT | `web` | https://www.baidu.com |
| Brave Search | Independent, transparent, ad-free search engine | `web` | https://search.brave.com |
| BrightCloud Threat Intelligence | URL/IP/threat reputation database | `web` | https://brightcloud.com |
| Censys CLI | Official Python wrapper and CLI for Censys | `pip` | `pip3 install censys` (https://github.com/censys/censys-python) |
| Commander Search | Boolean search builder for OSINT investigators | `web` | https://www.commandersearch.com |
| dork-cli | Run Google dorks from the command line | `git` | `git clone https://github.com/jgor/dork-cli.git` (https://github.com/jgor/dork-cli) |
| DorkGenius | AI-powered search query generator for Google, Bing, DuckDuckGo | `web` | https://dorkgenius.com |
| DorkGPT | Generate Google Dorks with AI | `manual` | DorkGPT |
| DorkSearch | Google dork search engine | `manual` | DorkSearch |
| Dorky | Online dork builder for Google/Bing/DuckDuckGo | `web` | https://dorky.io |
| Google Hacking Database (GHDB) | Index of dorks for finding publicly exposed info | `web` | https://www.exploit-db.com/google-hacking-database |
| GooFuzz | Google dorking fuzzer | `git` | `git clone https://github.com/m3n0sd0n4ld/GooFuzz` (https://github.com/m3n0sd0n4ld/GooFuzz) |
| Google Hacking DB | Exploit-DB Google dork database | `manual` | Google Hacking DB |
| Google Guide Advanced Operators | Reference for Google search operators | `web` | http://www.googleguide.com/advanced_operators_reference.html |
| Grep.app | Search code across all public GitHub repos | `manual` | Grep.app |
| *+14 more* | Run `python scripts/search-arsenal.py -c search-dorking -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Data Breach & Leak Lookup (`data-breach`, 37 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| BreachDirectory | Free breach search | `manual` | 🟢 Free |
| BreachForums Status | Status tracking for the rotating BreachForums mirrors | `web` | https://www.breachforums.cx |
| CeWL | Custom wordlist generator from website | `apt` | `apt install cewl` |
| CheckLeaked | Leak search engine (15B+ accounts) | `manual` | 🟡 Freemium |
| CredenShow | Identify your compromised credentials before others do | `web` | https://credenshow.com |
| Crunch | Pattern-based wordlist generator | `apt` | `apt install crunch` |
| Cupp | Profile-based wordlist generator | `git` | `git clone https://github.com/Mebus/cupp` (https://github.com/Mebus/cupp) |
| DataBreach.com | Data breach lookup | `manual` | 🟢 Free |
| DeHashed | Breach search engine | `manual` | 💰 Paid |
| Hashcat | Advanced password recovery (GPU-accelerated) | `apt` | `apt install hashcat` |
| Have I Been Pwned | Check email/phone in breaches | `manual` | 🟢 Free |
| HIB Ransomed | Check if your data has been leaked by ransomware groups | `web` | https://haveibeenransom.com |
| haveibeenzuckered | Check if a phone number is in the 533M Facebook breach | `web` | https://haveibeenzuckered.com |
| Hudson Rock Cavalier | Infostealer intelligence & breach data | `manual` | 🟡 Freemium |
| Hydra | Network login brute-forcer | `apt` | `apt install hydra` |
| *+22 more* | Run `python scripts/search-arsenal.py -c data-breach -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Dark Web Search & Tor Intelligence (`dark-web`, 15 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Ahmia | Clearnet search engine for dark web | `manual` | Ahmia |
| Aleph Open Search | Dark-web search engine by Aleph Networks | `web` | https://open-search.aleph-networks.eu |
| Dark.fail | Verified dark web links directory | `manual` | Dark.fail |
| DarkScrape | Dark web scraping tool | `git` | `git clone https://github.com/itsmehacker/DarkScrape` (https://github.com/itsmehacker/DarkScrape) |
| DarkSearch | Dark web search API (clearnet) | `manual` | DarkSearch |
| DuckDuckGo Onion | Private search on Tor | `manual` | duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion |
| Haystak | Dark web search with filtering | `manual` | haystak5njsmn2hqkewecpaxetahtwhsbsa64jom2k22z5afxhnpxfid.onion |
| The Hidden Wiki | Curated directory of dark-web sites (mirror-dependent) | `web` | https://thehiddenwiki.org |
| OnionLand Search | Search engine for dark-web content | `web` | https://onionlandsearchengine.com |
| OnionScan | Scan & analyze .onion sites | `go` | `go install github.com/s-rah/onionscan@latest` |
| OnionSearch | Search .onion URLs from multiple engines | `pip` | `pip3 install onionsearch` |
| OSINT-SPY | OSINT tool with Tor support | `git` | `git clone https://github.com/SharadKumar97/OSINT-SPY` (https://github.com/SharadKumar97/OSINT-SPY) |
| Phobos | Dark web search engine | `manual` | phobosxilamwcg75xt22id7aywkzol6q6rfl2flipcqoc4e4ahima5id.onion |
| Torch | Oldest & largest dark web search engine | `manual` | xmh57jrknzkhv6y3ls3ubitzfqnkrwxhopf5aygthi7d6rplyvk3noyd.onion |
| TorghostNG | Anonymize all OS traffic via Tor (Linux) | `git` | `git clone https://github.com/githacktools/TorghostNG.git` (https://github.com/githacktools/TorghostNG) |

### Threat Intelligence & Malware Sandboxes (`malware-threat-intel`, 31 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| abuse.ch Hunting | Hunt across all abuse.ch malware platforms with one query | `web` | https://hunting.abuse.ch |
| AlienVault OTX | Open threat exchange platform | `manual` | AlienVault OTX |
| ANY.RUN | Interactive online malware sandbox | `web` | https://any.run |
| APT Groups and Operations | Spreadsheet of threat actors, sponsoring countries, TTPs | `web` | https://docs.google.com/spreadsheets/u/0/d/1H9_xaxQHpWaa4O_Son4Gx0YOIzlcBWMsdvePFX68EKU/pubhtml |
| BrightCloud URL/IP Lookup | Reputation, category, and threat checks for URLs/IPs | `web` | https://brightcloud.com/tools/url-ip-lookup.php |
| Cisco Talos Intelligence | IP and Domain Reputation Center for real-time detection | `web` | https://talosintelligence.com/reputation_center |
| ETDA APT Groups | Search threat-actor groups and their tools | `web` | https://apt.etda.or.th/cgi-bin/listgroups.cgi |
| Filesec.io | Catalog of malicious file extensions, risks, OS-level mitigations | `web` | https://filesec.io |
| CIRCL Hashlookup | Free public hashlookup for known software files | `web` | https://www.circl.lu/services/hashlookup |
| Hybrid Analysis | Free advanced malware analysis service by CrowdStrike | `web` | https://www.hybrid-analysis.com |
| Intel 471 | Cybercrime intelligence platform | `manual` | Intel 471 |
| Joe Sandbox | Deep automated malware analysis (free tier) | `web` | https://www.joesandbox.com |
| Malpedia | Threat-actor groups, malware families, and analysis by Fraunhofer | `web` | https://malpedia.caad.fkie.fraunhofer.de |
| MalShare | Free malware sample repository for researchers | `web` | https://malshare.com |
| MalwareBazaar | Search & download confirmed malware samples | `manual` | MalwareBazaar |
| *+16 more* | Run `python scripts/search-arsenal.py -c malware-threat-intel -l 0` | — | `tools/awesome-osint-arsenal.json` |

### Enterprise Threat Intel Platforms (`threat-intel-platforms`, 14 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Anomali ThreatStream | Enterprise threat intel aggregation platform | `web` | https://www.anomali.com |
| CrowdStrike Falcon Intelligence | Premium adversary intel from CrowdStrike | `web` | https://www.crowdstrike.com/products/threat-intelligence/ |
| Digital Shadows SearchLight | Brand protection + dark web monitoring (now ReliaQuest GreyMatter DRP) | `web` | https://www.reliaquest.com |
| EclecticIQ Intelligence Center | STIX/TAXII-native threat intel platform | `web` | https://www.eclecticiq.com |
| Flashpoint | Business risk intel from criminal forums and dark web | `web` | https://flashpoint.io |
| Intel471 | Premium adversary intelligence and underground monitoring platform | `web` | https://intel471.com |
| IntSights | External threat protection and intel (now part of Rapid7) | `web` | https://intsights.com |
| KELA | Cybercrime intelligence and dark-web monitoring | `web` | https://kelacyber.com |
| Mandiant Advantage | Threat intel from Google's Mandiant team | `web` | https://www.mandiant.com/advantage |
| OpenCTI | Open-source CTI platform structured around STIX2 | `docker` | `docker pull opencti/platform` (https://www.opencti.io) |
| SOCRadar | Extended threat intel — attack surface + dark web + brand | `web` | https://socradar.io |
| ThreatConnect | Threat intel platform combining intel and SOAR | `web` | https://threatconnect.com |
| ThreatQ | Threat intel platform for SOCs | `web` | https://www.threatq.com |
| Yeti | Open distributed threat intelligence platform | `git` | `git clone https://github.com/yeti-platform/yeti.git` (https://yeti-platform.io) |

### OPSEC & Privacy Tools (`vpn-privacy`, 25 tools)

| Tool | Description | Method | Link / Install |
|---|---|---|---|
| Algo VPN | Self-hosted cloud VPN — sets up WireGuard/IPsec automatically | `git` | `git clone https://github.com/trailofbits/algo` (https://github.com/trailofbits/algo) |
| Anonsurf | Anonymize entire OS traffic through Tor | `git` | `git clone https://github.com/Und3rf10w/kali-anonsurf` (https://github.com/Und3rf10w/kali-anonsurf) |
| BleachBit | Digital footprint cleaner | `apt` | `apt install bleachbit` |
| Brave Browser | Privacy-focused browser with built-in Tor/IPFS support | `web` | https://brave.com |
| CalyxVPN | Free VPN by Calyx Institute — no accounts required | `manual` | Website |
| IVPN | Privacy-first VPN — open-source, audited, no email signup | `manual` | Website |
| KeePassXC | Offline password manager | `web` | https://keepassxc.org/ |
| Lantern | Free censorship circumvention tool — peer-to-peer | `manual` | Website |
| MAC Changer | Change/spoof MAC address | `apt` | `apt install macchanger` |
| Mullvad VPN | Privacy-first VPN — no email needed, cash accepted | `apt` | `apt install mullvad-vpn` |
| OnionShare | Anonymous file sharing via Tor | `web` | https://onionshare.org/ |
| OpenVPN | Industry-standard open-source VPN protocol | `apt` | `apt install openvpn` |
| Outline VPN | Google Jigsaw's self-hosted VPN — censorship circumvention | `manual` | Website |
| PrivadoVPN Free | Free VPN with 10GB/month and zero-log policy | `manual` | Website |
| Proton VPN Free | Best free VPN — unlimited data, no-log, open-source, Swiss privacy | `pip` | `pip3 install protonvpn-cli` |
| *+10 more* | Run `python scripts/search-arsenal.py -c vpn-privacy -l 0` | — | `tools/awesome-osint-arsenal.json` |

## Regional & Specialized Extensions

- **Google Dorking & Exposed Data Queries**: See [`dorking-bible.md`](dorking-bible.md) for search operators, GHDB queries, and dorking CLIs.
- **Georgian OSINT & Regional Registries**: Upstream `awesome-osint-arsenal` Section 50 includes Georgian e-government portals (`my.gov.ge`, `napr.gov.ge`, `enreg.reestri.gov.ge`, `rs.ge`, `matsne.gov.ge`) and CIS lookup patterns; follow `ethics/jurisdiction-rules.md` and local data protection laws when consulting regional registries.
- **Browser Extensions**: Search by Image, Wappalyzer, Shodan, Wayback Machine, EXIF Viewer, InVID/WeVerify, SingleFile, Hunchly.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Mummuluri Sandeep Sunny: Cybersecurity and Agentic AI Engineer. Endpoint security, cloud security, M.Tech CSE, applied AI research." width="100%">
</picture>

I'm a cybersecurity engineer who builds AI systems that have to show their evidence before they act. My background is enterprise endpoint security at HCLTech, along with SQL Server administration and Azure database work. Now I build security tools where deterministic checks make the decisions and AI agents investigate and explain. I'm also doing an M.Tech in Computer Science and Engineering at SRMIST, researching secure agentic AI for industrial predictive maintenance.

**Engineering rule I work by:** *evidence before autonomy*. Scanners, policies and audit logs decide; agents gather and explain evidence; a person approves anything consequential.

## Start here

| If you're interested in | Look at |
| --- | --- |
| Container vulnerability intelligence | [CloudShield](https://github.com/sandysunny99/cloudshield) |
| Windows endpoint intelligence with a read-only MCP server | [AppCompatCheck · ATLAS Intelligence](https://github.com/sandysunny99/appcompatcheck) |
| Security for AI training data | [Aegis Node](https://github.com/sandysunny99/aegis-node) |
| Payment risk with deterministic decisions | [Netvrio Risk Manager](https://github.com/sandysunny99/Netvrio-risk-manager) |
| Industrial AI security research (M.Tech thesis) | [ForgeGuard-AI](https://github.com/sandysunny99/forgeguard-ai) |
| Evidence-grounded RAG that abstains | [Adaptive Trust-Aware Medical RAG](https://github.com/sandysunny99/adaptive-trust-medical-rag) |

## Projects

Every project lists its own limitations. Evidence levels: **E2** unit-tested · **E3** integration-tested · **E4** verified in a real environment. Test counts are from fresh clones on 9 December 2026.

### [CloudShield](https://github.com/sandysunny99/cloudshield) · cloud and container security · E3
Finds the containers a Docker engine runs and scans their images with Trivy, Syft and Grype. Every finding links back to the raw scanner report. A bounded LangGraph investigation checks advisories, the SBOM and threat intelligence, then proposes an OpenVEX status. A person has to approve any remediation.
`Python` `Flask` `LangGraph` `Trivy` `Syft` `Grype` `OpenVEX` `OPA` · 149 backend tests pass · real-workload validation in progress

### [AppCompatCheck · ATLAS Intelligence](https://github.com/sandysunny99/appcompatcheck) · endpoint security · E4
A local-first Windows endpoint tool. A read-only collector stores system, driver, service, process and Event Log data in SQLite. A loopback-only gateway with a per-install token serves a dashboard and a 3D knowledge view. A read-only MCP server lets Claude answer questions about the machine. Nothing leaves the computer.
`Python` `FastAPI` `SQLite` `CIM/WMI` `React` `TypeScript` `MCP` · CI on Linux and Windows · verified on a Windows 11 laptop · alpha

### [Aegis Node](https://github.com/sandysunny99/aegis-node) · AI data security · E3
Scans dataset files (CSV, JSON, JSONL, Parquet, XLSX, TXT) for malware, embedded payloads and injection content before anything trains on them. It then writes a sanitized copy and re-scans it to prove the fix. ClamAV and YARA decide the verdict. Threat intelligence and the LLM add evidence but can't override it. No uploaded file is ever executed.
`Python` `FastAPI` `YARA` `ClamAV` `pandas` `PyArrow` · 694 tests pass

### [Netvrio Risk Manager](https://github.com/sandysunny99/Netvrio-risk-manager) · payment security · E3
Every payment event goes through HMAC verification, a strict schema check, tenant binding, a raw-PAN guard and a replay window. A deterministic risk score and policy engine then decide. AI is advisory only, and every decision goes into a hash-chained audit ledger. Detection figures come from a synthetic benchmark and are reported with their false-positive rate. It runs on synthetic traffic and Razorpay test mode only.
`Python` `FastAPI` `Pydantic` `LightGBM` `React` `TypeScript` · 464 tests pass

### [ForgeGuard-AI](https://github.com/sandysunny99/forgeguard-ai) · industrial AI security research · E2
My M.Tech thesis. A read-only agentic watchdog that tells cyber-attacks apart from machine faults in automotive plant sensor data, and explains each case with cited evidence. Nothing in the core package can write to a PLC or industrial device. A deterministic trust gate decides what reaches a person.
`Python` `PyOD` `River` `LightGBM` `DuckDB` `LangGraph` `OPC UA` · research in progress: baselines done, triage model and evaluation to come

### [Adaptive Trust-Aware Medical RAG](https://github.com/sandysunny99/adaptive-trust-medical-rag) · trustworthy AI research · E3
A research testbed for evidence-grounded pharmacology question answering. It cites its sources and abstains rather than guessing. It is not a clinical decision system and has no clinical validation.
`Python` `FastAPI` `pgvector` `sentence-transformers` `React` · 1,905 tests pass

## What I work with

Each line names where the work can be seen.

| Domain | Evidence |
| --- | --- |
| Endpoint security | Professional work at HCLTech; AppCompatCheck (Windows CIM, Event Log, drivers) |
| Cloud and container security | CloudShield (Trivy, Syft, Grype, OpenVEX, AWS read-only checks) |
| AI and data security | Aegis Node (YARA, ClamAV, injection detection), Netvrio (PAN guard, replay protection) |
| Agentic AI and LLM systems | LangGraph investigations in CloudShield and ForgeGuard; read-only MCP server in AppCompatCheck |
| Risk and audit | Hash-chained audit logs in Netvrio and ForgeGuard; deterministic policy engines |
| Databases and cloud | SQL Server and Azure database work at HCLTech; PostgreSQL, SQLite and pgvector in projects |
| DevSecOps | GitHub Actions, CodeQL, gitleaks, Bandit, Ruff and pytest across the repositories above |
| Applied research | ForgeGuard-AI (thesis), Medical RAG (abstention and evidence grounding) |

<!--
Certifications: listed in data/certifications.json. Add a section here once each
credential has a verified URL (scripts/verify-profile.py blocks unverified entries).
-->

## Research focus

- **Secure agentic AI for industrial systems.** Can an agent investigate plant anomalies and tell attacks from faults, with read-only tools and no write path to equipment? (ForgeGuard-AI)
- **Evidence-grounded generation.** When should a RAG system abstain, and how do you measure that honestly? (Medical RAG)
- **Deterministic gates around LLMs.** Keeping scanner, policy and audit decisions outside the model. (Aegis Node, Netvrio, CloudShield)

None of this work is published yet. Results go into each repository as they are measured.

## Contact

[LinkedIn](https://www.linkedin.com/in/mummuluri-sandeep-sunny/) · [GitHub](https://github.com/sandysunny99)

<sub>Older forks from 2016 to 2022 (CNNs, VHDL, VLSI) stay public for reference. They are other people's work and are not featured here.</sub>

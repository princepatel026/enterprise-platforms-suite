# PRD — SecOps CyberDefense Platform

## Vision
SecOps CyberDefense Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `alerts` | SOC Alerts | Detection | `Score / Value` |
| 02 | `incidents` | Incidents | Response | `Score / Value` |
| 03 | `vulnerabilities` | Vulnerabilities | VulnMgmt | `Score / Value` |
| 04 | `assets` | Host Assets | Inventory | `Score / Value` |
| 05 | `endpoints` | Endpoints | Inventory | `Score / Value` |
| 06 | `networks` | Network Zones | Network | `Score / Value` |
| 07 | `firewalls` | Firewall Rules | Network | `Score / Value` |
| 08 | `ids_events` | IDS Signatures | Detection | `Score / Value` |
| 09 | `log_sources` | Log Sources | SIEM | `Score / Value` |
| 10 | `siem_rules` | SIEM Rules | SIEM | `Score / Value` |
| 11 | `playbooks` | Playbooks | Response | `Score / Value` |
| 12 | `cases` | Investigations | Response | `Score / Value` |
| 13 | `artifacts` | Artifacts | Forensics | `Score / Value` |
| 14 | `iocs` | IOC Feeds | Intel | `Score / Value` |
| 15 | `threats` | Threat Actors | Intel | `Score / Value` |
| 16 | `scans` | Authorized Scans | VulnMgmt | `Score / Value` |
| 17 | `patches` | Patch Tracking | VulnMgmt | `Score / Value` |
| 18 | `iam_users` | IAM Identities | IAM | `Score / Value` |
| 19 | `iam_roles` | IAM Roles | IAM | `Score / Value` |
| 20 | `access_reviews` | Access Reviews | IAM | `Score / Value` |
| 21 | `secrets_meta` | Secrets Vault | IAM | `Score / Value` |
| 22 | `certificates` | TLS Certificates | Network | `Score / Value` |
| 23 | `dns_records` | DNS Auditing | Network | `Score / Value` |
| 24 | `phishing` | Phishing Reports | Awareness | `Score / Value` |
| 25 | `trainings` | Sec Training | Awareness | `Score / Value` |
| 26 | `policies` | Policies | Governance | `Score / Value` |
| 27 | `controls` | Controls | Governance | `Score / Value` |
| 28 | `audits` | Audits | Governance | `Score / Value` |
| 29 | `risks` | Risk Register | Governance | `Score / Value` |
| 30 | `exceptions` | Exceptions | Governance | `Score / Value` |
| 31 | `backups` | DR Tests | Resilience | `Score / Value` |
| 32 | `honeypots` | Decoy Logs | Detection | `Score / Value` |
| 33 | `api_keys` | API Key Audits | IAM | `Score / Value` |
| 34 | `webhooks` | Webhooks | Platform | `Score / Value` |
| 35 | `escalations` | On-Call Shifts | Response | `Score / Value` |
| 36 | `sla_metrics` | SLA Metrics | Analytics | `Score / Value` |
| 37 | `notices` | Bulletins | Platform | `Score / Value` |
| 38 | `vendors` | Vendor Risk | Governance | `Score / Value` |
| 39 | `reports` | SOC Reports | Analytics | `Score / Value` |
| 40 | `settings` | SOC Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

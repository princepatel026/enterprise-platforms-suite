# PRD — MediCore Hospital Platform

## Vision
MediCore Hospital Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `patients` | Patients | Clinical | `Score / Value` |
| 02 | `doctors` | Doctors | Clinical | `Score / Value` |
| 03 | `appointments` | Appointments | Clinical | `Score / Value` |
| 04 | `wards` | Wards | Facilities | `Score / Value` |
| 05 | `beds` | Beds | Facilities | `Score / Value` |
| 06 | `triage` | Triage Queue | Emergency | `Score / Value` |
| 07 | `admissions` | Admissions | Clinical | `Score / Value` |
| 08 | `discharges` | Discharges | Clinical | `Score / Value` |
| 09 | `prescriptions` | Prescriptions | Pharmacy | `Score / Value` |
| 10 | `pharmacy_stock` | Pharmacy Stock | Pharmacy | `Score / Value` |
| 11 | `lab_orders` | Lab Orders | Diagnostics | `Score / Value` |
| 12 | `lab_results` | Lab Results | Diagnostics | `Score / Value` |
| 13 | `radiology` | Radiology | Diagnostics | `Score / Value` |
| 14 | `vitals` | Vitals Monitor | Clinical | `Score / Value` |
| 15 | `surgeries` | Surgeries | Operations | `Score / Value` |
| 16 | `operating_rooms` | Operating Rooms | Facilities | `Score / Value` |
| 17 | `nursing_shifts` | Nursing Shifts | Staff | `Score / Value` |
| 18 | `blood_bank` | Blood Bank | Emergency | `Score / Value` |
| 19 | `ambulances` | Ambulances | Emergency | `Score / Value` |
| 20 | `vaccinations` | Vaccinations | Preventive | `Score / Value` |
| 21 | `allergies` | Allergies | Clinical | `Score / Value` |
| 22 | `diagnoses` | Diagnoses | Clinical | `Score / Value` |
| 23 | `referrals` | Referrals | Clinical | `Score / Value` |
| 24 | `insurance` | Insurance Claims | Billing | `Score / Value` |
| 25 | `invoices` | Patient Billing | Billing | `Score / Value` |
| 26 | `payments` | Payments | Billing | `Score / Value` |
| 27 | `telehealth` | Telehealth | Clinical | `Score / Value` |
| 28 | `equipment` | Medical Devices | Facilities | `Score / Value` |
| 29 | `sterilization` | Sterilization | Operations | `Score / Value` |
| 30 | `diet_plans` | Diet Plans | Wellness | `Score / Value` |
| 31 | `rehab` | Rehab Therapy | Wellness | `Score / Value` |
| 32 | `icu_logs` | ICU Logs | Emergency | `Score / Value` |
| 33 | `mortuary` | Records Vault | Compliance | `Score / Value` |
| 34 | `feedback` | Patient Feedback | Quality | `Score / Value` |
| 35 | `incidents` | Safety Incidents | Compliance | `Score / Value` |
| 36 | `audits` | Clinical Audits | Compliance | `Score / Value` |
| 37 | `consent_forms` | Consent Forms | Compliance | `Score / Value` |
| 38 | `suppliers` | Med Suppliers | Pharmacy | `Score / Value` |
| 39 | `reports` | Clinical Reports | Analytics | `Score / Value` |
| 40 | `settings` | Hospital Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

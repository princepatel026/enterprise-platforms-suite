# PRD — TalentHub HRMS Platform

## Vision
TalentHub HRMS Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `employees` | Employees | CoreHR | `Score / Value` |
| 02 | `departments` | Departments | CoreHR | `Score / Value` |
| 03 | `positions` | Job Positions | CoreHR | `Score / Value` |
| 04 | `locations` | Office Locations | CoreHR | `Score / Value` |
| 05 | `candidates` | Candidates | Recruiting | `Score / Value` |
| 06 | `requisitions` | Requisitions | Recruiting | `Score / Value` |
| 07 | `applications` | Applications | Recruiting | `Score / Value` |
| 08 | `interviews` | Interviews | Recruiting | `Score / Value` |
| 09 | `offers` | Offer Letters | Recruiting | `Score / Value` |
| 10 | `onboarding` | Onboarding | Lifecycle | `Score / Value` |
| 11 | `offboarding` | Offboarding | Lifecycle | `Score / Value` |
| 12 | `attendance` | Attendance | Time | `Score / Value` |
| 13 | `timesheets` | Timesheets | Time | `Score / Value` |
| 14 | `leaves` | Leave Requests | Time | `Score / Value` |
| 15 | `holidays` | Holiday Calendar | Time | `Score / Value` |
| 16 | `shifts` | Shift Schedules | Time | `Score / Value` |
| 17 | `overtime` | Overtime Logs | Time | `Score / Value` |
| 18 | `payroll` | Payroll Runs | Compensation | `Score / Value` |
| 19 | `payslips` | Payslips | Compensation | `Score / Value` |
| 20 | `bonuses` | Bonuses | Compensation | `Score / Value` |
| 21 | `deductions` | Deductions | Compensation | `Score / Value` |
| 22 | `benefits` | Benefit Plans | Compensation | `Score / Value` |
| 23 | `reimburse` | Reimbursements | Compensation | `Score / Value` |
| 24 | `goals` | OKRs & Goals | Performance | `Score / Value` |
| 25 | `appraisals` | Appraisals | Performance | `Score / Value` |
| 26 | `feedback` | 360 Feedback | Performance | `Score / Value` |
| 27 | `recognition` | Recognition | Culture | `Score / Value` |
| 28 | `trainings` | L&D Courses | Growth | `Score / Value` |
| 29 | `certs` | Certifications | Growth | `Score / Value` |
| 30 | `skills` | Skill Matrix | Growth | `Score / Value` |
| 31 | `surveys` | Pulse Surveys | Culture | `Score / Value` |
| 32 | `announcements` | Announcements | Culture | `Score / Value` |
| 33 | `policies` | HR Policies | Compliance | `Score / Value` |
| 34 | `documents` | Documents | Compliance | `Score / Value` |
| 35 | `assets` | Laptops & Assets | IT | `Score / Value` |
| 36 | `grievances` | HR Cases | Compliance | `Score / Value` |
| 37 | `transfers` | Transfers | Lifecycle | `Score / Value` |
| 38 | `audits` | Audit Logs | Compliance | `Score / Value` |
| 39 | `reports` | HR Reports | Analytics | `Score / Value` |
| 40 | `settings` | HRMS Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

# PRD — FinLedger Banking Platform

## Vision
FinLedger Banking Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `accounts` | Accounts | Core | `Score / Value` |
| 02 | `customers` | Customers | Core | `Score / Value` |
| 03 | `transactions` | Transactions | Ledger | `Score / Value` |
| 04 | `journals` | Journal Entries | Ledger | `Score / Value` |
| 05 | `wallets` | Wallets | Core | `Score / Value` |
| 06 | `cards` | Cards | Payments | `Score / Value` |
| 07 | `transfers` | Transfers | Payments | `Score / Value` |
| 08 | `payouts` | Payouts | Payments | `Score / Value` |
| 09 | `deposits` | Term Deposits | Treasury | `Score / Value` |
| 10 | `loans` | Loans | Lending | `Score / Value` |
| 11 | `repayments` | Repayments | Lending | `Score / Value` |
| 12 | `collaterals` | Collaterals | Lending | `Score / Value` |
| 13 | `credit_scores` | Credit Checks | Risk | `Score / Value` |
| 14 | `kyc_cases` | KYC Verification | Compliance | `Score / Value` |
| 15 | `aml_alerts` | AML Alerts | Compliance | `Score / Value` |
| 16 | `fraud_rules` | Fraud Rules | Risk | `Score / Value` |
| 17 | `invoices` | Invoices | Billing | `Score / Value` |
| 18 | `bills` | Vendor Bills | Billing | `Score / Value` |
| 19 | `budgets` | Budgets | Accounting | `Score / Value` |
| 20 | `tax_filings` | Tax Filings | Compliance | `Score / Value` |
| 21 | `fx_rates` | FX Rates | Treasury | `Score / Value` |
| 22 | `hedges` | FX Hedges | Treasury | `Score / Value` |
| 23 | `portfolios` | Portfolios | Wealth | `Score / Value` |
| 24 | `holdings` | Holdings | Wealth | `Score / Value` |
| 25 | `dividends` | Dividends | Wealth | `Score / Value` |
| 26 | `merchants` | Merchants | Payments | `Score / Value` |
| 27 | `chargebacks` | Chargebacks | Risk | `Score / Value` |
| 28 | `settlements` | Settlements | Treasury | `Score / Value` |
| 29 | `escrows` | Escrow Holds | Payments | `Score / Value` |
| 30 | `subscriptions` | Subscriptions | Billing | `Score / Value` |
| 31 | `receipts` | Receipts | Accounting | `Score / Value` |
| 32 | `reconcile` | Reconciliation | Accounting | `Score / Value` |
| 33 | `branches` | Branches | Core | `Score / Value` |
| 34 | `advisors` | Advisors | Wealth | `Score / Value` |
| 35 | `disputes` | Disputes | Compliance | `Score / Value` |
| 36 | `audits` | Audit Logs | Compliance | `Score / Value` |
| 37 | `webhooks` | Webhooks | Platform | `Score / Value` |
| 38 | `notices` | Notices | Platform | `Score / Value` |
| 39 | `reports` | Reports | Analytics | `Score / Value` |
| 40 | `settings` | Bank Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

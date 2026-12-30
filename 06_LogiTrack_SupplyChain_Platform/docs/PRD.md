# PRD — LogiTrack SupplyChain Platform

## Vision
LogiTrack SupplyChain Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `shipments` | Shipments | Freight | `Score / Value` |
| 02 | `containers` | Containers | Freight | `Score / Value` |
| 03 | `pallets` | Pallets | Warehouse | `Score / Value` |
| 04 | `warehouses` | Warehouses | Warehouse | `Score / Value` |
| 05 | `docks` | Loading Docks | Warehouse | `Score / Value` |
| 06 | `vehicles` | Fleet Vehicles | Fleet | `Score / Value` |
| 07 | `trailers` | Trailers | Fleet | `Score / Value` |
| 08 | `drivers` | Drivers | Fleet | `Score / Value` |
| 09 | `routes` | Routes | Dispatch | `Score / Value` |
| 10 | `stops` | Route Stops | Dispatch | `Score / Value` |
| 11 | `dispatches` | Dispatches | Dispatch | `Score / Value` |
| 12 | `carriers` | Carriers | Freight | `Score / Value` |
| 13 | `bookings` | Bookings | Freight | `Score / Value` |
| 14 | `manifests` | Manifests | Customs | `Score / Value` |
| 15 | `customs` | Customs | Customs | `Score / Value` |
| 16 | `tariffs` | Tariff Codes | Customs | `Score / Value` |
| 17 | `suppliers` | Suppliers | Procurement | `Score / Value` |
| 18 | `purchase_orders` | Purchase Orders | Procurement | `Score / Value` |
| 19 | `receipts` | Goods Receipts | Warehouse | `Score / Value` |
| 20 | `picks` | Pick Tasks | Warehouse | `Score / Value` |
| 21 | `packs` | Pack Jobs | Warehouse | `Score / Value` |
| 22 | `returns` | Reverse Logistics | Freight | `Score / Value` |
| 23 | `fuel_logs` | Fuel Logs | Fleet | `Score / Value` |
| 24 | `maintenance` | Maintenance | Fleet | `Score / Value` |
| 25 | `inspections` | Inspections | Compliance | `Score / Value` |
| 26 | `incidents` | Incidents | Compliance | `Score / Value` |
| 27 | `cold_chain` | Cold Chain | Telemetry | `Score / Value` |
| 28 | `gps_pings` | GPS Pings | Telemetry | `Score / Value` |
| 29 | `slas` | Delivery SLAs | Quality | `Score / Value` |
| 30 | `claims` | Damage Claims | Finance | `Score / Value` |
| 31 | `invoices` | Freight Billing | Finance | `Score / Value` |
| 32 | `rate_cards` | Rate Cards | Finance | `Score / Value` |
| 33 | `emissions` | Carbon Footprint | Sustainability | `Score / Value` |
| 34 | `contracts` | Contracts | Procurement | `Score / Value` |
| 35 | `zones` | Zones | Dispatch | `Score / Value` |
| 36 | `audits` | Audits | Compliance | `Score / Value` |
| 37 | `alerts` | Ops Alerts | Platform | `Score / Value` |
| 38 | `webhooks` | Webhooks | Platform | `Score / Value` |
| 39 | `reports` | Reports | Analytics | `Score / Value` |
| 40 | `settings` | Platform Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

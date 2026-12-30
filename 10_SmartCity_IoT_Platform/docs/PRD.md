# PRD — SmartCity IoT Platform

## Vision
SmartCity IoT Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `sensors` | IoT Sensors | Telemetry | `Score / Value` |
| 02 | `gateways` | Edge Gateways | Telemetry | `Score / Value` |
| 03 | `districts` | City Districts | City | `Score / Value` |
| 04 | `traffic` | Traffic Flow | Mobility | `Score / Value` |
| 05 | `intersections` | Intersections | Mobility | `Score / Value` |
| 06 | `signals` | Signal Timing | Mobility | `Score / Value` |
| 07 | `parking` | Smart Parking | Mobility | `Score / Value` |
| 08 | `ev_chargers` | EV Chargers | Mobility | `Score / Value` |
| 09 | `transit_buses` | City Buses | Transit | `Score / Value` |
| 10 | `metro_lines` | Metro Lines | Transit | `Score / Value` |
| 11 | `stations` | Stations | Transit | `Score / Value` |
| 12 | `bike_shares` | Bike Sharing | Transit | `Score / Value` |
| 13 | `air_quality` | Air Quality | Environment | `Score / Value` |
| 14 | `noise_levels` | Noise Levels | Environment | `Score / Value` |
| 15 | `weather` | Weather Nodes | Environment | `Score / Value` |
| 16 | `water_grid` | Water Grid | Utilities | `Score / Value` |
| 17 | `reservoirs` | Reservoirs | Utilities | `Score / Value` |
| 18 | `power_grid` | Power Grid | Utilities | `Score / Value` |
| 19 | `solar_farms` | Solar Arrays | Utilities | `Score / Value` |
| 20 | `streetlights` | Streetlights | Utilities | `Score / Value` |
| 21 | `waste_bins` | Waste Bins | Sanitation | `Score / Value` |
| 22 | `collection` | Waste Routes | Sanitation | `Score / Value` |
| 23 | `cameras` | Traffic Cameras | Safety | `Score / Value` |
| 24 | `emergencies` | Emergencies | Safety | `Score / Value` |
| 25 | `hydrants` | Fire Hydrants | Safety | `Score / Value` |
| 26 | `shelters` | Shelters | Safety | `Score / Value` |
| 27 | `parks` | Parks & Green | City | `Score / Value` |
| 28 | `permits` | City Permits | Services | `Score / Value` |
| 29 | `complaints` | Citizen Tickets | Services | `Score / Value` |
| 30 | `inspections` | Inspections | Services | `Score / Value` |
| 31 | `maintenance` | Field Crews | Operations | `Score / Value` |
| 32 | `budgets` | City Budgets | Finance | `Score / Value` |
| 33 | `emissions` | Carbon Tracking | Environment | `Score / Value` |
| 34 | `flood_alerts` | Flood Alerts | Safety | `Score / Value` |
| 35 | `bridges` | Bridge Health | Infra | `Score / Value` |
| 36 | `buildings` | Smart Buildings | Infra | `Score / Value` |
| 37 | `webhooks` | Webhooks | Platform | `Score / Value` |
| 38 | `alerts` | System Alerts | Platform | `Score / Value` |
| 39 | `reports` | City Reports | Analytics | `Score / Value` |
| 40 | `settings` | City Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

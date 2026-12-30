# PRD — ShopGrid Commerce Platform

## Vision
ShopGrid Commerce Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `products` | Products | Catalog | `Score / Value` |
| 02 | `variants` | SKU Variants | Catalog | `Score / Value` |
| 03 | `categories` | Categories | Catalog | `Score / Value` |
| 04 | `brands` | Brands | Catalog | `Score / Value` |
| 05 | `vendors` | Vendors | Marketplace | `Score / Value` |
| 06 | `storefronts` | Storefronts | Marketplace | `Score / Value` |
| 07 | `customers` | Customers | CRM | `Score / Value` |
| 08 | `addresses` | Addresses | CRM | `Score / Value` |
| 09 | `carts` | Carts | Checkout | `Score / Value` |
| 10 | `wishlists` | Wishlists | CRM | `Score / Value` |
| 11 | `orders` | Orders | Checkout | `Score / Value` |
| 12 | `order_items` | Order Lines | Checkout | `Score / Value` |
| 13 | `payments` | Payments | Finance | `Score / Value` |
| 14 | `refunds` | Refunds | Finance | `Score / Value` |
| 15 | `coupons` | Coupons | Marketing | `Score / Value` |
| 16 | `campaigns` | Campaigns | Marketing | `Score / Value` |
| 17 | `flash_sales` | Flash Sales | Marketing | `Score / Value` |
| 18 | `loyalty` | Loyalty Points | Marketing | `Score / Value` |
| 19 | `reviews` | Reviews | Catalog | `Score / Value` |
| 20 | `questions` | Product Q&A | Catalog | `Score / Value` |
| 21 | `warehouses` | Warehouses | Fulfillment | `Score / Value` |
| 22 | `stock_levels` | Stock Levels | Fulfillment | `Score / Value` |
| 23 | `transfers` | Stock Transfers | Fulfillment | `Score / Value` |
| 24 | `shipments` | Shipments | Fulfillment | `Score / Value` |
| 25 | `carriers` | Carriers | Fulfillment | `Score / Value` |
| 26 | `returns` | Returns (RMA) | Support | `Score / Value` |
| 27 | `tickets` | Support Cases | Support | `Score / Value` |
| 28 | `bundles` | Bundles | Catalog | `Score / Value` |
| 29 | `pricing_rules` | Pricing Rules | Finance | `Score / Value` |
| 30 | `taxes` | Tax Regions | Finance | `Score / Value` |
| 31 | `commissions` | Commissions | Marketplace | `Score / Value` |
| 32 | `affiliates` | Affiliates | Marketing | `Score / Value` |
| 33 | `abandoned` | Abandoned Carts | Marketing | `Score / Value` |
| 34 | `media` | Media Assets | Catalog | `Score / Value` |
| 35 | `seo_meta` | SEO Pages | Marketing | `Score / Value` |
| 36 | `fraud_flags` | Fraud Flags | Risk | `Score / Value` |
| 37 | `notifications` | Alerts | Platform | `Score / Value` |
| 38 | `webhooks` | Webhooks | Platform | `Score / Value` |
| 39 | `reports` | Sales Reports | Analytics | `Score / Value` |
| 40 | `settings` | Store Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

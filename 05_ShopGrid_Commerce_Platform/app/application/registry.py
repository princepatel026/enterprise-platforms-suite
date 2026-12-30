"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.products import ProductCreate
from app.application.services.products import ProductService
from app.infrastructure.repositories.products import SQLiteProductRepository
from app.presentation.routers.products import build_products_router
from app.application.schemas.variants import ProductVariantCreate
from app.application.services.variants import ProductVariantService
from app.infrastructure.repositories.variants import SQLiteProductVariantRepository
from app.presentation.routers.variants import build_variants_router
from app.application.schemas.categories import CatalogCategoryCreate
from app.application.services.categories import CatalogCategoryService
from app.infrastructure.repositories.categories import SQLiteCatalogCategoryRepository
from app.presentation.routers.categories import build_categories_router
from app.application.schemas.brands import BrandProfileCreate
from app.application.services.brands import BrandProfileService
from app.infrastructure.repositories.brands import SQLiteBrandProfileRepository
from app.presentation.routers.brands import build_brands_router
from app.application.schemas.vendors import VendorAccountCreate
from app.application.services.vendors import VendorAccountService
from app.infrastructure.repositories.vendors import SQLiteVendorAccountRepository
from app.presentation.routers.vendors import build_vendors_router
from app.application.schemas.storefronts import StorefrontCreate
from app.application.services.storefronts import StorefrontService
from app.infrastructure.repositories.storefronts import SQLiteStorefrontRepository
from app.presentation.routers.storefronts import build_storefronts_router
from app.application.schemas.customers import ShopperProfileCreate
from app.application.services.customers import ShopperProfileService
from app.infrastructure.repositories.customers import SQLiteShopperProfileRepository
from app.presentation.routers.customers import build_customers_router
from app.application.schemas.addresses import AddressBookCreate
from app.application.services.addresses import AddressBookService
from app.infrastructure.repositories.addresses import SQLiteAddressBookRepository
from app.presentation.routers.addresses import build_addresses_router
from app.application.schemas.carts import ShoppingCartCreate
from app.application.services.carts import ShoppingCartService
from app.infrastructure.repositories.carts import SQLiteShoppingCartRepository
from app.presentation.routers.carts import build_carts_router
from app.application.schemas.wishlists import WishlistItemCreate
from app.application.services.wishlists import WishlistItemService
from app.infrastructure.repositories.wishlists import SQLiteWishlistItemRepository
from app.presentation.routers.wishlists import build_wishlists_router
from app.application.schemas.orders import OrderRecordCreate
from app.application.services.orders import OrderRecordService
from app.infrastructure.repositories.orders import SQLiteOrderRecordRepository
from app.presentation.routers.orders import build_orders_router
from app.application.schemas.order_items import OrderLineCreate
from app.application.services.order_items import OrderLineService
from app.infrastructure.repositories.order_items import SQLiteOrderLineRepository
from app.presentation.routers.order_items import build_order_items_router
from app.application.schemas.payments import OrderPaymentCreate
from app.application.services.payments import OrderPaymentService
from app.infrastructure.repositories.payments import SQLiteOrderPaymentRepository
from app.presentation.routers.payments import build_payments_router
from app.application.schemas.refunds import RefundRequestCreate
from app.application.services.refunds import RefundRequestService
from app.infrastructure.repositories.refunds import SQLiteRefundRequestRepository
from app.presentation.routers.refunds import build_refunds_router
from app.application.schemas.coupons import CouponCodeCreate
from app.application.services.coupons import CouponCodeService
from app.infrastructure.repositories.coupons import SQLiteCouponCodeRepository
from app.presentation.routers.coupons import build_coupons_router
from app.application.schemas.campaigns import PromoCampaignCreate
from app.application.services.campaigns import PromoCampaignService
from app.infrastructure.repositories.campaigns import SQLitePromoCampaignRepository
from app.presentation.routers.campaigns import build_campaigns_router
from app.application.schemas.flash_sales import FlashSaleCreate
from app.application.services.flash_sales import FlashSaleService
from app.infrastructure.repositories.flash_sales import SQLiteFlashSaleRepository
from app.presentation.routers.flash_sales import build_flash_sales_router
from app.application.schemas.loyalty import LoyaltyLedgerCreate
from app.application.services.loyalty import LoyaltyLedgerService
from app.infrastructure.repositories.loyalty import SQLiteLoyaltyLedgerRepository
from app.presentation.routers.loyalty import build_loyalty_router
from app.application.schemas.reviews import ProductReviewCreate
from app.application.services.reviews import ProductReviewService
from app.infrastructure.repositories.reviews import SQLiteProductReviewRepository
from app.presentation.routers.reviews import build_reviews_router
from app.application.schemas.questions import ProductQaCreate
from app.application.services.questions import ProductQaService
from app.infrastructure.repositories.questions import SQLiteProductQaRepository
from app.presentation.routers.questions import build_questions_router
from app.application.schemas.warehouses import WarehouseCreate
from app.application.services.warehouses import WarehouseService
from app.infrastructure.repositories.warehouses import SQLiteWarehouseRepository
from app.presentation.routers.warehouses import build_warehouses_router
from app.application.schemas.stock_levels import StockBalanceCreate
from app.application.services.stock_levels import StockBalanceService
from app.infrastructure.repositories.stock_levels import SQLiteStockBalanceRepository
from app.presentation.routers.stock_levels import build_stock_levels_router
from app.application.schemas.transfers import StockTransferCreate
from app.application.services.transfers import StockTransferService
from app.infrastructure.repositories.transfers import SQLiteStockTransferRepository
from app.presentation.routers.transfers import build_transfers_router
from app.application.schemas.shipments import ShipmentOrderCreate
from app.application.services.shipments import ShipmentOrderService
from app.infrastructure.repositories.shipments import SQLiteShipmentOrderRepository
from app.presentation.routers.shipments import build_shipments_router
from app.application.schemas.carriers import ShippingCarrierCreate
from app.application.services.carriers import ShippingCarrierService
from app.infrastructure.repositories.carriers import SQLiteShippingCarrierRepository
from app.presentation.routers.carriers import build_carriers_router
from app.application.schemas.returns import ReturnAuthCreate
from app.application.services.returns import ReturnAuthService
from app.infrastructure.repositories.returns import SQLiteReturnAuthRepository
from app.presentation.routers.returns import build_returns_router
from app.application.schemas.tickets import SupportCaseCreate
from app.application.services.tickets import SupportCaseService
from app.infrastructure.repositories.tickets import SQLiteSupportCaseRepository
from app.presentation.routers.tickets import build_tickets_router
from app.application.schemas.bundles import ProductBundleCreate
from app.application.services.bundles import ProductBundleService
from app.infrastructure.repositories.bundles import SQLiteProductBundleRepository
from app.presentation.routers.bundles import build_bundles_router
from app.application.schemas.pricing_rules import PricingRuleCreate
from app.application.services.pricing_rules import PricingRuleService
from app.infrastructure.repositories.pricing_rules import SQLitePricingRuleRepository
from app.presentation.routers.pricing_rules import build_pricing_rules_router
from app.application.schemas.taxes import TaxRegionCreate
from app.application.services.taxes import TaxRegionService
from app.infrastructure.repositories.taxes import SQLiteTaxRegionRepository
from app.presentation.routers.taxes import build_taxes_router
from app.application.schemas.commissions import VendorPayoutCreate
from app.application.services.commissions import VendorPayoutService
from app.infrastructure.repositories.commissions import SQLiteVendorPayoutRepository
from app.presentation.routers.commissions import build_commissions_router
from app.application.schemas.affiliates import AffiliateLinkCreate
from app.application.services.affiliates import AffiliateLinkService
from app.infrastructure.repositories.affiliates import SQLiteAffiliateLinkRepository
from app.presentation.routers.affiliates import build_affiliates_router
from app.application.schemas.abandoned import AbandonedCartCreate
from app.application.services.abandoned import AbandonedCartService
from app.infrastructure.repositories.abandoned import SQLiteAbandonedCartRepository
from app.presentation.routers.abandoned import build_abandoned_router
from app.application.schemas.media import ProductMediaCreate
from app.application.services.media import ProductMediaService
from app.infrastructure.repositories.media import SQLiteProductMediaRepository
from app.presentation.routers.media import build_media_router
from app.application.schemas.seo_meta import SeoMetadataCreate
from app.application.services.seo_meta import SeoMetadataService
from app.infrastructure.repositories.seo_meta import SQLiteSeoMetadataRepository
from app.presentation.routers.seo_meta import build_seo_meta_router
from app.application.schemas.fraud_flags import FraudReviewCreate
from app.application.services.fraud_flags import FraudReviewService
from app.infrastructure.repositories.fraud_flags import SQLiteFraudReviewRepository
from app.presentation.routers.fraud_flags import build_fraud_flags_router
from app.application.schemas.notifications import ShopAlertCreate
from app.application.services.notifications import ShopAlertService
from app.infrastructure.repositories.notifications import SQLiteShopAlertRepository
from app.presentation.routers.notifications import build_notifications_router
from app.application.schemas.webhooks import ShopWebhookCreate
from app.application.services.webhooks import ShopWebhookService
from app.infrastructure.repositories.webhooks import SQLiteShopWebhookRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.reports import SalesReportCreate
from app.application.services.reports import SalesReportService
from app.infrastructure.repositories.reports import SQLiteSalesReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import StoreSettingCreate
from app.application.services.settings import StoreSettingService
from app.infrastructure.repositories.settings import SQLiteStoreSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "products",
    "title": "Products",
    "group": "Catalog",
    "icon": "📦",
    "desc": "Manage products records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Products Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Products."
    }
  },
  {
    "key": "variants",
    "title": "SKU Variants",
    "group": "Catalog",
    "icon": "🏷️",
    "desc": "Manage sku variants records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SKU Variants Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for SKU Variants."
    }
  },
  {
    "key": "categories",
    "title": "Categories",
    "group": "Catalog",
    "icon": "🗂️",
    "desc": "Manage categories records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Categories Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Categories."
    }
  },
  {
    "key": "brands",
    "title": "Brands",
    "group": "Catalog",
    "icon": "✨",
    "desc": "Manage brands records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Brands Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Brands."
    }
  },
  {
    "key": "vendors",
    "title": "Vendors",
    "group": "Marketplace",
    "icon": "🏪",
    "desc": "Manage vendors records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vendors Record Alpha",
      "category": "marketplace",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Vendors."
    }
  },
  {
    "key": "storefronts",
    "title": "Storefronts",
    "group": "Marketplace",
    "icon": "🌐",
    "desc": "Manage storefronts records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Storefronts Record Alpha",
      "category": "marketplace",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Storefronts."
    }
  },
  {
    "key": "customers",
    "title": "Customers",
    "group": "CRM",
    "icon": "🧑",
    "desc": "Manage customers records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Customers Record Alpha",
      "category": "crm",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Customers."
    }
  },
  {
    "key": "addresses",
    "title": "Addresses",
    "group": "CRM",
    "icon": "📍",
    "desc": "Manage addresses records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Addresses Record Alpha",
      "category": "crm",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Addresses."
    }
  },
  {
    "key": "carts",
    "title": "Carts",
    "group": "Checkout",
    "icon": "🛒",
    "desc": "Manage carts records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Carts Record Alpha",
      "category": "checkout",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Carts."
    }
  },
  {
    "key": "wishlists",
    "title": "Wishlists",
    "group": "CRM",
    "icon": "💖",
    "desc": "Manage wishlists records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Wishlists Record Alpha",
      "category": "crm",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Wishlists."
    }
  },
  {
    "key": "orders",
    "title": "Orders",
    "group": "Checkout",
    "icon": "🧾",
    "desc": "Manage orders records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Orders Record Alpha",
      "category": "checkout",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Orders."
    }
  },
  {
    "key": "order_items",
    "title": "Order Lines",
    "group": "Checkout",
    "icon": "📋",
    "desc": "Manage order lines records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Order Lines Record Alpha",
      "category": "checkout",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Order Lines."
    }
  },
  {
    "key": "payments",
    "title": "Payments",
    "group": "Finance",
    "icon": "💳",
    "desc": "Manage payments records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Payments Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Payments."
    }
  },
  {
    "key": "refunds",
    "title": "Refunds",
    "group": "Finance",
    "icon": "↩️",
    "desc": "Manage refunds records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Refunds Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Refunds."
    }
  },
  {
    "key": "coupons",
    "title": "Coupons",
    "group": "Marketing",
    "icon": "🎟️",
    "desc": "Manage coupons records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Coupons Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Coupons."
    }
  },
  {
    "key": "campaigns",
    "title": "Campaigns",
    "group": "Marketing",
    "icon": "📣",
    "desc": "Manage campaigns records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Campaigns Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Campaigns."
    }
  },
  {
    "key": "flash_sales",
    "title": "Flash Sales",
    "group": "Marketing",
    "icon": "⚡",
    "desc": "Manage flash sales records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Flash Sales Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Flash Sales."
    }
  },
  {
    "key": "loyalty",
    "title": "Loyalty Points",
    "group": "Marketing",
    "icon": "🌟",
    "desc": "Manage loyalty points records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Loyalty Points Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Loyalty Points."
    }
  },
  {
    "key": "reviews",
    "title": "Reviews",
    "group": "Catalog",
    "icon": "⭐",
    "desc": "Manage reviews records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reviews Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Reviews."
    }
  },
  {
    "key": "questions",
    "title": "Product Q&A",
    "group": "Catalog",
    "icon": "❓",
    "desc": "Manage product q&a records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Product Q&A Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Product Q&A."
    }
  },
  {
    "key": "warehouses",
    "title": "Warehouses",
    "group": "Fulfillment",
    "icon": "🏭",
    "desc": "Manage warehouses records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Warehouses Record Alpha",
      "category": "fulfillment",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Warehouses."
    }
  },
  {
    "key": "stock_levels",
    "title": "Stock Levels",
    "group": "Fulfillment",
    "icon": "📊",
    "desc": "Manage stock levels records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Stock Levels Record Alpha",
      "category": "fulfillment",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Stock Levels."
    }
  },
  {
    "key": "transfers",
    "title": "Stock Transfers",
    "group": "Fulfillment",
    "icon": "🔄",
    "desc": "Manage stock transfers records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Stock Transfers Record Alpha",
      "category": "fulfillment",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Stock Transfers."
    }
  },
  {
    "key": "shipments",
    "title": "Shipments",
    "group": "Fulfillment",
    "icon": "🚚",
    "desc": "Manage shipments records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Shipments Record Alpha",
      "category": "fulfillment",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Shipments."
    }
  },
  {
    "key": "carriers",
    "title": "Carriers",
    "group": "Fulfillment",
    "icon": "✈️",
    "desc": "Manage carriers records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Carriers Record Alpha",
      "category": "fulfillment",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Carriers."
    }
  },
  {
    "key": "returns",
    "title": "Returns (RMA)",
    "group": "Support",
    "icon": "📮",
    "desc": "Manage returns (rma) records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Returns (RMA) Record Alpha",
      "category": "support",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Returns (RMA)."
    }
  },
  {
    "key": "tickets",
    "title": "Support Cases",
    "group": "Support",
    "icon": "🎫",
    "desc": "Manage support cases records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Support Cases Record Alpha",
      "category": "support",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Support Cases."
    }
  },
  {
    "key": "bundles",
    "title": "Bundles",
    "group": "Catalog",
    "icon": "🎁",
    "desc": "Manage bundles records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bundles Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for Bundles."
    }
  },
  {
    "key": "pricing_rules",
    "title": "Pricing Rules",
    "group": "Finance",
    "icon": "💲",
    "desc": "Manage pricing rules records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pricing Rules Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Pricing Rules."
    }
  },
  {
    "key": "taxes",
    "title": "Tax Regions",
    "group": "Finance",
    "icon": "🏛️",
    "desc": "Manage tax regions records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Tax Regions Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Tax Regions."
    }
  },
  {
    "key": "commissions",
    "title": "Commissions",
    "group": "Marketplace",
    "icon": "💰",
    "desc": "Manage commissions records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Commissions Record Alpha",
      "category": "marketplace",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Commissions."
    }
  },
  {
    "key": "affiliates",
    "title": "Affiliates",
    "group": "Marketing",
    "icon": "🔗",
    "desc": "Manage affiliates records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Affiliates Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Affiliates."
    }
  },
  {
    "key": "abandoned",
    "title": "Abandoned Carts",
    "group": "Marketing",
    "icon": "⏳",
    "desc": "Manage abandoned carts records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Abandoned Carts Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Abandoned Carts."
    }
  },
  {
    "key": "media",
    "title": "Media Assets",
    "group": "Catalog",
    "icon": "🖼️",
    "desc": "Manage media assets records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Media Assets Record Alpha",
      "category": "catalog",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Media Assets."
    }
  },
  {
    "key": "seo_meta",
    "title": "SEO Pages",
    "group": "Marketing",
    "icon": "🔎",
    "desc": "Manage seo pages records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SEO Pages Record Alpha",
      "category": "marketing",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for SEO Pages."
    }
  },
  {
    "key": "fraud_flags",
    "title": "Fraud Flags",
    "group": "Risk",
    "icon": "🛡️",
    "desc": "Manage fraud flags records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fraud Flags Record Alpha",
      "category": "risk",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Fraud Flags."
    }
  },
  {
    "key": "notifications",
    "title": "Alerts",
    "group": "Platform",
    "icon": "🔔",
    "desc": "Manage alerts records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Alerts Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Alerts."
    }
  },
  {
    "key": "webhooks",
    "title": "Webhooks",
    "group": "Platform",
    "icon": "🔌",
    "desc": "Manage webhooks records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Webhooks Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Webhooks."
    }
  },
  {
    "key": "reports",
    "title": "Sales Reports",
    "group": "Analytics",
    "icon": "📈",
    "desc": "Manage sales reports records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Sales Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for Sales Reports."
    }
  },
  {
    "key": "settings",
    "title": "Store Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage store config records, workflow status, analytics, and exports inside ShopGrid Commerce Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Store Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for Store Config."
    }
  }
]

MODULE_SPECS = [
    ("products", SQLiteProductRepository, ProductService, build_products_router),
    ("variants", SQLiteProductVariantRepository, ProductVariantService, build_variants_router),
    ("categories", SQLiteCatalogCategoryRepository, CatalogCategoryService, build_categories_router),
    ("brands", SQLiteBrandProfileRepository, BrandProfileService, build_brands_router),
    ("vendors", SQLiteVendorAccountRepository, VendorAccountService, build_vendors_router),
    ("storefronts", SQLiteStorefrontRepository, StorefrontService, build_storefronts_router),
    ("customers", SQLiteShopperProfileRepository, ShopperProfileService, build_customers_router),
    ("addresses", SQLiteAddressBookRepository, AddressBookService, build_addresses_router),
    ("carts", SQLiteShoppingCartRepository, ShoppingCartService, build_carts_router),
    ("wishlists", SQLiteWishlistItemRepository, WishlistItemService, build_wishlists_router),
    ("orders", SQLiteOrderRecordRepository, OrderRecordService, build_orders_router),
    ("order_items", SQLiteOrderLineRepository, OrderLineService, build_order_items_router),
    ("payments", SQLiteOrderPaymentRepository, OrderPaymentService, build_payments_router),
    ("refunds", SQLiteRefundRequestRepository, RefundRequestService, build_refunds_router),
    ("coupons", SQLiteCouponCodeRepository, CouponCodeService, build_coupons_router),
    ("campaigns", SQLitePromoCampaignRepository, PromoCampaignService, build_campaigns_router),
    ("flash_sales", SQLiteFlashSaleRepository, FlashSaleService, build_flash_sales_router),
    ("loyalty", SQLiteLoyaltyLedgerRepository, LoyaltyLedgerService, build_loyalty_router),
    ("reviews", SQLiteProductReviewRepository, ProductReviewService, build_reviews_router),
    ("questions", SQLiteProductQaRepository, ProductQaService, build_questions_router),
    ("warehouses", SQLiteWarehouseRepository, WarehouseService, build_warehouses_router),
    ("stock_levels", SQLiteStockBalanceRepository, StockBalanceService, build_stock_levels_router),
    ("transfers", SQLiteStockTransferRepository, StockTransferService, build_transfers_router),
    ("shipments", SQLiteShipmentOrderRepository, ShipmentOrderService, build_shipments_router),
    ("carriers", SQLiteShippingCarrierRepository, ShippingCarrierService, build_carriers_router),
    ("returns", SQLiteReturnAuthRepository, ReturnAuthService, build_returns_router),
    ("tickets", SQLiteSupportCaseRepository, SupportCaseService, build_tickets_router),
    ("bundles", SQLiteProductBundleRepository, ProductBundleService, build_bundles_router),
    ("pricing_rules", SQLitePricingRuleRepository, PricingRuleService, build_pricing_rules_router),
    ("taxes", SQLiteTaxRegionRepository, TaxRegionService, build_taxes_router),
    ("commissions", SQLiteVendorPayoutRepository, VendorPayoutService, build_commissions_router),
    ("affiliates", SQLiteAffiliateLinkRepository, AffiliateLinkService, build_affiliates_router),
    ("abandoned", SQLiteAbandonedCartRepository, AbandonedCartService, build_abandoned_router),
    ("media", SQLiteProductMediaRepository, ProductMediaService, build_media_router),
    ("seo_meta", SQLiteSeoMetadataRepository, SeoMetadataService, build_seo_meta_router),
    ("fraud_flags", SQLiteFraudReviewRepository, FraudReviewService, build_fraud_flags_router),
    ("notifications", SQLiteShopAlertRepository, ShopAlertService, build_notifications_router),
    ("webhooks", SQLiteShopWebhookRepository, ShopWebhookService, build_webhooks_router),
    ("reports", SQLiteSalesReportRepository, SalesReportService, build_reports_router),
    ("settings", SQLiteStoreSettingRepository, StoreSettingService, build_settings_router),
]


@dataclass
class PlatformContainer:
    db: DatabaseManager
    event_bus: EventBus
    services: dict[str, Any]
    routers: list[Any]


def build_platform_container(db: DatabaseManager, event_bus: EventBus) -> PlatformContainer:
    services: dict[str, Any] = {}
    routers: list[Any] = []
    for key, repo_cls, svc_cls, router_fn in MODULE_SPECS:
        repo = repo_cls(db)
        svc = svc_cls(repo=repo, event_bus=event_bus)
        services[key] = svc
        routers.append(router_fn(svc))
    return PlatformContainer(db=db, event_bus=event_bus, services=services, routers=routers)


def seed_demo_data(services: dict[str, Any]) -> int:
    inserted = 0
    if services["products"].repo.count_items() == 0:
        services["products"].create(ProductCreate(**{'name': 'Products Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Products.'}))
        services["products"].create(ProductCreate(**{'name': 'Products Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Products.'}))
        inserted += 2
    if services["variants"].repo.count_items() == 0:
        services["variants"].create(ProductVariantCreate(**{'name': 'SKU Variants Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for SKU Variants.'}))
        services["variants"].create(ProductVariantCreate(**{'name': 'SKU Variants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for SKU Variants.'}))
        inserted += 2
    if services["categories"].repo.count_items() == 0:
        services["categories"].create(CatalogCategoryCreate(**{'name': 'Categories Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Categories.'}))
        services["categories"].create(CatalogCategoryCreate(**{'name': 'Categories Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Categories.'}))
        inserted += 2
    if services["brands"].repo.count_items() == 0:
        services["brands"].create(BrandProfileCreate(**{'name': 'Brands Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Brands.'}))
        services["brands"].create(BrandProfileCreate(**{'name': 'Brands Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Brands.'}))
        inserted += 2
    if services["vendors"].repo.count_items() == 0:
        services["vendors"].create(VendorAccountCreate(**{'name': 'Vendors Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Vendors.'}))
        services["vendors"].create(VendorAccountCreate(**{'name': 'Vendors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Vendors.'}))
        inserted += 2
    if services["storefronts"].repo.count_items() == 0:
        services["storefronts"].create(StorefrontCreate(**{'name': 'Storefronts Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Storefronts.'}))
        services["storefronts"].create(StorefrontCreate(**{'name': 'Storefronts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Storefronts.'}))
        inserted += 2
    if services["customers"].repo.count_items() == 0:
        services["customers"].create(ShopperProfileCreate(**{'name': 'Customers Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Customers.'}))
        services["customers"].create(ShopperProfileCreate(**{'name': 'Customers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Customers.'}))
        inserted += 2
    if services["addresses"].repo.count_items() == 0:
        services["addresses"].create(AddressBookCreate(**{'name': 'Addresses Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Addresses.'}))
        services["addresses"].create(AddressBookCreate(**{'name': 'Addresses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Addresses.'}))
        inserted += 2
    if services["carts"].repo.count_items() == 0:
        services["carts"].create(ShoppingCartCreate(**{'name': 'Carts Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Carts.'}))
        services["carts"].create(ShoppingCartCreate(**{'name': 'Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Carts.'}))
        inserted += 2
    if services["wishlists"].repo.count_items() == 0:
        services["wishlists"].create(WishlistItemCreate(**{'name': 'Wishlists Record Alpha', 'category': 'crm', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Wishlists.'}))
        services["wishlists"].create(WishlistItemCreate(**{'name': 'Wishlists Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Wishlists.'}))
        inserted += 2
    if services["orders"].repo.count_items() == 0:
        services["orders"].create(OrderRecordCreate(**{'name': 'Orders Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Orders.'}))
        services["orders"].create(OrderRecordCreate(**{'name': 'Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Orders.'}))
        inserted += 2
    if services["order_items"].repo.count_items() == 0:
        services["order_items"].create(OrderLineCreate(**{'name': 'Order Lines Record Alpha', 'category': 'checkout', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Order Lines.'}))
        services["order_items"].create(OrderLineCreate(**{'name': 'Order Lines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Order Lines.'}))
        inserted += 2
    if services["payments"].repo.count_items() == 0:
        services["payments"].create(OrderPaymentCreate(**{'name': 'Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Payments.'}))
        services["payments"].create(OrderPaymentCreate(**{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Payments.'}))
        inserted += 2
    if services["refunds"].repo.count_items() == 0:
        services["refunds"].create(RefundRequestCreate(**{'name': 'Refunds Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Refunds.'}))
        services["refunds"].create(RefundRequestCreate(**{'name': 'Refunds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Refunds.'}))
        inserted += 2
    if services["coupons"].repo.count_items() == 0:
        services["coupons"].create(CouponCodeCreate(**{'name': 'Coupons Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Coupons.'}))
        services["coupons"].create(CouponCodeCreate(**{'name': 'Coupons Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Coupons.'}))
        inserted += 2
    if services["campaigns"].repo.count_items() == 0:
        services["campaigns"].create(PromoCampaignCreate(**{'name': 'Campaigns Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Campaigns.'}))
        services["campaigns"].create(PromoCampaignCreate(**{'name': 'Campaigns Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Campaigns.'}))
        inserted += 2
    if services["flash_sales"].repo.count_items() == 0:
        services["flash_sales"].create(FlashSaleCreate(**{'name': 'Flash Sales Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Flash Sales.'}))
        services["flash_sales"].create(FlashSaleCreate(**{'name': 'Flash Sales Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Flash Sales.'}))
        inserted += 2
    if services["loyalty"].repo.count_items() == 0:
        services["loyalty"].create(LoyaltyLedgerCreate(**{'name': 'Loyalty Points Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Loyalty Points.'}))
        services["loyalty"].create(LoyaltyLedgerCreate(**{'name': 'Loyalty Points Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Loyalty Points.'}))
        inserted += 2
    if services["reviews"].repo.count_items() == 0:
        services["reviews"].create(ProductReviewCreate(**{'name': 'Reviews Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Reviews.'}))
        services["reviews"].create(ProductReviewCreate(**{'name': 'Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Reviews.'}))
        inserted += 2
    if services["questions"].repo.count_items() == 0:
        services["questions"].create(ProductQaCreate(**{'name': 'Product Q&A Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Product Q&A.'}))
        services["questions"].create(ProductQaCreate(**{'name': 'Product Q&A Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Product Q&A.'}))
        inserted += 2
    if services["warehouses"].repo.count_items() == 0:
        services["warehouses"].create(WarehouseCreate(**{'name': 'Warehouses Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Warehouses.'}))
        services["warehouses"].create(WarehouseCreate(**{'name': 'Warehouses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Warehouses.'}))
        inserted += 2
    if services["stock_levels"].repo.count_items() == 0:
        services["stock_levels"].create(StockBalanceCreate(**{'name': 'Stock Levels Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Stock Levels.'}))
        services["stock_levels"].create(StockBalanceCreate(**{'name': 'Stock Levels Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Stock Levels.'}))
        inserted += 2
    if services["transfers"].repo.count_items() == 0:
        services["transfers"].create(StockTransferCreate(**{'name': 'Stock Transfers Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Stock Transfers.'}))
        services["transfers"].create(StockTransferCreate(**{'name': 'Stock Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Stock Transfers.'}))
        inserted += 2
    if services["shipments"].repo.count_items() == 0:
        services["shipments"].create(ShipmentOrderCreate(**{'name': 'Shipments Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Shipments.'}))
        services["shipments"].create(ShipmentOrderCreate(**{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Shipments.'}))
        inserted += 2
    if services["carriers"].repo.count_items() == 0:
        services["carriers"].create(ShippingCarrierCreate(**{'name': 'Carriers Record Alpha', 'category': 'fulfillment', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Carriers.'}))
        services["carriers"].create(ShippingCarrierCreate(**{'name': 'Carriers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Carriers.'}))
        inserted += 2
    if services["returns"].repo.count_items() == 0:
        services["returns"].create(ReturnAuthCreate(**{'name': 'Returns (RMA) Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Returns (RMA).'}))
        services["returns"].create(ReturnAuthCreate(**{'name': 'Returns (RMA) Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Returns (RMA).'}))
        inserted += 2
    if services["tickets"].repo.count_items() == 0:
        services["tickets"].create(SupportCaseCreate(**{'name': 'Support Cases Record Alpha', 'category': 'support', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Support Cases.'}))
        services["tickets"].create(SupportCaseCreate(**{'name': 'Support Cases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Support Cases.'}))
        inserted += 2
    if services["bundles"].repo.count_items() == 0:
        services["bundles"].create(ProductBundleCreate(**{'name': 'Bundles Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Bundles.'}))
        services["bundles"].create(ProductBundleCreate(**{'name': 'Bundles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Bundles.'}))
        inserted += 2
    if services["pricing_rules"].repo.count_items() == 0:
        services["pricing_rules"].create(PricingRuleCreate(**{'name': 'Pricing Rules Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Pricing Rules.'}))
        services["pricing_rules"].create(PricingRuleCreate(**{'name': 'Pricing Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Pricing Rules.'}))
        inserted += 2
    if services["taxes"].repo.count_items() == 0:
        services["taxes"].create(TaxRegionCreate(**{'name': 'Tax Regions Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Tax Regions.'}))
        services["taxes"].create(TaxRegionCreate(**{'name': 'Tax Regions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Tax Regions.'}))
        inserted += 2
    if services["commissions"].repo.count_items() == 0:
        services["commissions"].create(VendorPayoutCreate(**{'name': 'Commissions Record Alpha', 'category': 'marketplace', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Commissions.'}))
        services["commissions"].create(VendorPayoutCreate(**{'name': 'Commissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Commissions.'}))
        inserted += 2
    if services["affiliates"].repo.count_items() == 0:
        services["affiliates"].create(AffiliateLinkCreate(**{'name': 'Affiliates Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Affiliates.'}))
        services["affiliates"].create(AffiliateLinkCreate(**{'name': 'Affiliates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Affiliates.'}))
        inserted += 2
    if services["abandoned"].repo.count_items() == 0:
        services["abandoned"].create(AbandonedCartCreate(**{'name': 'Abandoned Carts Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Abandoned Carts.'}))
        services["abandoned"].create(AbandonedCartCreate(**{'name': 'Abandoned Carts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Abandoned Carts.'}))
        inserted += 2
    if services["media"].repo.count_items() == 0:
        services["media"].create(ProductMediaCreate(**{'name': 'Media Assets Record Alpha', 'category': 'catalog', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Media Assets.'}))
        services["media"].create(ProductMediaCreate(**{'name': 'Media Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Media Assets.'}))
        inserted += 2
    if services["seo_meta"].repo.count_items() == 0:
        services["seo_meta"].create(SeoMetadataCreate(**{'name': 'SEO Pages Record Alpha', 'category': 'marketing', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for SEO Pages.'}))
        services["seo_meta"].create(SeoMetadataCreate(**{'name': 'SEO Pages Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for SEO Pages.'}))
        inserted += 2
    if services["fraud_flags"].repo.count_items() == 0:
        services["fraud_flags"].create(FraudReviewCreate(**{'name': 'Fraud Flags Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Fraud Flags.'}))
        services["fraud_flags"].create(FraudReviewCreate(**{'name': 'Fraud Flags Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Flags.'}))
        inserted += 2
    if services["notifications"].repo.count_items() == 0:
        services["notifications"].create(ShopAlertCreate(**{'name': 'Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Alerts.'}))
        services["notifications"].create(ShopAlertCreate(**{'name': 'Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Alerts.'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(ShopWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'}))
        services["webhooks"].create(ShopWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Webhooks.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(SalesReportCreate(**{'name': 'Sales Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Sales Reports.'}))
        services["reports"].create(SalesReportCreate(**{'name': 'Sales Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Sales Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(StoreSettingCreate(**{'name': 'Store Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Store Config.'}))
        services["settings"].create(StoreSettingCreate(**{'name': 'Store Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Store Config.'}))
        inserted += 2
    return inserted

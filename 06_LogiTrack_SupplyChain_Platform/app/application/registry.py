"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.shipments import FreightShipmentCreate
from app.application.services.shipments import FreightShipmentService
from app.infrastructure.repositories.shipments import SQLiteFreightShipmentRepository
from app.presentation.routers.shipments import build_shipments_router
from app.application.schemas.containers import ContainerUnitCreate
from app.application.services.containers import ContainerUnitService
from app.infrastructure.repositories.containers import SQLiteContainerUnitRepository
from app.presentation.routers.containers import build_containers_router
from app.application.schemas.pallets import PalletLoadCreate
from app.application.services.pallets import PalletLoadService
from app.infrastructure.repositories.pallets import SQLitePalletLoadRepository
from app.presentation.routers.pallets import build_pallets_router
from app.application.schemas.warehouses import HubWarehouseCreate
from app.application.services.warehouses import HubWarehouseService
from app.infrastructure.repositories.warehouses import SQLiteHubWarehouseRepository
from app.presentation.routers.warehouses import build_warehouses_router
from app.application.schemas.docks import LoadingDockCreate
from app.application.services.docks import LoadingDockService
from app.infrastructure.repositories.docks import SQLiteLoadingDockRepository
from app.presentation.routers.docks import build_docks_router
from app.application.schemas.vehicles import FleetVehicleCreate
from app.application.services.vehicles import FleetVehicleService
from app.infrastructure.repositories.vehicles import SQLiteFleetVehicleRepository
from app.presentation.routers.vehicles import build_vehicles_router
from app.application.schemas.trailers import TrailerUnitCreate
from app.application.services.trailers import TrailerUnitService
from app.infrastructure.repositories.trailers import SQLiteTrailerUnitRepository
from app.presentation.routers.trailers import build_trailers_router
from app.application.schemas.drivers import DriverProfileCreate
from app.application.services.drivers import DriverProfileService
from app.infrastructure.repositories.drivers import SQLiteDriverProfileRepository
from app.presentation.routers.drivers import build_drivers_router
from app.application.schemas.routes import TransitRouteCreate
from app.application.services.routes import TransitRouteService
from app.infrastructure.repositories.routes import SQLiteTransitRouteRepository
from app.presentation.routers.routes import build_routes_router
from app.application.schemas.stops import RouteStopCreate
from app.application.services.stops import RouteStopService
from app.infrastructure.repositories.stops import SQLiteRouteStopRepository
from app.presentation.routers.stops import build_stops_router
from app.application.schemas.dispatches import DispatchJobCreate
from app.application.services.dispatches import DispatchJobService
from app.infrastructure.repositories.dispatches import SQLiteDispatchJobRepository
from app.presentation.routers.dispatches import build_dispatches_router
from app.application.schemas.carriers import FreightCarrierCreate
from app.application.services.carriers import FreightCarrierService
from app.infrastructure.repositories.carriers import SQLiteFreightCarrierRepository
from app.presentation.routers.carriers import build_carriers_router
from app.application.schemas.bookings import FreightBookingCreate
from app.application.services.bookings import FreightBookingService
from app.infrastructure.repositories.bookings import SQLiteFreightBookingRepository
from app.presentation.routers.bookings import build_bookings_router
from app.application.schemas.manifests import CargoManifestCreate
from app.application.services.manifests import CargoManifestService
from app.infrastructure.repositories.manifests import SQLiteCargoManifestRepository
from app.presentation.routers.manifests import build_manifests_router
from app.application.schemas.customs import CustomsClearanceCreate
from app.application.services.customs import CustomsClearanceService
from app.infrastructure.repositories.customs import SQLiteCustomsClearanceRepository
from app.presentation.routers.customs import build_customs_router
from app.application.schemas.tariffs import TariffCodeCreate
from app.application.services.tariffs import TariffCodeService
from app.infrastructure.repositories.tariffs import SQLiteTariffCodeRepository
from app.presentation.routers.tariffs import build_tariffs_router
from app.application.schemas.suppliers import SupplyVendorCreate
from app.application.services.suppliers import SupplyVendorService
from app.infrastructure.repositories.suppliers import SQLiteSupplyVendorRepository
from app.presentation.routers.suppliers import build_suppliers_router
from app.application.schemas.purchase_orders import PurchaseOrderCreate
from app.application.services.purchase_orders import PurchaseOrderService
from app.infrastructure.repositories.purchase_orders import SQLitePurchaseOrderRepository
from app.presentation.routers.purchase_orders import build_purchase_orders_router
from app.application.schemas.receipts import GoodsReceiptCreate
from app.application.services.receipts import GoodsReceiptService
from app.infrastructure.repositories.receipts import SQLiteGoodsReceiptRepository
from app.presentation.routers.receipts import build_receipts_router
from app.application.schemas.picks import PickTaskCreate
from app.application.services.picks import PickTaskService
from app.infrastructure.repositories.picks import SQLitePickTaskRepository
from app.presentation.routers.picks import build_picks_router
from app.application.schemas.packs import PackStationCreate
from app.application.services.packs import PackStationService
from app.infrastructure.repositories.packs import SQLitePackStationRepository
from app.presentation.routers.packs import build_packs_router
from app.application.schemas.returns import ReverseLoadCreate
from app.application.services.returns import ReverseLoadService
from app.infrastructure.repositories.returns import SQLiteReverseLoadRepository
from app.presentation.routers.returns import build_returns_router
from app.application.schemas.fuel_logs import FuelEntryCreate
from app.application.services.fuel_logs import FuelEntryService
from app.infrastructure.repositories.fuel_logs import SQLiteFuelEntryRepository
from app.presentation.routers.fuel_logs import build_fuel_logs_router
from app.application.schemas.maintenance import ServiceWorkCreate
from app.application.services.maintenance import ServiceWorkService
from app.infrastructure.repositories.maintenance import SQLiteServiceWorkRepository
from app.presentation.routers.maintenance import build_maintenance_router
from app.application.schemas.inspections import SafetyCheckCreate
from app.application.services.inspections import SafetyCheckService
from app.infrastructure.repositories.inspections import SQLiteSafetyCheckRepository
from app.presentation.routers.inspections import build_inspections_router
from app.application.schemas.incidents import TransitIncidentCreate
from app.application.services.incidents import TransitIncidentService
from app.infrastructure.repositories.incidents import SQLiteTransitIncidentRepository
from app.presentation.routers.incidents import build_incidents_router
from app.application.schemas.cold_chain import TempReadingCreate
from app.application.services.cold_chain import TempReadingService
from app.infrastructure.repositories.cold_chain import SQLiteTempReadingRepository
from app.presentation.routers.cold_chain import build_cold_chain_router
from app.application.schemas.gps_pings import GpsCheckpointCreate
from app.application.services.gps_pings import GpsCheckpointService
from app.infrastructure.repositories.gps_pings import SQLiteGpsCheckpointRepository
from app.presentation.routers.gps_pings import build_gps_pings_router
from app.application.schemas.slas import DeliverySlaCreate
from app.application.services.slas import DeliverySlaService
from app.infrastructure.repositories.slas import SQLiteDeliverySlaRepository
from app.presentation.routers.slas import build_slas_router
from app.application.schemas.claims import DamageClaimCreate
from app.application.services.claims import DamageClaimService
from app.infrastructure.repositories.claims import SQLiteDamageClaimRepository
from app.presentation.routers.claims import build_claims_router
from app.application.schemas.invoices import FreightInvoiceCreate
from app.application.services.invoices import FreightInvoiceService
from app.infrastructure.repositories.invoices import SQLiteFreightInvoiceRepository
from app.presentation.routers.invoices import build_invoices_router
from app.application.schemas.rate_cards import RateCardCreate
from app.application.services.rate_cards import RateCardService
from app.infrastructure.repositories.rate_cards import SQLiteRateCardRepository
from app.presentation.routers.rate_cards import build_rate_cards_router
from app.application.schemas.emissions import CarbonLogCreate
from app.application.services.emissions import CarbonLogService
from app.infrastructure.repositories.emissions import SQLiteCarbonLogRepository
from app.presentation.routers.emissions import build_emissions_router
from app.application.schemas.contracts import CarrierContractCreate
from app.application.services.contracts import CarrierContractService
from app.infrastructure.repositories.contracts import SQLiteCarrierContractRepository
from app.presentation.routers.contracts import build_contracts_router
from app.application.schemas.zones import DeliveryZoneCreate
from app.application.services.zones import DeliveryZoneService
from app.infrastructure.repositories.zones import SQLiteDeliveryZoneRepository
from app.presentation.routers.zones import build_zones_router
from app.application.schemas.audits import SupplyAuditCreate
from app.application.services.audits import SupplyAuditService
from app.infrastructure.repositories.audits import SQLiteSupplyAuditRepository
from app.presentation.routers.audits import build_audits_router
from app.application.schemas.alerts import OpsAlertCreate
from app.application.services.alerts import OpsAlertService
from app.infrastructure.repositories.alerts import SQLiteOpsAlertRepository
from app.presentation.routers.alerts import build_alerts_router
from app.application.schemas.webhooks import TrackWebhookCreate
from app.application.services.webhooks import TrackWebhookService
from app.infrastructure.repositories.webhooks import SQLiteTrackWebhookRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.reports import LogisticsReportCreate
from app.application.services.reports import LogisticsReportService
from app.infrastructure.repositories.reports import SQLiteLogisticsReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import LogiSettingCreate
from app.application.services.settings import LogiSettingService
from app.infrastructure.repositories.settings import SQLiteLogiSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "shipments",
    "title": "Shipments",
    "group": "Freight",
    "icon": "📦",
    "desc": "Manage shipments records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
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
      "category": "freight",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Shipments."
    }
  },
  {
    "key": "containers",
    "title": "Containers",
    "group": "Freight",
    "icon": "🚢",
    "desc": "Manage containers records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Containers Record Alpha",
      "category": "freight",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Containers."
    }
  },
  {
    "key": "pallets",
    "title": "Pallets",
    "group": "Warehouse",
    "icon": "🧱",
    "desc": "Manage pallets records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pallets Record Alpha",
      "category": "warehouse",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Pallets."
    }
  },
  {
    "key": "warehouses",
    "title": "Warehouses",
    "group": "Warehouse",
    "icon": "🏭",
    "desc": "Manage warehouses records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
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
      "category": "warehouse",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Warehouses."
    }
  },
  {
    "key": "docks",
    "title": "Loading Docks",
    "group": "Warehouse",
    "icon": "🚪",
    "desc": "Manage loading docks records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Loading Docks Record Alpha",
      "category": "warehouse",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Loading Docks."
    }
  },
  {
    "key": "vehicles",
    "title": "Fleet Vehicles",
    "group": "Fleet",
    "icon": "🚛",
    "desc": "Manage fleet vehicles records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fleet Vehicles Record Alpha",
      "category": "fleet",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Fleet Vehicles."
    }
  },
  {
    "key": "trailers",
    "title": "Trailers",
    "group": "Fleet",
    "icon": "🚚",
    "desc": "Manage trailers records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Trailers Record Alpha",
      "category": "fleet",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Trailers."
    }
  },
  {
    "key": "drivers",
    "title": "Drivers",
    "group": "Fleet",
    "icon": "🧑‍✈️",
    "desc": "Manage drivers records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Drivers Record Alpha",
      "category": "fleet",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Drivers."
    }
  },
  {
    "key": "routes",
    "title": "Routes",
    "group": "Dispatch",
    "icon": "🗺️",
    "desc": "Manage routes records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Routes Record Alpha",
      "category": "dispatch",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Routes."
    }
  },
  {
    "key": "stops",
    "title": "Route Stops",
    "group": "Dispatch",
    "icon": "📍",
    "desc": "Manage route stops records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Route Stops Record Alpha",
      "category": "dispatch",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Route Stops."
    }
  },
  {
    "key": "dispatches",
    "title": "Dispatches",
    "group": "Dispatch",
    "icon": "📋",
    "desc": "Manage dispatches records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Dispatches Record Alpha",
      "category": "dispatch",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Dispatches."
    }
  },
  {
    "key": "carriers",
    "title": "Carriers",
    "group": "Freight",
    "icon": "✈️",
    "desc": "Manage carriers records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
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
      "category": "freight",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Carriers."
    }
  },
  {
    "key": "bookings",
    "title": "Bookings",
    "group": "Freight",
    "icon": "📅",
    "desc": "Manage bookings records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bookings Record Alpha",
      "category": "freight",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Bookings."
    }
  },
  {
    "key": "manifests",
    "title": "Manifests",
    "group": "Customs",
    "icon": "📑",
    "desc": "Manage manifests records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Manifests Record Alpha",
      "category": "customs",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Manifests."
    }
  },
  {
    "key": "customs",
    "title": "Customs",
    "group": "Customs",
    "icon": "🛃",
    "desc": "Manage customs records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Customs Record Alpha",
      "category": "customs",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Customs."
    }
  },
  {
    "key": "tariffs",
    "title": "Tariff Codes",
    "group": "Customs",
    "icon": "⚖️",
    "desc": "Manage tariff codes records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Tariff Codes Record Alpha",
      "category": "customs",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Tariff Codes."
    }
  },
  {
    "key": "suppliers",
    "title": "Suppliers",
    "group": "Procurement",
    "icon": "🤝",
    "desc": "Manage suppliers records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Suppliers Record Alpha",
      "category": "procurement",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Suppliers."
    }
  },
  {
    "key": "purchase_orders",
    "title": "Purchase Orders",
    "group": "Procurement",
    "icon": "🧾",
    "desc": "Manage purchase orders records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Purchase Orders Record Alpha",
      "category": "procurement",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Purchase Orders."
    }
  },
  {
    "key": "receipts",
    "title": "Goods Receipts",
    "group": "Warehouse",
    "icon": "☑️",
    "desc": "Manage goods receipts records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Goods Receipts Record Alpha",
      "category": "warehouse",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Goods Receipts."
    }
  },
  {
    "key": "picks",
    "title": "Pick Tasks",
    "group": "Warehouse",
    "icon": "🛒",
    "desc": "Manage pick tasks records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pick Tasks Record Alpha",
      "category": "warehouse",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Pick Tasks."
    }
  },
  {
    "key": "packs",
    "title": "Pack Jobs",
    "group": "Warehouse",
    "icon": "📬",
    "desc": "Manage pack jobs records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pack Jobs Record Alpha",
      "category": "warehouse",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Pack Jobs."
    }
  },
  {
    "key": "returns",
    "title": "Reverse Logistics",
    "group": "Freight",
    "icon": "↩️",
    "desc": "Manage reverse logistics records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reverse Logistics Record Alpha",
      "category": "freight",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Reverse Logistics."
    }
  },
  {
    "key": "fuel_logs",
    "title": "Fuel Logs",
    "group": "Fleet",
    "icon": "⛽",
    "desc": "Manage fuel logs records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fuel Logs Record Alpha",
      "category": "fleet",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Fuel Logs."
    }
  },
  {
    "key": "maintenance",
    "title": "Maintenance",
    "group": "Fleet",
    "icon": "🔧",
    "desc": "Manage maintenance records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Maintenance Record Alpha",
      "category": "fleet",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Maintenance."
    }
  },
  {
    "key": "inspections",
    "title": "Inspections",
    "group": "Compliance",
    "icon": "🔍",
    "desc": "Manage inspections records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Inspections Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Inspections."
    }
  },
  {
    "key": "incidents",
    "title": "Incidents",
    "group": "Compliance",
    "icon": "🚨",
    "desc": "Manage incidents records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Incidents Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Incidents."
    }
  },
  {
    "key": "cold_chain",
    "title": "Cold Chain",
    "group": "Telemetry",
    "icon": "❄️",
    "desc": "Manage cold chain records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Cold Chain Record Alpha",
      "category": "telemetry",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Cold Chain."
    }
  },
  {
    "key": "gps_pings",
    "title": "GPS Pings",
    "group": "Telemetry",
    "icon": "📡",
    "desc": "Manage gps pings records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "GPS Pings Record Alpha",
      "category": "telemetry",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for GPS Pings."
    }
  },
  {
    "key": "slas",
    "title": "Delivery SLAs",
    "group": "Quality",
    "icon": "⏱️",
    "desc": "Manage delivery slas records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Delivery SLAs Record Alpha",
      "category": "quality",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Delivery SLAs."
    }
  },
  {
    "key": "claims",
    "title": "Damage Claims",
    "group": "Finance",
    "icon": "⚠️",
    "desc": "Manage damage claims records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Damage Claims Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Damage Claims."
    }
  },
  {
    "key": "invoices",
    "title": "Freight Billing",
    "group": "Finance",
    "icon": "💰",
    "desc": "Manage freight billing records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Freight Billing Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Freight Billing."
    }
  },
  {
    "key": "rate_cards",
    "title": "Rate Cards",
    "group": "Finance",
    "icon": "💲",
    "desc": "Manage rate cards records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Rate Cards Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Rate Cards."
    }
  },
  {
    "key": "emissions",
    "title": "Carbon Footprint",
    "group": "Sustainability",
    "icon": "🌱",
    "desc": "Manage carbon footprint records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Carbon Footprint Record Alpha",
      "category": "sustainability",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Carbon Footprint."
    }
  },
  {
    "key": "contracts",
    "title": "Contracts",
    "group": "Procurement",
    "icon": "📜",
    "desc": "Manage contracts records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Contracts Record Alpha",
      "category": "procurement",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Contracts."
    }
  },
  {
    "key": "zones",
    "title": "Zones",
    "group": "Dispatch",
    "icon": "🧭",
    "desc": "Manage zones records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Zones Record Alpha",
      "category": "dispatch",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Zones."
    }
  },
  {
    "key": "audits",
    "title": "Audits",
    "group": "Compliance",
    "icon": "📝",
    "desc": "Manage audits records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Audits Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Audits."
    }
  },
  {
    "key": "alerts",
    "title": "Ops Alerts",
    "group": "Platform",
    "icon": "🔔",
    "desc": "Manage ops alerts records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Ops Alerts Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Ops Alerts."
    }
  },
  {
    "key": "webhooks",
    "title": "Webhooks",
    "group": "Platform",
    "icon": "🔌",
    "desc": "Manage webhooks records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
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
    "title": "Reports",
    "group": "Analytics",
    "icon": "📊",
    "desc": "Manage reports records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for Reports."
    }
  },
  {
    "key": "settings",
    "title": "Platform Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage platform config records, workflow status, analytics, and exports inside LogiTrack SupplyChain Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Platform Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for Platform Config."
    }
  }
]

MODULE_SPECS = [
    ("shipments", SQLiteFreightShipmentRepository, FreightShipmentService, build_shipments_router),
    ("containers", SQLiteContainerUnitRepository, ContainerUnitService, build_containers_router),
    ("pallets", SQLitePalletLoadRepository, PalletLoadService, build_pallets_router),
    ("warehouses", SQLiteHubWarehouseRepository, HubWarehouseService, build_warehouses_router),
    ("docks", SQLiteLoadingDockRepository, LoadingDockService, build_docks_router),
    ("vehicles", SQLiteFleetVehicleRepository, FleetVehicleService, build_vehicles_router),
    ("trailers", SQLiteTrailerUnitRepository, TrailerUnitService, build_trailers_router),
    ("drivers", SQLiteDriverProfileRepository, DriverProfileService, build_drivers_router),
    ("routes", SQLiteTransitRouteRepository, TransitRouteService, build_routes_router),
    ("stops", SQLiteRouteStopRepository, RouteStopService, build_stops_router),
    ("dispatches", SQLiteDispatchJobRepository, DispatchJobService, build_dispatches_router),
    ("carriers", SQLiteFreightCarrierRepository, FreightCarrierService, build_carriers_router),
    ("bookings", SQLiteFreightBookingRepository, FreightBookingService, build_bookings_router),
    ("manifests", SQLiteCargoManifestRepository, CargoManifestService, build_manifests_router),
    ("customs", SQLiteCustomsClearanceRepository, CustomsClearanceService, build_customs_router),
    ("tariffs", SQLiteTariffCodeRepository, TariffCodeService, build_tariffs_router),
    ("suppliers", SQLiteSupplyVendorRepository, SupplyVendorService, build_suppliers_router),
    ("purchase_orders", SQLitePurchaseOrderRepository, PurchaseOrderService, build_purchase_orders_router),
    ("receipts", SQLiteGoodsReceiptRepository, GoodsReceiptService, build_receipts_router),
    ("picks", SQLitePickTaskRepository, PickTaskService, build_picks_router),
    ("packs", SQLitePackStationRepository, PackStationService, build_packs_router),
    ("returns", SQLiteReverseLoadRepository, ReverseLoadService, build_returns_router),
    ("fuel_logs", SQLiteFuelEntryRepository, FuelEntryService, build_fuel_logs_router),
    ("maintenance", SQLiteServiceWorkRepository, ServiceWorkService, build_maintenance_router),
    ("inspections", SQLiteSafetyCheckRepository, SafetyCheckService, build_inspections_router),
    ("incidents", SQLiteTransitIncidentRepository, TransitIncidentService, build_incidents_router),
    ("cold_chain", SQLiteTempReadingRepository, TempReadingService, build_cold_chain_router),
    ("gps_pings", SQLiteGpsCheckpointRepository, GpsCheckpointService, build_gps_pings_router),
    ("slas", SQLiteDeliverySlaRepository, DeliverySlaService, build_slas_router),
    ("claims", SQLiteDamageClaimRepository, DamageClaimService, build_claims_router),
    ("invoices", SQLiteFreightInvoiceRepository, FreightInvoiceService, build_invoices_router),
    ("rate_cards", SQLiteRateCardRepository, RateCardService, build_rate_cards_router),
    ("emissions", SQLiteCarbonLogRepository, CarbonLogService, build_emissions_router),
    ("contracts", SQLiteCarrierContractRepository, CarrierContractService, build_contracts_router),
    ("zones", SQLiteDeliveryZoneRepository, DeliveryZoneService, build_zones_router),
    ("audits", SQLiteSupplyAuditRepository, SupplyAuditService, build_audits_router),
    ("alerts", SQLiteOpsAlertRepository, OpsAlertService, build_alerts_router),
    ("webhooks", SQLiteTrackWebhookRepository, TrackWebhookService, build_webhooks_router),
    ("reports", SQLiteLogisticsReportRepository, LogisticsReportService, build_reports_router),
    ("settings", SQLiteLogiSettingRepository, LogiSettingService, build_settings_router),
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
    if services["shipments"].repo.count_items() == 0:
        services["shipments"].create(FreightShipmentCreate(**{'name': 'Shipments Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Shipments.'}))
        services["shipments"].create(FreightShipmentCreate(**{'name': 'Shipments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Shipments.'}))
        inserted += 2
    if services["containers"].repo.count_items() == 0:
        services["containers"].create(ContainerUnitCreate(**{'name': 'Containers Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Containers.'}))
        services["containers"].create(ContainerUnitCreate(**{'name': 'Containers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Containers.'}))
        inserted += 2
    if services["pallets"].repo.count_items() == 0:
        services["pallets"].create(PalletLoadCreate(**{'name': 'Pallets Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Pallets.'}))
        services["pallets"].create(PalletLoadCreate(**{'name': 'Pallets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Pallets.'}))
        inserted += 2
    if services["warehouses"].repo.count_items() == 0:
        services["warehouses"].create(HubWarehouseCreate(**{'name': 'Warehouses Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Warehouses.'}))
        services["warehouses"].create(HubWarehouseCreate(**{'name': 'Warehouses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Warehouses.'}))
        inserted += 2
    if services["docks"].repo.count_items() == 0:
        services["docks"].create(LoadingDockCreate(**{'name': 'Loading Docks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Loading Docks.'}))
        services["docks"].create(LoadingDockCreate(**{'name': 'Loading Docks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Loading Docks.'}))
        inserted += 2
    if services["vehicles"].repo.count_items() == 0:
        services["vehicles"].create(FleetVehicleCreate(**{'name': 'Fleet Vehicles Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Fleet Vehicles.'}))
        services["vehicles"].create(FleetVehicleCreate(**{'name': 'Fleet Vehicles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Fleet Vehicles.'}))
        inserted += 2
    if services["trailers"].repo.count_items() == 0:
        services["trailers"].create(TrailerUnitCreate(**{'name': 'Trailers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Trailers.'}))
        services["trailers"].create(TrailerUnitCreate(**{'name': 'Trailers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Trailers.'}))
        inserted += 2
    if services["drivers"].repo.count_items() == 0:
        services["drivers"].create(DriverProfileCreate(**{'name': 'Drivers Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Drivers.'}))
        services["drivers"].create(DriverProfileCreate(**{'name': 'Drivers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Drivers.'}))
        inserted += 2
    if services["routes"].repo.count_items() == 0:
        services["routes"].create(TransitRouteCreate(**{'name': 'Routes Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Routes.'}))
        services["routes"].create(TransitRouteCreate(**{'name': 'Routes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Routes.'}))
        inserted += 2
    if services["stops"].repo.count_items() == 0:
        services["stops"].create(RouteStopCreate(**{'name': 'Route Stops Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Route Stops.'}))
        services["stops"].create(RouteStopCreate(**{'name': 'Route Stops Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Route Stops.'}))
        inserted += 2
    if services["dispatches"].repo.count_items() == 0:
        services["dispatches"].create(DispatchJobCreate(**{'name': 'Dispatches Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Dispatches.'}))
        services["dispatches"].create(DispatchJobCreate(**{'name': 'Dispatches Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Dispatches.'}))
        inserted += 2
    if services["carriers"].repo.count_items() == 0:
        services["carriers"].create(FreightCarrierCreate(**{'name': 'Carriers Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Carriers.'}))
        services["carriers"].create(FreightCarrierCreate(**{'name': 'Carriers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Carriers.'}))
        inserted += 2
    if services["bookings"].repo.count_items() == 0:
        services["bookings"].create(FreightBookingCreate(**{'name': 'Bookings Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Bookings.'}))
        services["bookings"].create(FreightBookingCreate(**{'name': 'Bookings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Bookings.'}))
        inserted += 2
    if services["manifests"].repo.count_items() == 0:
        services["manifests"].create(CargoManifestCreate(**{'name': 'Manifests Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Manifests.'}))
        services["manifests"].create(CargoManifestCreate(**{'name': 'Manifests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Manifests.'}))
        inserted += 2
    if services["customs"].repo.count_items() == 0:
        services["customs"].create(CustomsClearanceCreate(**{'name': 'Customs Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Customs.'}))
        services["customs"].create(CustomsClearanceCreate(**{'name': 'Customs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Customs.'}))
        inserted += 2
    if services["tariffs"].repo.count_items() == 0:
        services["tariffs"].create(TariffCodeCreate(**{'name': 'Tariff Codes Record Alpha', 'category': 'customs', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Tariff Codes.'}))
        services["tariffs"].create(TariffCodeCreate(**{'name': 'Tariff Codes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Tariff Codes.'}))
        inserted += 2
    if services["suppliers"].repo.count_items() == 0:
        services["suppliers"].create(SupplyVendorCreate(**{'name': 'Suppliers Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Suppliers.'}))
        services["suppliers"].create(SupplyVendorCreate(**{'name': 'Suppliers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Suppliers.'}))
        inserted += 2
    if services["purchase_orders"].repo.count_items() == 0:
        services["purchase_orders"].create(PurchaseOrderCreate(**{'name': 'Purchase Orders Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Purchase Orders.'}))
        services["purchase_orders"].create(PurchaseOrderCreate(**{'name': 'Purchase Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Purchase Orders.'}))
        inserted += 2
    if services["receipts"].repo.count_items() == 0:
        services["receipts"].create(GoodsReceiptCreate(**{'name': 'Goods Receipts Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Goods Receipts.'}))
        services["receipts"].create(GoodsReceiptCreate(**{'name': 'Goods Receipts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Goods Receipts.'}))
        inserted += 2
    if services["picks"].repo.count_items() == 0:
        services["picks"].create(PickTaskCreate(**{'name': 'Pick Tasks Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Pick Tasks.'}))
        services["picks"].create(PickTaskCreate(**{'name': 'Pick Tasks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Pick Tasks.'}))
        inserted += 2
    if services["packs"].repo.count_items() == 0:
        services["packs"].create(PackStationCreate(**{'name': 'Pack Jobs Record Alpha', 'category': 'warehouse', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Pack Jobs.'}))
        services["packs"].create(PackStationCreate(**{'name': 'Pack Jobs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Pack Jobs.'}))
        inserted += 2
    if services["returns"].repo.count_items() == 0:
        services["returns"].create(ReverseLoadCreate(**{'name': 'Reverse Logistics Record Alpha', 'category': 'freight', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Reverse Logistics.'}))
        services["returns"].create(ReverseLoadCreate(**{'name': 'Reverse Logistics Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Reverse Logistics.'}))
        inserted += 2
    if services["fuel_logs"].repo.count_items() == 0:
        services["fuel_logs"].create(FuelEntryCreate(**{'name': 'Fuel Logs Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Fuel Logs.'}))
        services["fuel_logs"].create(FuelEntryCreate(**{'name': 'Fuel Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Fuel Logs.'}))
        inserted += 2
    if services["maintenance"].repo.count_items() == 0:
        services["maintenance"].create(ServiceWorkCreate(**{'name': 'Maintenance Record Alpha', 'category': 'fleet', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Maintenance.'}))
        services["maintenance"].create(ServiceWorkCreate(**{'name': 'Maintenance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Maintenance.'}))
        inserted += 2
    if services["inspections"].repo.count_items() == 0:
        services["inspections"].create(SafetyCheckCreate(**{'name': 'Inspections Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}))
        services["inspections"].create(SafetyCheckCreate(**{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'}))
        inserted += 2
    if services["incidents"].repo.count_items() == 0:
        services["incidents"].create(TransitIncidentCreate(**{'name': 'Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Incidents.'}))
        services["incidents"].create(TransitIncidentCreate(**{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Incidents.'}))
        inserted += 2
    if services["cold_chain"].repo.count_items() == 0:
        services["cold_chain"].create(TempReadingCreate(**{'name': 'Cold Chain Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Cold Chain.'}))
        services["cold_chain"].create(TempReadingCreate(**{'name': 'Cold Chain Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Cold Chain.'}))
        inserted += 2
    if services["gps_pings"].repo.count_items() == 0:
        services["gps_pings"].create(GpsCheckpointCreate(**{'name': 'GPS Pings Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for GPS Pings.'}))
        services["gps_pings"].create(GpsCheckpointCreate(**{'name': 'GPS Pings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for GPS Pings.'}))
        inserted += 2
    if services["slas"].repo.count_items() == 0:
        services["slas"].create(DeliverySlaCreate(**{'name': 'Delivery SLAs Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Delivery SLAs.'}))
        services["slas"].create(DeliverySlaCreate(**{'name': 'Delivery SLAs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Delivery SLAs.'}))
        inserted += 2
    if services["claims"].repo.count_items() == 0:
        services["claims"].create(DamageClaimCreate(**{'name': 'Damage Claims Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Damage Claims.'}))
        services["claims"].create(DamageClaimCreate(**{'name': 'Damage Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Damage Claims.'}))
        inserted += 2
    if services["invoices"].repo.count_items() == 0:
        services["invoices"].create(FreightInvoiceCreate(**{'name': 'Freight Billing Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Freight Billing.'}))
        services["invoices"].create(FreightInvoiceCreate(**{'name': 'Freight Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Freight Billing.'}))
        inserted += 2
    if services["rate_cards"].repo.count_items() == 0:
        services["rate_cards"].create(RateCardCreate(**{'name': 'Rate Cards Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Rate Cards.'}))
        services["rate_cards"].create(RateCardCreate(**{'name': 'Rate Cards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Rate Cards.'}))
        inserted += 2
    if services["emissions"].repo.count_items() == 0:
        services["emissions"].create(CarbonLogCreate(**{'name': 'Carbon Footprint Record Alpha', 'category': 'sustainability', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Carbon Footprint.'}))
        services["emissions"].create(CarbonLogCreate(**{'name': 'Carbon Footprint Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Carbon Footprint.'}))
        inserted += 2
    if services["contracts"].repo.count_items() == 0:
        services["contracts"].create(CarrierContractCreate(**{'name': 'Contracts Record Alpha', 'category': 'procurement', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Contracts.'}))
        services["contracts"].create(CarrierContractCreate(**{'name': 'Contracts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Contracts.'}))
        inserted += 2
    if services["zones"].repo.count_items() == 0:
        services["zones"].create(DeliveryZoneCreate(**{'name': 'Zones Record Alpha', 'category': 'dispatch', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Zones.'}))
        services["zones"].create(DeliveryZoneCreate(**{'name': 'Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Zones.'}))
        inserted += 2
    if services["audits"].repo.count_items() == 0:
        services["audits"].create(SupplyAuditCreate(**{'name': 'Audits Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audits.'}))
        services["audits"].create(SupplyAuditCreate(**{'name': 'Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Audits.'}))
        inserted += 2
    if services["alerts"].repo.count_items() == 0:
        services["alerts"].create(OpsAlertCreate(**{'name': 'Ops Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Ops Alerts.'}))
        services["alerts"].create(OpsAlertCreate(**{'name': 'Ops Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Ops Alerts.'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(TrackWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Webhooks.'}))
        services["webhooks"].create(TrackWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Webhooks.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(LogisticsReportCreate(**{'name': 'Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Reports.'}))
        services["reports"].create(LogisticsReportCreate(**{'name': 'Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(LogiSettingCreate(**{'name': 'Platform Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Platform Config.'}))
        services["settings"].create(LogiSettingCreate(**{'name': 'Platform Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Platform Config.'}))
        inserted += 2
    return inserted

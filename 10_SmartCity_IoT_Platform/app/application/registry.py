"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.sensors import IotSensorCreate
from app.application.services.sensors import IotSensorService
from app.infrastructure.repositories.sensors import SQLiteIotSensorRepository
from app.presentation.routers.sensors import build_sensors_router
from app.application.schemas.gateways import EdgeGatewayCreate
from app.application.services.gateways import EdgeGatewayService
from app.infrastructure.repositories.gateways import SQLiteEdgeGatewayRepository
from app.presentation.routers.gateways import build_gateways_router
from app.application.schemas.districts import CityDistrictCreate
from app.application.services.districts import CityDistrictService
from app.infrastructure.repositories.districts import SQLiteCityDistrictRepository
from app.presentation.routers.districts import build_districts_router
from app.application.schemas.traffic import TrafficFlowCreate
from app.application.services.traffic import TrafficFlowService
from app.infrastructure.repositories.traffic import SQLiteTrafficFlowRepository
from app.presentation.routers.traffic import build_traffic_router
from app.application.schemas.intersections import IntersectionCreate
from app.application.services.intersections import IntersectionService
from app.infrastructure.repositories.intersections import SQLiteIntersectionRepository
from app.presentation.routers.intersections import build_intersections_router
from app.application.schemas.signals import SignalTimingCreate
from app.application.services.signals import SignalTimingService
from app.infrastructure.repositories.signals import SQLiteSignalTimingRepository
from app.presentation.routers.signals import build_signals_router
from app.application.schemas.parking import ParkingLotCreate
from app.application.services.parking import ParkingLotService
from app.infrastructure.repositories.parking import SQLiteParkingLotRepository
from app.presentation.routers.parking import build_parking_router
from app.application.schemas.ev_chargers import EvChargerCreate
from app.application.services.ev_chargers import EvChargerService
from app.infrastructure.repositories.ev_chargers import SQLiteEvChargerRepository
from app.presentation.routers.ev_chargers import build_ev_chargers_router
from app.application.schemas.transit_buses import TransitBusCreate
from app.application.services.transit_buses import TransitBusService
from app.infrastructure.repositories.transit_buses import SQLiteTransitBusRepository
from app.presentation.routers.transit_buses import build_transit_buses_router
from app.application.schemas.metro_lines import MetroLineCreate
from app.application.services.metro_lines import MetroLineService
from app.infrastructure.repositories.metro_lines import SQLiteMetroLineRepository
from app.presentation.routers.metro_lines import build_metro_lines_router
from app.application.schemas.stations import TransitStationCreate
from app.application.services.stations import TransitStationService
from app.infrastructure.repositories.stations import SQLiteTransitStationRepository
from app.presentation.routers.stations import build_stations_router
from app.application.schemas.bike_shares import BikeDockCreate
from app.application.services.bike_shares import BikeDockService
from app.infrastructure.repositories.bike_shares import SQLiteBikeDockRepository
from app.presentation.routers.bike_shares import build_bike_shares_router
from app.application.schemas.air_quality import AqiReadingCreate
from app.application.services.air_quality import AqiReadingService
from app.infrastructure.repositories.air_quality import SQLiteAqiReadingRepository
from app.presentation.routers.air_quality import build_air_quality_router
from app.application.schemas.noise_levels import NoiseMeterCreate
from app.application.services.noise_levels import NoiseMeterService
from app.infrastructure.repositories.noise_levels import SQLiteNoiseMeterRepository
from app.presentation.routers.noise_levels import build_noise_levels_router
from app.application.schemas.weather import WeatherNodeCreate
from app.application.services.weather import WeatherNodeService
from app.infrastructure.repositories.weather import SQLiteWeatherNodeRepository
from app.presentation.routers.weather import build_weather_router
from app.application.schemas.water_grid import WaterMeterCreate
from app.application.services.water_grid import WaterMeterService
from app.infrastructure.repositories.water_grid import SQLiteWaterMeterRepository
from app.presentation.routers.water_grid import build_water_grid_router
from app.application.schemas.reservoirs import ReservoirLevelCreate
from app.application.services.reservoirs import ReservoirLevelService
from app.infrastructure.repositories.reservoirs import SQLiteReservoirLevelRepository
from app.presentation.routers.reservoirs import build_reservoirs_router
from app.application.schemas.power_grid import GridSubstationCreate
from app.application.services.power_grid import GridSubstationService
from app.infrastructure.repositories.power_grid import SQLiteGridSubstationRepository
from app.presentation.routers.power_grid import build_power_grid_router
from app.application.schemas.solar_farms import SolarArrayCreate
from app.application.services.solar_farms import SolarArrayService
from app.infrastructure.repositories.solar_farms import SQLiteSolarArrayRepository
from app.presentation.routers.solar_farms import build_solar_farms_router
from app.application.schemas.streetlights import SmartLightCreate
from app.application.services.streetlights import SmartLightService
from app.infrastructure.repositories.streetlights import SQLiteSmartLightRepository
from app.presentation.routers.streetlights import build_streetlights_router
from app.application.schemas.waste_bins import WasteBinCreate
from app.application.services.waste_bins import WasteBinService
from app.infrastructure.repositories.waste_bins import SQLiteWasteBinRepository
from app.presentation.routers.waste_bins import build_waste_bins_router
from app.application.schemas.collection import WasteRouteCreate
from app.application.services.collection import WasteRouteService
from app.infrastructure.repositories.collection import SQLiteWasteRouteRepository
from app.presentation.routers.collection import build_collection_router
from app.application.schemas.cameras import TrafficCamCreate
from app.application.services.cameras import TrafficCamService
from app.infrastructure.repositories.cameras import SQLiteTrafficCamRepository
from app.presentation.routers.cameras import build_cameras_router
from app.application.schemas.emergencies import CityEmergencyCreate
from app.application.services.emergencies import CityEmergencyService
from app.infrastructure.repositories.emergencies import SQLiteCityEmergencyRepository
from app.presentation.routers.emergencies import build_emergencies_router
from app.application.schemas.hydrants import FireHydrantCreate
from app.application.services.hydrants import FireHydrantService
from app.infrastructure.repositories.hydrants import SQLiteFireHydrantRepository
from app.presentation.routers.hydrants import build_hydrants_router
from app.application.schemas.shelters import PublicShelterCreate
from app.application.services.shelters import PublicShelterService
from app.infrastructure.repositories.shelters import SQLitePublicShelterRepository
from app.presentation.routers.shelters import build_shelters_router
from app.application.schemas.parks import PublicParkCreate
from app.application.services.parks import PublicParkService
from app.infrastructure.repositories.parks import SQLitePublicParkRepository
from app.presentation.routers.parks import build_parks_router
from app.application.schemas.permits import CityPermitCreate
from app.application.services.permits import CityPermitService
from app.infrastructure.repositories.permits import SQLiteCityPermitRepository
from app.presentation.routers.permits import build_permits_router
from app.application.schemas.complaints import CitizenTicketCreate
from app.application.services.complaints import CitizenTicketService
from app.infrastructure.repositories.complaints import SQLiteCitizenTicketRepository
from app.presentation.routers.complaints import build_complaints_router
from app.application.schemas.inspections import SiteInspectionCreate
from app.application.services.inspections import SiteInspectionService
from app.infrastructure.repositories.inspections import SQLiteSiteInspectionRepository
from app.presentation.routers.inspections import build_inspections_router
from app.application.schemas.maintenance import CrewWorkOrderCreate
from app.application.services.maintenance import CrewWorkOrderService
from app.infrastructure.repositories.maintenance import SQLiteCrewWorkOrderRepository
from app.presentation.routers.maintenance import build_maintenance_router
from app.application.schemas.budgets import DeptBudgetCreate
from app.application.services.budgets import DeptBudgetService
from app.infrastructure.repositories.budgets import SQLiteDeptBudgetRepository
from app.presentation.routers.budgets import build_budgets_router
from app.application.schemas.emissions import CityCarbonCreate
from app.application.services.emissions import CityCarbonService
from app.infrastructure.repositories.emissions import SQLiteCityCarbonRepository
from app.presentation.routers.emissions import build_emissions_router
from app.application.schemas.flood_alerts import FloodSensorCreate
from app.application.services.flood_alerts import FloodSensorService
from app.infrastructure.repositories.flood_alerts import SQLiteFloodSensorRepository
from app.presentation.routers.flood_alerts import build_flood_alerts_router
from app.application.schemas.bridges import BridgeHealthCreate
from app.application.services.bridges import BridgeHealthService
from app.infrastructure.repositories.bridges import SQLiteBridgeHealthRepository
from app.presentation.routers.bridges import build_bridges_router
from app.application.schemas.buildings import SmartBuildingCreate
from app.application.services.buildings import SmartBuildingService
from app.infrastructure.repositories.buildings import SQLiteSmartBuildingRepository
from app.presentation.routers.buildings import build_buildings_router
from app.application.schemas.webhooks import CityWebhookCreate
from app.application.services.webhooks import CityWebhookService
from app.infrastructure.repositories.webhooks import SQLiteCityWebhookRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.alerts import CityAlertCreate
from app.application.services.alerts import CityAlertService
from app.infrastructure.repositories.alerts import SQLiteCityAlertRepository
from app.presentation.routers.alerts import build_alerts_router
from app.application.schemas.reports import CityReportCreate
from app.application.services.reports import CityReportService
from app.infrastructure.repositories.reports import SQLiteCityReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import CitySettingCreate
from app.application.services.settings import CitySettingService
from app.infrastructure.repositories.settings import SQLiteCitySettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "sensors",
    "title": "IoT Sensors",
    "group": "Telemetry",
    "icon": "📡",
    "desc": "Manage iot sensors records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "IoT Sensors Record Alpha",
      "category": "telemetry",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for IoT Sensors."
    }
  },
  {
    "key": "gateways",
    "title": "Edge Gateways",
    "group": "Telemetry",
    "icon": "📶",
    "desc": "Manage edge gateways records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Edge Gateways Record Alpha",
      "category": "telemetry",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Edge Gateways."
    }
  },
  {
    "key": "districts",
    "title": "City Districts",
    "group": "City",
    "icon": "🗺️",
    "desc": "Manage city districts records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Districts Record Alpha",
      "category": "city",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for City Districts."
    }
  },
  {
    "key": "traffic",
    "title": "Traffic Flow",
    "group": "Mobility",
    "icon": "🚦",
    "desc": "Manage traffic flow records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Traffic Flow Record Alpha",
      "category": "mobility",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Traffic Flow."
    }
  },
  {
    "key": "intersections",
    "title": "Intersections",
    "group": "Mobility",
    "icon": "🛣️",
    "desc": "Manage intersections records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Intersections Record Alpha",
      "category": "mobility",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Intersections."
    }
  },
  {
    "key": "signals",
    "title": "Signal Timing",
    "group": "Mobility",
    "icon": "🟢",
    "desc": "Manage signal timing records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Signal Timing Record Alpha",
      "category": "mobility",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Signal Timing."
    }
  },
  {
    "key": "parking",
    "title": "Smart Parking",
    "group": "Mobility",
    "icon": "🅿️",
    "desc": "Manage smart parking records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Smart Parking Record Alpha",
      "category": "mobility",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Smart Parking."
    }
  },
  {
    "key": "ev_chargers",
    "title": "EV Chargers",
    "group": "Mobility",
    "icon": "🔌",
    "desc": "Manage ev chargers records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "EV Chargers Record Alpha",
      "category": "mobility",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for EV Chargers."
    }
  },
  {
    "key": "transit_buses",
    "title": "City Buses",
    "group": "Transit",
    "icon": "🚌",
    "desc": "Manage city buses records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Buses Record Alpha",
      "category": "transit",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for City Buses."
    }
  },
  {
    "key": "metro_lines",
    "title": "Metro Lines",
    "group": "Transit",
    "icon": "🚇",
    "desc": "Manage metro lines records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Metro Lines Record Alpha",
      "category": "transit",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Metro Lines."
    }
  },
  {
    "key": "stations",
    "title": "Stations",
    "group": "Transit",
    "icon": "🚉",
    "desc": "Manage stations records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Stations Record Alpha",
      "category": "transit",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Stations."
    }
  },
  {
    "key": "bike_shares",
    "title": "Bike Sharing",
    "group": "Transit",
    "icon": "🚲",
    "desc": "Manage bike sharing records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bike Sharing Record Alpha",
      "category": "transit",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Bike Sharing."
    }
  },
  {
    "key": "air_quality",
    "title": "Air Quality",
    "group": "Environment",
    "icon": "🍃",
    "desc": "Manage air quality records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Air Quality Record Alpha",
      "category": "environment",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Air Quality."
    }
  },
  {
    "key": "noise_levels",
    "title": "Noise Levels",
    "group": "Environment",
    "icon": "🔊",
    "desc": "Manage noise levels records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Noise Levels Record Alpha",
      "category": "environment",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Noise Levels."
    }
  },
  {
    "key": "weather",
    "title": "Weather Nodes",
    "group": "Environment",
    "icon": "🌤️",
    "desc": "Manage weather nodes records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Weather Nodes Record Alpha",
      "category": "environment",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Weather Nodes."
    }
  },
  {
    "key": "water_grid",
    "title": "Water Grid",
    "group": "Utilities",
    "icon": "💧",
    "desc": "Manage water grid records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Water Grid Record Alpha",
      "category": "utilities",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Water Grid."
    }
  },
  {
    "key": "reservoirs",
    "title": "Reservoirs",
    "group": "Utilities",
    "icon": "🏞️",
    "desc": "Manage reservoirs records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reservoirs Record Alpha",
      "category": "utilities",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Reservoirs."
    }
  },
  {
    "key": "power_grid",
    "title": "Power Grid",
    "group": "Utilities",
    "icon": "⚡",
    "desc": "Manage power grid records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Power Grid Record Alpha",
      "category": "utilities",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Power Grid."
    }
  },
  {
    "key": "solar_farms",
    "title": "Solar Arrays",
    "group": "Utilities",
    "icon": "☀️",
    "desc": "Manage solar arrays records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Solar Arrays Record Alpha",
      "category": "utilities",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Solar Arrays."
    }
  },
  {
    "key": "streetlights",
    "title": "Streetlights",
    "group": "Utilities",
    "icon": "💡",
    "desc": "Manage streetlights records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Streetlights Record Alpha",
      "category": "utilities",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Streetlights."
    }
  },
  {
    "key": "waste_bins",
    "title": "Waste Bins",
    "group": "Sanitation",
    "icon": "🗑️",
    "desc": "Manage waste bins records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Waste Bins Record Alpha",
      "category": "sanitation",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Waste Bins."
    }
  },
  {
    "key": "collection",
    "title": "Waste Routes",
    "group": "Sanitation",
    "icon": "🚛",
    "desc": "Manage waste routes records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Waste Routes Record Alpha",
      "category": "sanitation",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Waste Routes."
    }
  },
  {
    "key": "cameras",
    "title": "Traffic Cameras",
    "group": "Safety",
    "icon": "📷",
    "desc": "Manage traffic cameras records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Traffic Cameras Record Alpha",
      "category": "safety",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Traffic Cameras."
    }
  },
  {
    "key": "emergencies",
    "title": "Emergencies",
    "group": "Safety",
    "icon": "🚨",
    "desc": "Manage emergencies records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Emergencies Record Alpha",
      "category": "safety",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Emergencies."
    }
  },
  {
    "key": "hydrants",
    "title": "Fire Hydrants",
    "group": "Safety",
    "icon": "🚒",
    "desc": "Manage fire hydrants records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fire Hydrants Record Alpha",
      "category": "safety",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Fire Hydrants."
    }
  },
  {
    "key": "shelters",
    "title": "Shelters",
    "group": "Safety",
    "icon": "⛺",
    "desc": "Manage shelters records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Shelters Record Alpha",
      "category": "safety",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Shelters."
    }
  },
  {
    "key": "parks",
    "title": "Parks & Green",
    "group": "City",
    "icon": "🌳",
    "desc": "Manage parks & green records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Parks & Green Record Alpha",
      "category": "city",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Parks & Green."
    }
  },
  {
    "key": "permits",
    "title": "City Permits",
    "group": "Services",
    "icon": "📜",
    "desc": "Manage city permits records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Permits Record Alpha",
      "category": "services",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for City Permits."
    }
  },
  {
    "key": "complaints",
    "title": "Citizen Tickets",
    "group": "Services",
    "icon": "🎫",
    "desc": "Manage citizen tickets records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Citizen Tickets Record Alpha",
      "category": "services",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Citizen Tickets."
    }
  },
  {
    "key": "inspections",
    "title": "Inspections",
    "group": "Services",
    "icon": "🔍",
    "desc": "Manage inspections records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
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
      "category": "services",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Inspections."
    }
  },
  {
    "key": "maintenance",
    "title": "Field Crews",
    "group": "Operations",
    "icon": "🛠️",
    "desc": "Manage field crews records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Field Crews Record Alpha",
      "category": "operations",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Field Crews."
    }
  },
  {
    "key": "budgets",
    "title": "City Budgets",
    "group": "Finance",
    "icon": "💰",
    "desc": "Manage city budgets records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Budgets Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for City Budgets."
    }
  },
  {
    "key": "emissions",
    "title": "Carbon Tracking",
    "group": "Environment",
    "icon": "🌍",
    "desc": "Manage carbon tracking records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Carbon Tracking Record Alpha",
      "category": "environment",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Carbon Tracking."
    }
  },
  {
    "key": "flood_alerts",
    "title": "Flood Alerts",
    "group": "Safety",
    "icon": "🌊",
    "desc": "Manage flood alerts records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Flood Alerts Record Alpha",
      "category": "safety",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Flood Alerts."
    }
  },
  {
    "key": "bridges",
    "title": "Bridge Health",
    "group": "Infra",
    "icon": "🌉",
    "desc": "Manage bridge health records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bridge Health Record Alpha",
      "category": "infra",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Bridge Health."
    }
  },
  {
    "key": "buildings",
    "title": "Smart Buildings",
    "group": "Infra",
    "icon": "🏢",
    "desc": "Manage smart buildings records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Smart Buildings Record Alpha",
      "category": "infra",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Smart Buildings."
    }
  },
  {
    "key": "webhooks",
    "title": "Webhooks",
    "group": "Platform",
    "icon": "🔗",
    "desc": "Manage webhooks records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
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
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Webhooks."
    }
  },
  {
    "key": "alerts",
    "title": "System Alerts",
    "group": "Platform",
    "icon": "🔔",
    "desc": "Manage system alerts records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "System Alerts Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for System Alerts."
    }
  },
  {
    "key": "reports",
    "title": "City Reports",
    "group": "Analytics",
    "icon": "📊",
    "desc": "Manage city reports records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for City Reports."
    }
  },
  {
    "key": "settings",
    "title": "City Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage city config records, workflow status, analytics, and exports inside SmartCity IoT Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "City Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for City Config."
    }
  }
]

MODULE_SPECS = [
    ("sensors", SQLiteIotSensorRepository, IotSensorService, build_sensors_router),
    ("gateways", SQLiteEdgeGatewayRepository, EdgeGatewayService, build_gateways_router),
    ("districts", SQLiteCityDistrictRepository, CityDistrictService, build_districts_router),
    ("traffic", SQLiteTrafficFlowRepository, TrafficFlowService, build_traffic_router),
    ("intersections", SQLiteIntersectionRepository, IntersectionService, build_intersections_router),
    ("signals", SQLiteSignalTimingRepository, SignalTimingService, build_signals_router),
    ("parking", SQLiteParkingLotRepository, ParkingLotService, build_parking_router),
    ("ev_chargers", SQLiteEvChargerRepository, EvChargerService, build_ev_chargers_router),
    ("transit_buses", SQLiteTransitBusRepository, TransitBusService, build_transit_buses_router),
    ("metro_lines", SQLiteMetroLineRepository, MetroLineService, build_metro_lines_router),
    ("stations", SQLiteTransitStationRepository, TransitStationService, build_stations_router),
    ("bike_shares", SQLiteBikeDockRepository, BikeDockService, build_bike_shares_router),
    ("air_quality", SQLiteAqiReadingRepository, AqiReadingService, build_air_quality_router),
    ("noise_levels", SQLiteNoiseMeterRepository, NoiseMeterService, build_noise_levels_router),
    ("weather", SQLiteWeatherNodeRepository, WeatherNodeService, build_weather_router),
    ("water_grid", SQLiteWaterMeterRepository, WaterMeterService, build_water_grid_router),
    ("reservoirs", SQLiteReservoirLevelRepository, ReservoirLevelService, build_reservoirs_router),
    ("power_grid", SQLiteGridSubstationRepository, GridSubstationService, build_power_grid_router),
    ("solar_farms", SQLiteSolarArrayRepository, SolarArrayService, build_solar_farms_router),
    ("streetlights", SQLiteSmartLightRepository, SmartLightService, build_streetlights_router),
    ("waste_bins", SQLiteWasteBinRepository, WasteBinService, build_waste_bins_router),
    ("collection", SQLiteWasteRouteRepository, WasteRouteService, build_collection_router),
    ("cameras", SQLiteTrafficCamRepository, TrafficCamService, build_cameras_router),
    ("emergencies", SQLiteCityEmergencyRepository, CityEmergencyService, build_emergencies_router),
    ("hydrants", SQLiteFireHydrantRepository, FireHydrantService, build_hydrants_router),
    ("shelters", SQLitePublicShelterRepository, PublicShelterService, build_shelters_router),
    ("parks", SQLitePublicParkRepository, PublicParkService, build_parks_router),
    ("permits", SQLiteCityPermitRepository, CityPermitService, build_permits_router),
    ("complaints", SQLiteCitizenTicketRepository, CitizenTicketService, build_complaints_router),
    ("inspections", SQLiteSiteInspectionRepository, SiteInspectionService, build_inspections_router),
    ("maintenance", SQLiteCrewWorkOrderRepository, CrewWorkOrderService, build_maintenance_router),
    ("budgets", SQLiteDeptBudgetRepository, DeptBudgetService, build_budgets_router),
    ("emissions", SQLiteCityCarbonRepository, CityCarbonService, build_emissions_router),
    ("flood_alerts", SQLiteFloodSensorRepository, FloodSensorService, build_flood_alerts_router),
    ("bridges", SQLiteBridgeHealthRepository, BridgeHealthService, build_bridges_router),
    ("buildings", SQLiteSmartBuildingRepository, SmartBuildingService, build_buildings_router),
    ("webhooks", SQLiteCityWebhookRepository, CityWebhookService, build_webhooks_router),
    ("alerts", SQLiteCityAlertRepository, CityAlertService, build_alerts_router),
    ("reports", SQLiteCityReportRepository, CityReportService, build_reports_router),
    ("settings", SQLiteCitySettingRepository, CitySettingService, build_settings_router),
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
    if services["sensors"].repo.count_items() == 0:
        services["sensors"].create(IotSensorCreate(**{'name': 'IoT Sensors Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for IoT Sensors.'}))
        services["sensors"].create(IotSensorCreate(**{'name': 'IoT Sensors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for IoT Sensors.'}))
        inserted += 2
    if services["gateways"].repo.count_items() == 0:
        services["gateways"].create(EdgeGatewayCreate(**{'name': 'Edge Gateways Record Alpha', 'category': 'telemetry', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Edge Gateways.'}))
        services["gateways"].create(EdgeGatewayCreate(**{'name': 'Edge Gateways Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Edge Gateways.'}))
        inserted += 2
    if services["districts"].repo.count_items() == 0:
        services["districts"].create(CityDistrictCreate(**{'name': 'City Districts Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for City Districts.'}))
        services["districts"].create(CityDistrictCreate(**{'name': 'City Districts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for City Districts.'}))
        inserted += 2
    if services["traffic"].repo.count_items() == 0:
        services["traffic"].create(TrafficFlowCreate(**{'name': 'Traffic Flow Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Traffic Flow.'}))
        services["traffic"].create(TrafficFlowCreate(**{'name': 'Traffic Flow Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Traffic Flow.'}))
        inserted += 2
    if services["intersections"].repo.count_items() == 0:
        services["intersections"].create(IntersectionCreate(**{'name': 'Intersections Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Intersections.'}))
        services["intersections"].create(IntersectionCreate(**{'name': 'Intersections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Intersections.'}))
        inserted += 2
    if services["signals"].repo.count_items() == 0:
        services["signals"].create(SignalTimingCreate(**{'name': 'Signal Timing Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Signal Timing.'}))
        services["signals"].create(SignalTimingCreate(**{'name': 'Signal Timing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Signal Timing.'}))
        inserted += 2
    if services["parking"].repo.count_items() == 0:
        services["parking"].create(ParkingLotCreate(**{'name': 'Smart Parking Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Smart Parking.'}))
        services["parking"].create(ParkingLotCreate(**{'name': 'Smart Parking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Smart Parking.'}))
        inserted += 2
    if services["ev_chargers"].repo.count_items() == 0:
        services["ev_chargers"].create(EvChargerCreate(**{'name': 'EV Chargers Record Alpha', 'category': 'mobility', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for EV Chargers.'}))
        services["ev_chargers"].create(EvChargerCreate(**{'name': 'EV Chargers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for EV Chargers.'}))
        inserted += 2
    if services["transit_buses"].repo.count_items() == 0:
        services["transit_buses"].create(TransitBusCreate(**{'name': 'City Buses Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for City Buses.'}))
        services["transit_buses"].create(TransitBusCreate(**{'name': 'City Buses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for City Buses.'}))
        inserted += 2
    if services["metro_lines"].repo.count_items() == 0:
        services["metro_lines"].create(MetroLineCreate(**{'name': 'Metro Lines Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Metro Lines.'}))
        services["metro_lines"].create(MetroLineCreate(**{'name': 'Metro Lines Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Metro Lines.'}))
        inserted += 2
    if services["stations"].repo.count_items() == 0:
        services["stations"].create(TransitStationCreate(**{'name': 'Stations Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Stations.'}))
        services["stations"].create(TransitStationCreate(**{'name': 'Stations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Stations.'}))
        inserted += 2
    if services["bike_shares"].repo.count_items() == 0:
        services["bike_shares"].create(BikeDockCreate(**{'name': 'Bike Sharing Record Alpha', 'category': 'transit', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Bike Sharing.'}))
        services["bike_shares"].create(BikeDockCreate(**{'name': 'Bike Sharing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Bike Sharing.'}))
        inserted += 2
    if services["air_quality"].repo.count_items() == 0:
        services["air_quality"].create(AqiReadingCreate(**{'name': 'Air Quality Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Air Quality.'}))
        services["air_quality"].create(AqiReadingCreate(**{'name': 'Air Quality Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Air Quality.'}))
        inserted += 2
    if services["noise_levels"].repo.count_items() == 0:
        services["noise_levels"].create(NoiseMeterCreate(**{'name': 'Noise Levels Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Noise Levels.'}))
        services["noise_levels"].create(NoiseMeterCreate(**{'name': 'Noise Levels Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Noise Levels.'}))
        inserted += 2
    if services["weather"].repo.count_items() == 0:
        services["weather"].create(WeatherNodeCreate(**{'name': 'Weather Nodes Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Weather Nodes.'}))
        services["weather"].create(WeatherNodeCreate(**{'name': 'Weather Nodes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Weather Nodes.'}))
        inserted += 2
    if services["water_grid"].repo.count_items() == 0:
        services["water_grid"].create(WaterMeterCreate(**{'name': 'Water Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Water Grid.'}))
        services["water_grid"].create(WaterMeterCreate(**{'name': 'Water Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Water Grid.'}))
        inserted += 2
    if services["reservoirs"].repo.count_items() == 0:
        services["reservoirs"].create(ReservoirLevelCreate(**{'name': 'Reservoirs Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Reservoirs.'}))
        services["reservoirs"].create(ReservoirLevelCreate(**{'name': 'Reservoirs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Reservoirs.'}))
        inserted += 2
    if services["power_grid"].repo.count_items() == 0:
        services["power_grid"].create(GridSubstationCreate(**{'name': 'Power Grid Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Power Grid.'}))
        services["power_grid"].create(GridSubstationCreate(**{'name': 'Power Grid Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Power Grid.'}))
        inserted += 2
    if services["solar_farms"].repo.count_items() == 0:
        services["solar_farms"].create(SolarArrayCreate(**{'name': 'Solar Arrays Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Solar Arrays.'}))
        services["solar_farms"].create(SolarArrayCreate(**{'name': 'Solar Arrays Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Solar Arrays.'}))
        inserted += 2
    if services["streetlights"].repo.count_items() == 0:
        services["streetlights"].create(SmartLightCreate(**{'name': 'Streetlights Record Alpha', 'category': 'utilities', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Streetlights.'}))
        services["streetlights"].create(SmartLightCreate(**{'name': 'Streetlights Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Streetlights.'}))
        inserted += 2
    if services["waste_bins"].repo.count_items() == 0:
        services["waste_bins"].create(WasteBinCreate(**{'name': 'Waste Bins Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Waste Bins.'}))
        services["waste_bins"].create(WasteBinCreate(**{'name': 'Waste Bins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Waste Bins.'}))
        inserted += 2
    if services["collection"].repo.count_items() == 0:
        services["collection"].create(WasteRouteCreate(**{'name': 'Waste Routes Record Alpha', 'category': 'sanitation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Waste Routes.'}))
        services["collection"].create(WasteRouteCreate(**{'name': 'Waste Routes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Waste Routes.'}))
        inserted += 2
    if services["cameras"].repo.count_items() == 0:
        services["cameras"].create(TrafficCamCreate(**{'name': 'Traffic Cameras Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Traffic Cameras.'}))
        services["cameras"].create(TrafficCamCreate(**{'name': 'Traffic Cameras Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Traffic Cameras.'}))
        inserted += 2
    if services["emergencies"].repo.count_items() == 0:
        services["emergencies"].create(CityEmergencyCreate(**{'name': 'Emergencies Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Emergencies.'}))
        services["emergencies"].create(CityEmergencyCreate(**{'name': 'Emergencies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Emergencies.'}))
        inserted += 2
    if services["hydrants"].repo.count_items() == 0:
        services["hydrants"].create(FireHydrantCreate(**{'name': 'Fire Hydrants Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Fire Hydrants.'}))
        services["hydrants"].create(FireHydrantCreate(**{'name': 'Fire Hydrants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Fire Hydrants.'}))
        inserted += 2
    if services["shelters"].repo.count_items() == 0:
        services["shelters"].create(PublicShelterCreate(**{'name': 'Shelters Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Shelters.'}))
        services["shelters"].create(PublicShelterCreate(**{'name': 'Shelters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Shelters.'}))
        inserted += 2
    if services["parks"].repo.count_items() == 0:
        services["parks"].create(PublicParkCreate(**{'name': 'Parks & Green Record Alpha', 'category': 'city', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Parks & Green.'}))
        services["parks"].create(PublicParkCreate(**{'name': 'Parks & Green Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Parks & Green.'}))
        inserted += 2
    if services["permits"].repo.count_items() == 0:
        services["permits"].create(CityPermitCreate(**{'name': 'City Permits Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for City Permits.'}))
        services["permits"].create(CityPermitCreate(**{'name': 'City Permits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for City Permits.'}))
        inserted += 2
    if services["complaints"].repo.count_items() == 0:
        services["complaints"].create(CitizenTicketCreate(**{'name': 'Citizen Tickets Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Citizen Tickets.'}))
        services["complaints"].create(CitizenTicketCreate(**{'name': 'Citizen Tickets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Citizen Tickets.'}))
        inserted += 2
    if services["inspections"].repo.count_items() == 0:
        services["inspections"].create(SiteInspectionCreate(**{'name': 'Inspections Record Alpha', 'category': 'services', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Inspections.'}))
        services["inspections"].create(SiteInspectionCreate(**{'name': 'Inspections Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Inspections.'}))
        inserted += 2
    if services["maintenance"].repo.count_items() == 0:
        services["maintenance"].create(CrewWorkOrderCreate(**{'name': 'Field Crews Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Field Crews.'}))
        services["maintenance"].create(CrewWorkOrderCreate(**{'name': 'Field Crews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Field Crews.'}))
        inserted += 2
    if services["budgets"].repo.count_items() == 0:
        services["budgets"].create(DeptBudgetCreate(**{'name': 'City Budgets Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for City Budgets.'}))
        services["budgets"].create(DeptBudgetCreate(**{'name': 'City Budgets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for City Budgets.'}))
        inserted += 2
    if services["emissions"].repo.count_items() == 0:
        services["emissions"].create(CityCarbonCreate(**{'name': 'Carbon Tracking Record Alpha', 'category': 'environment', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Carbon Tracking.'}))
        services["emissions"].create(CityCarbonCreate(**{'name': 'Carbon Tracking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Carbon Tracking.'}))
        inserted += 2
    if services["flood_alerts"].repo.count_items() == 0:
        services["flood_alerts"].create(FloodSensorCreate(**{'name': 'Flood Alerts Record Alpha', 'category': 'safety', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Flood Alerts.'}))
        services["flood_alerts"].create(FloodSensorCreate(**{'name': 'Flood Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Flood Alerts.'}))
        inserted += 2
    if services["bridges"].repo.count_items() == 0:
        services["bridges"].create(BridgeHealthCreate(**{'name': 'Bridge Health Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Bridge Health.'}))
        services["bridges"].create(BridgeHealthCreate(**{'name': 'Bridge Health Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Bridge Health.'}))
        inserted += 2
    if services["buildings"].repo.count_items() == 0:
        services["buildings"].create(SmartBuildingCreate(**{'name': 'Smart Buildings Record Alpha', 'category': 'infra', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Smart Buildings.'}))
        services["buildings"].create(SmartBuildingCreate(**{'name': 'Smart Buildings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Smart Buildings.'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(CityWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Webhooks.'}))
        services["webhooks"].create(CityWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Webhooks.'}))
        inserted += 2
    if services["alerts"].repo.count_items() == 0:
        services["alerts"].create(CityAlertCreate(**{'name': 'System Alerts Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for System Alerts.'}))
        services["alerts"].create(CityAlertCreate(**{'name': 'System Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for System Alerts.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(CityReportCreate(**{'name': 'City Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for City Reports.'}))
        services["reports"].create(CityReportCreate(**{'name': 'City Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for City Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(CitySettingCreate(**{'name': 'City Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for City Config.'}))
        services["settings"].create(CitySettingCreate(**{'name': 'City Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for City Config.'}))
        inserted += 2
    return inserted

"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.alerts import SecurityAlertCreate
from app.application.services.alerts import SecurityAlertService
from app.infrastructure.repositories.alerts import SQLiteSecurityAlertRepository
from app.presentation.routers.alerts import build_alerts_router
from app.application.schemas.incidents import SecIncidentCreate
from app.application.services.incidents import SecIncidentService
from app.infrastructure.repositories.incidents import SQLiteSecIncidentRepository
from app.presentation.routers.incidents import build_incidents_router
from app.application.schemas.vulnerabilities import CveRecordCreate
from app.application.services.vulnerabilities import CveRecordService
from app.infrastructure.repositories.vulnerabilities import SQLiteCveRecordRepository
from app.presentation.routers.vulnerabilities import build_vulnerabilities_router
from app.application.schemas.assets import ProtectedHostCreate
from app.application.services.assets import ProtectedHostService
from app.infrastructure.repositories.assets import SQLiteProtectedHostRepository
from app.presentation.routers.assets import build_assets_router
from app.application.schemas.endpoints import EndpointAgentCreate
from app.application.services.endpoints import EndpointAgentService
from app.infrastructure.repositories.endpoints import SQLiteEndpointAgentRepository
from app.presentation.routers.endpoints import build_endpoints_router
from app.application.schemas.networks import NetworkZoneCreate
from app.application.services.networks import NetworkZoneService
from app.infrastructure.repositories.networks import SQLiteNetworkZoneRepository
from app.presentation.routers.networks import build_networks_router
from app.application.schemas.firewalls import FirewallRuleCreate
from app.application.services.firewalls import FirewallRuleService
from app.infrastructure.repositories.firewalls import SQLiteFirewallRuleRepository
from app.presentation.routers.firewalls import build_firewalls_router
from app.application.schemas.ids_events import IdsSignatureCreate
from app.application.services.ids_events import IdsSignatureService
from app.infrastructure.repositories.ids_events import SQLiteIdsSignatureRepository
from app.presentation.routers.ids_events import build_ids_events_router
from app.application.schemas.log_sources import LogSourceCreate
from app.application.services.log_sources import LogSourceService
from app.infrastructure.repositories.log_sources import SQLiteLogSourceRepository
from app.presentation.routers.log_sources import build_log_sources_router
from app.application.schemas.siem_rules import DetectionRuleCreate
from app.application.services.siem_rules import DetectionRuleService
from app.infrastructure.repositories.siem_rules import SQLiteDetectionRuleRepository
from app.presentation.routers.siem_rules import build_siem_rules_router
from app.application.schemas.playbooks import ResponsePlaybookCreate
from app.application.services.playbooks import ResponsePlaybookService
from app.infrastructure.repositories.playbooks import SQLiteResponsePlaybookRepository
from app.presentation.routers.playbooks import build_playbooks_router
from app.application.schemas.cases import InvestigationCaseCreate
from app.application.services.cases import InvestigationCaseService
from app.infrastructure.repositories.cases import SQLiteInvestigationCaseRepository
from app.presentation.routers.cases import build_cases_router
from app.application.schemas.artifacts import ForensicArtifactCreate
from app.application.services.artifacts import ForensicArtifactService
from app.infrastructure.repositories.artifacts import SQLiteForensicArtifactRepository
from app.presentation.routers.artifacts import build_artifacts_router
from app.application.schemas.iocs import IndicatorIocCreate
from app.application.services.iocs import IndicatorIocService
from app.infrastructure.repositories.iocs import SQLiteIndicatorIocRepository
from app.presentation.routers.iocs import build_iocs_router
from app.application.schemas.threats import ThreatCampaignCreate
from app.application.services.threats import ThreatCampaignService
from app.infrastructure.repositories.threats import SQLiteThreatCampaignRepository
from app.presentation.routers.threats import build_threats_router
from app.application.schemas.scans import AuthorizedScanCreate
from app.application.services.scans import AuthorizedScanService
from app.infrastructure.repositories.scans import SQLiteAuthorizedScanRepository
from app.presentation.routers.scans import build_scans_router
from app.application.schemas.patches import PatchTaskCreate
from app.application.services.patches import PatchTaskService
from app.infrastructure.repositories.patches import SQLitePatchTaskRepository
from app.presentation.routers.patches import build_patches_router
from app.application.schemas.iam_users import IdentityRecordCreate
from app.application.services.iam_users import IdentityRecordService
from app.infrastructure.repositories.iam_users import SQLiteIdentityRecordRepository
from app.presentation.routers.iam_users import build_iam_users_router
from app.application.schemas.iam_roles import AccessRoleCreate
from app.application.services.iam_roles import AccessRoleService
from app.infrastructure.repositories.iam_roles import SQLiteAccessRoleRepository
from app.presentation.routers.iam_roles import build_iam_roles_router
from app.application.schemas.access_reviews import AccessReviewCreate
from app.application.services.access_reviews import AccessReviewService
from app.infrastructure.repositories.access_reviews import SQLiteAccessReviewRepository
from app.presentation.routers.access_reviews import build_access_reviews_router
from app.application.schemas.secrets_meta import SecretMetadataCreate
from app.application.services.secrets_meta import SecretMetadataService
from app.infrastructure.repositories.secrets_meta import SQLiteSecretMetadataRepository
from app.presentation.routers.secrets_meta import build_secrets_meta_router
from app.application.schemas.certificates import TlsCertRecordCreate
from app.application.services.certificates import TlsCertRecordService
from app.infrastructure.repositories.certificates import SQLiteTlsCertRecordRepository
from app.presentation.routers.certificates import build_certificates_router
from app.application.schemas.dns_records import DnsAuditItemCreate
from app.application.services.dns_records import DnsAuditItemService
from app.infrastructure.repositories.dns_records import SQLiteDnsAuditItemRepository
from app.presentation.routers.dns_records import build_dns_records_router
from app.application.schemas.phishing import PhishReportCreate
from app.application.services.phishing import PhishReportService
from app.infrastructure.repositories.phishing import SQLitePhishReportRepository
from app.presentation.routers.phishing import build_phishing_router
from app.application.schemas.trainings import SecTrainingCreate
from app.application.services.trainings import SecTrainingService
from app.infrastructure.repositories.trainings import SQLiteSecTrainingRepository
from app.presentation.routers.trainings import build_trainings_router
from app.application.schemas.policies import SecurityPolicyCreate
from app.application.services.policies import SecurityPolicyService
from app.infrastructure.repositories.policies import SQLiteSecurityPolicyRepository
from app.presentation.routers.policies import build_policies_router
from app.application.schemas.controls import ComplianceCtrlCreate
from app.application.services.controls import ComplianceCtrlService
from app.infrastructure.repositories.controls import SQLiteComplianceCtrlRepository
from app.presentation.routers.controls import build_controls_router
from app.application.schemas.audits import SecAuditRunCreate
from app.application.services.audits import SecAuditRunService
from app.infrastructure.repositories.audits import SQLiteSecAuditRunRepository
from app.presentation.routers.audits import build_audits_router
from app.application.schemas.risks import RiskRegisterCreate
from app.application.services.risks import RiskRegisterService
from app.infrastructure.repositories.risks import SQLiteRiskRegisterRepository
from app.presentation.routers.risks import build_risks_router
from app.application.schemas.exceptions import PolicyExceptionCreate
from app.application.services.exceptions import PolicyExceptionService
from app.infrastructure.repositories.exceptions import SQLitePolicyExceptionRepository
from app.presentation.routers.exceptions import build_exceptions_router
from app.application.schemas.backups import RecoveryTestCreate
from app.application.services.backups import RecoveryTestService
from app.infrastructure.repositories.backups import SQLiteRecoveryTestRepository
from app.presentation.routers.backups import build_backups_router
from app.application.schemas.honeypots import DecoyEventCreate
from app.application.services.honeypots import DecoyEventService
from app.infrastructure.repositories.honeypots import SQLiteDecoyEventRepository
from app.presentation.routers.honeypots import build_honeypots_router
from app.application.schemas.api_keys import ApiKeyAuditCreate
from app.application.services.api_keys import ApiKeyAuditService
from app.infrastructure.repositories.api_keys import SQLiteApiKeyAuditRepository
from app.presentation.routers.api_keys import build_api_keys_router
from app.application.schemas.webhooks import SecWebhookCreate
from app.application.services.webhooks import SecWebhookService
from app.infrastructure.repositories.webhooks import SQLiteSecWebhookRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.escalations import OnCallRotationCreate
from app.application.services.escalations import OnCallRotationService
from app.infrastructure.repositories.escalations import SQLiteOnCallRotationRepository
from app.presentation.routers.escalations import build_escalations_router
from app.application.schemas.sla_metrics import MttrMetricCreate
from app.application.services.sla_metrics import MttrMetricService
from app.infrastructure.repositories.sla_metrics import SQLiteMttrMetricRepository
from app.presentation.routers.sla_metrics import build_sla_metrics_router
from app.application.schemas.notices import SecBulletinCreate
from app.application.services.notices import SecBulletinService
from app.infrastructure.repositories.notices import SQLiteSecBulletinRepository
from app.presentation.routers.notices import build_notices_router
from app.application.schemas.vendors import VendorRiskCreate
from app.application.services.vendors import VendorRiskService
from app.infrastructure.repositories.vendors import SQLiteVendorRiskRepository
from app.presentation.routers.vendors import build_vendors_router
from app.application.schemas.reports import SecReportCreate
from app.application.services.reports import SecReportService
from app.infrastructure.repositories.reports import SQLiteSecReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import SecSettingCreate
from app.application.services.settings import SecSettingService
from app.infrastructure.repositories.settings import SQLiteSecSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "alerts",
    "title": "SOC Alerts",
    "group": "Detection",
    "icon": "🚨",
    "desc": "Manage soc alerts records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SOC Alerts Record Alpha",
      "category": "detection",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for SOC Alerts."
    }
  },
  {
    "key": "incidents",
    "title": "Incidents",
    "group": "Response",
    "icon": "🔥",
    "desc": "Manage incidents records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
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
      "category": "response",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Incidents."
    }
  },
  {
    "key": "vulnerabilities",
    "title": "Vulnerabilities",
    "group": "VulnMgmt",
    "icon": "🐞",
    "desc": "Manage vulnerabilities records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vulnerabilities Record Alpha",
      "category": "vulnmgmt",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Vulnerabilities."
    }
  },
  {
    "key": "assets",
    "title": "Host Assets",
    "group": "Inventory",
    "icon": "💻",
    "desc": "Manage host assets records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Host Assets Record Alpha",
      "category": "inventory",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Host Assets."
    }
  },
  {
    "key": "endpoints",
    "title": "Endpoints",
    "group": "Inventory",
    "icon": "🖥️",
    "desc": "Manage endpoints records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Endpoints Record Alpha",
      "category": "inventory",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Endpoints."
    }
  },
  {
    "key": "networks",
    "title": "Network Zones",
    "group": "Network",
    "icon": "🌐",
    "desc": "Manage network zones records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Network Zones Record Alpha",
      "category": "network",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Network Zones."
    }
  },
  {
    "key": "firewalls",
    "title": "Firewall Rules",
    "group": "Network",
    "icon": "🧱",
    "desc": "Manage firewall rules records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Firewall Rules Record Alpha",
      "category": "network",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Firewall Rules."
    }
  },
  {
    "key": "ids_events",
    "title": "IDS Signatures",
    "group": "Detection",
    "icon": "📡",
    "desc": "Manage ids signatures records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "IDS Signatures Record Alpha",
      "category": "detection",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for IDS Signatures."
    }
  },
  {
    "key": "log_sources",
    "title": "Log Sources",
    "group": "SIEM",
    "icon": "📄",
    "desc": "Manage log sources records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Log Sources Record Alpha",
      "category": "siem",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Log Sources."
    }
  },
  {
    "key": "siem_rules",
    "title": "SIEM Rules",
    "group": "SIEM",
    "icon": "🔎",
    "desc": "Manage siem rules records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SIEM Rules Record Alpha",
      "category": "siem",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for SIEM Rules."
    }
  },
  {
    "key": "playbooks",
    "title": "Playbooks",
    "group": "Response",
    "icon": "📖",
    "desc": "Manage playbooks records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Playbooks Record Alpha",
      "category": "response",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Playbooks."
    }
  },
  {
    "key": "cases",
    "title": "Investigations",
    "group": "Response",
    "icon": "🕵️",
    "desc": "Manage investigations records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Investigations Record Alpha",
      "category": "response",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Investigations."
    }
  },
  {
    "key": "artifacts",
    "title": "Artifacts",
    "group": "Forensics",
    "icon": "🧪",
    "desc": "Manage artifacts records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Artifacts Record Alpha",
      "category": "forensics",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Artifacts."
    }
  },
  {
    "key": "iocs",
    "title": "IOC Feeds",
    "group": "Intel",
    "icon": "🎯",
    "desc": "Manage ioc feeds records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "IOC Feeds Record Alpha",
      "category": "intel",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for IOC Feeds."
    }
  },
  {
    "key": "threats",
    "title": "Threat Actors",
    "group": "Intel",
    "icon": "⚠️",
    "desc": "Manage threat actors records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Threat Actors Record Alpha",
      "category": "intel",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Threat Actors."
    }
  },
  {
    "key": "scans",
    "title": "Authorized Scans",
    "group": "VulnMgmt",
    "icon": "🔍",
    "desc": "Manage authorized scans records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Authorized Scans Record Alpha",
      "category": "vulnmgmt",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Authorized Scans."
    }
  },
  {
    "key": "patches",
    "title": "Patch Tracking",
    "group": "VulnMgmt",
    "icon": "🩹",
    "desc": "Manage patch tracking records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Patch Tracking Record Alpha",
      "category": "vulnmgmt",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Patch Tracking."
    }
  },
  {
    "key": "iam_users",
    "title": "IAM Identities",
    "group": "IAM",
    "icon": "👤",
    "desc": "Manage iam identities records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "IAM Identities Record Alpha",
      "category": "iam",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for IAM Identities."
    }
  },
  {
    "key": "iam_roles",
    "title": "IAM Roles",
    "group": "IAM",
    "icon": "🔑",
    "desc": "Manage iam roles records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "IAM Roles Record Alpha",
      "category": "iam",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for IAM Roles."
    }
  },
  {
    "key": "access_reviews",
    "title": "Access Reviews",
    "group": "IAM",
    "icon": "✔️",
    "desc": "Manage access reviews records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Access Reviews Record Alpha",
      "category": "iam",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Access Reviews."
    }
  },
  {
    "key": "secrets_meta",
    "title": "Secrets Vault",
    "group": "IAM",
    "icon": "🔒",
    "desc": "Manage secrets vault records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Secrets Vault Record Alpha",
      "category": "iam",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Secrets Vault."
    }
  },
  {
    "key": "certificates",
    "title": "TLS Certificates",
    "group": "Network",
    "icon": "📜",
    "desc": "Manage tls certificates records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "TLS Certificates Record Alpha",
      "category": "network",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for TLS Certificates."
    }
  },
  {
    "key": "dns_records",
    "title": "DNS Auditing",
    "group": "Network",
    "icon": "🌍",
    "desc": "Manage dns auditing records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "DNS Auditing Record Alpha",
      "category": "network",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for DNS Auditing."
    }
  },
  {
    "key": "phishing",
    "title": "Phishing Reports",
    "group": "Awareness",
    "icon": "🎣",
    "desc": "Manage phishing reports records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Phishing Reports Record Alpha",
      "category": "awareness",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Phishing Reports."
    }
  },
  {
    "key": "trainings",
    "title": "Sec Training",
    "group": "Awareness",
    "icon": "🎓",
    "desc": "Manage sec training records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Sec Training Record Alpha",
      "category": "awareness",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Sec Training."
    }
  },
  {
    "key": "policies",
    "title": "Policies",
    "group": "Governance",
    "icon": "📋",
    "desc": "Manage policies records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Policies Record Alpha",
      "category": "governance",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Policies."
    }
  },
  {
    "key": "controls",
    "title": "Controls",
    "group": "Governance",
    "icon": "🏛️",
    "desc": "Manage controls records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Controls Record Alpha",
      "category": "governance",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Controls."
    }
  },
  {
    "key": "audits",
    "title": "Audits",
    "group": "Governance",
    "icon": "📝",
    "desc": "Manage audits records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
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
      "category": "governance",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for Audits."
    }
  },
  {
    "key": "risks",
    "title": "Risk Register",
    "group": "Governance",
    "icon": "⚖️",
    "desc": "Manage risk register records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Risk Register Record Alpha",
      "category": "governance",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Risk Register."
    }
  },
  {
    "key": "exceptions",
    "title": "Exceptions",
    "group": "Governance",
    "icon": "🚧",
    "desc": "Manage exceptions records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Exceptions Record Alpha",
      "category": "governance",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Exceptions."
    }
  },
  {
    "key": "backups",
    "title": "DR Tests",
    "group": "Resilience",
    "icon": "💾",
    "desc": "Manage dr tests records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "DR Tests Record Alpha",
      "category": "resilience",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for DR Tests."
    }
  },
  {
    "key": "honeypots",
    "title": "Decoy Logs",
    "group": "Detection",
    "icon": "🪤",
    "desc": "Manage decoy logs records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Decoy Logs Record Alpha",
      "category": "detection",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Decoy Logs."
    }
  },
  {
    "key": "api_keys",
    "title": "API Key Audits",
    "group": "IAM",
    "icon": "🗝️",
    "desc": "Manage api key audits records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "API Key Audits Record Alpha",
      "category": "iam",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for API Key Audits."
    }
  },
  {
    "key": "webhooks",
    "title": "Webhooks",
    "group": "Platform",
    "icon": "🔌",
    "desc": "Manage webhooks records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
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
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Webhooks."
    }
  },
  {
    "key": "escalations",
    "title": "On-Call Shifts",
    "group": "Response",
    "icon": "📞",
    "desc": "Manage on-call shifts records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "On-Call Shifts Record Alpha",
      "category": "response",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for On-Call Shifts."
    }
  },
  {
    "key": "sla_metrics",
    "title": "SLA Metrics",
    "group": "Analytics",
    "icon": "⏱️",
    "desc": "Manage sla metrics records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SLA Metrics Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for SLA Metrics."
    }
  },
  {
    "key": "notices",
    "title": "Bulletins",
    "group": "Platform",
    "icon": "📣",
    "desc": "Manage bulletins records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bulletins Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Bulletins."
    }
  },
  {
    "key": "vendors",
    "title": "Vendor Risk",
    "group": "Governance",
    "icon": "🏢",
    "desc": "Manage vendor risk records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vendor Risk Record Alpha",
      "category": "governance",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Vendor Risk."
    }
  },
  {
    "key": "reports",
    "title": "SOC Reports",
    "group": "Analytics",
    "icon": "📊",
    "desc": "Manage soc reports records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SOC Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for SOC Reports."
    }
  },
  {
    "key": "settings",
    "title": "SOC Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage soc config records, workflow status, analytics, and exports inside SecOps CyberDefense Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "SOC Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for SOC Config."
    }
  }
]

MODULE_SPECS = [
    ("alerts", SQLiteSecurityAlertRepository, SecurityAlertService, build_alerts_router),
    ("incidents", SQLiteSecIncidentRepository, SecIncidentService, build_incidents_router),
    ("vulnerabilities", SQLiteCveRecordRepository, CveRecordService, build_vulnerabilities_router),
    ("assets", SQLiteProtectedHostRepository, ProtectedHostService, build_assets_router),
    ("endpoints", SQLiteEndpointAgentRepository, EndpointAgentService, build_endpoints_router),
    ("networks", SQLiteNetworkZoneRepository, NetworkZoneService, build_networks_router),
    ("firewalls", SQLiteFirewallRuleRepository, FirewallRuleService, build_firewalls_router),
    ("ids_events", SQLiteIdsSignatureRepository, IdsSignatureService, build_ids_events_router),
    ("log_sources", SQLiteLogSourceRepository, LogSourceService, build_log_sources_router),
    ("siem_rules", SQLiteDetectionRuleRepository, DetectionRuleService, build_siem_rules_router),
    ("playbooks", SQLiteResponsePlaybookRepository, ResponsePlaybookService, build_playbooks_router),
    ("cases", SQLiteInvestigationCaseRepository, InvestigationCaseService, build_cases_router),
    ("artifacts", SQLiteForensicArtifactRepository, ForensicArtifactService, build_artifacts_router),
    ("iocs", SQLiteIndicatorIocRepository, IndicatorIocService, build_iocs_router),
    ("threats", SQLiteThreatCampaignRepository, ThreatCampaignService, build_threats_router),
    ("scans", SQLiteAuthorizedScanRepository, AuthorizedScanService, build_scans_router),
    ("patches", SQLitePatchTaskRepository, PatchTaskService, build_patches_router),
    ("iam_users", SQLiteIdentityRecordRepository, IdentityRecordService, build_iam_users_router),
    ("iam_roles", SQLiteAccessRoleRepository, AccessRoleService, build_iam_roles_router),
    ("access_reviews", SQLiteAccessReviewRepository, AccessReviewService, build_access_reviews_router),
    ("secrets_meta", SQLiteSecretMetadataRepository, SecretMetadataService, build_secrets_meta_router),
    ("certificates", SQLiteTlsCertRecordRepository, TlsCertRecordService, build_certificates_router),
    ("dns_records", SQLiteDnsAuditItemRepository, DnsAuditItemService, build_dns_records_router),
    ("phishing", SQLitePhishReportRepository, PhishReportService, build_phishing_router),
    ("trainings", SQLiteSecTrainingRepository, SecTrainingService, build_trainings_router),
    ("policies", SQLiteSecurityPolicyRepository, SecurityPolicyService, build_policies_router),
    ("controls", SQLiteComplianceCtrlRepository, ComplianceCtrlService, build_controls_router),
    ("audits", SQLiteSecAuditRunRepository, SecAuditRunService, build_audits_router),
    ("risks", SQLiteRiskRegisterRepository, RiskRegisterService, build_risks_router),
    ("exceptions", SQLitePolicyExceptionRepository, PolicyExceptionService, build_exceptions_router),
    ("backups", SQLiteRecoveryTestRepository, RecoveryTestService, build_backups_router),
    ("honeypots", SQLiteDecoyEventRepository, DecoyEventService, build_honeypots_router),
    ("api_keys", SQLiteApiKeyAuditRepository, ApiKeyAuditService, build_api_keys_router),
    ("webhooks", SQLiteSecWebhookRepository, SecWebhookService, build_webhooks_router),
    ("escalations", SQLiteOnCallRotationRepository, OnCallRotationService, build_escalations_router),
    ("sla_metrics", SQLiteMttrMetricRepository, MttrMetricService, build_sla_metrics_router),
    ("notices", SQLiteSecBulletinRepository, SecBulletinService, build_notices_router),
    ("vendors", SQLiteVendorRiskRepository, VendorRiskService, build_vendors_router),
    ("reports", SQLiteSecReportRepository, SecReportService, build_reports_router),
    ("settings", SQLiteSecSettingRepository, SecSettingService, build_settings_router),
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
    if services["alerts"].repo.count_items() == 0:
        services["alerts"].create(SecurityAlertCreate(**{'name': 'SOC Alerts Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for SOC Alerts.'}))
        services["alerts"].create(SecurityAlertCreate(**{'name': 'SOC Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for SOC Alerts.'}))
        inserted += 2
    if services["incidents"].repo.count_items() == 0:
        services["incidents"].create(SecIncidentCreate(**{'name': 'Incidents Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Incidents.'}))
        services["incidents"].create(SecIncidentCreate(**{'name': 'Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Incidents.'}))
        inserted += 2
    if services["vulnerabilities"].repo.count_items() == 0:
        services["vulnerabilities"].create(CveRecordCreate(**{'name': 'Vulnerabilities Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Vulnerabilities.'}))
        services["vulnerabilities"].create(CveRecordCreate(**{'name': 'Vulnerabilities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Vulnerabilities.'}))
        inserted += 2
    if services["assets"].repo.count_items() == 0:
        services["assets"].create(ProtectedHostCreate(**{'name': 'Host Assets Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Host Assets.'}))
        services["assets"].create(ProtectedHostCreate(**{'name': 'Host Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Host Assets.'}))
        inserted += 2
    if services["endpoints"].repo.count_items() == 0:
        services["endpoints"].create(EndpointAgentCreate(**{'name': 'Endpoints Record Alpha', 'category': 'inventory', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Endpoints.'}))
        services["endpoints"].create(EndpointAgentCreate(**{'name': 'Endpoints Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Endpoints.'}))
        inserted += 2
    if services["networks"].repo.count_items() == 0:
        services["networks"].create(NetworkZoneCreate(**{'name': 'Network Zones Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Network Zones.'}))
        services["networks"].create(NetworkZoneCreate(**{'name': 'Network Zones Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Network Zones.'}))
        inserted += 2
    if services["firewalls"].repo.count_items() == 0:
        services["firewalls"].create(FirewallRuleCreate(**{'name': 'Firewall Rules Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Firewall Rules.'}))
        services["firewalls"].create(FirewallRuleCreate(**{'name': 'Firewall Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Firewall Rules.'}))
        inserted += 2
    if services["ids_events"].repo.count_items() == 0:
        services["ids_events"].create(IdsSignatureCreate(**{'name': 'IDS Signatures Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for IDS Signatures.'}))
        services["ids_events"].create(IdsSignatureCreate(**{'name': 'IDS Signatures Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for IDS Signatures.'}))
        inserted += 2
    if services["log_sources"].repo.count_items() == 0:
        services["log_sources"].create(LogSourceCreate(**{'name': 'Log Sources Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Log Sources.'}))
        services["log_sources"].create(LogSourceCreate(**{'name': 'Log Sources Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Log Sources.'}))
        inserted += 2
    if services["siem_rules"].repo.count_items() == 0:
        services["siem_rules"].create(DetectionRuleCreate(**{'name': 'SIEM Rules Record Alpha', 'category': 'siem', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for SIEM Rules.'}))
        services["siem_rules"].create(DetectionRuleCreate(**{'name': 'SIEM Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for SIEM Rules.'}))
        inserted += 2
    if services["playbooks"].repo.count_items() == 0:
        services["playbooks"].create(ResponsePlaybookCreate(**{'name': 'Playbooks Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Playbooks.'}))
        services["playbooks"].create(ResponsePlaybookCreate(**{'name': 'Playbooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Playbooks.'}))
        inserted += 2
    if services["cases"].repo.count_items() == 0:
        services["cases"].create(InvestigationCaseCreate(**{'name': 'Investigations Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Investigations.'}))
        services["cases"].create(InvestigationCaseCreate(**{'name': 'Investigations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Investigations.'}))
        inserted += 2
    if services["artifacts"].repo.count_items() == 0:
        services["artifacts"].create(ForensicArtifactCreate(**{'name': 'Artifacts Record Alpha', 'category': 'forensics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Artifacts.'}))
        services["artifacts"].create(ForensicArtifactCreate(**{'name': 'Artifacts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Artifacts.'}))
        inserted += 2
    if services["iocs"].repo.count_items() == 0:
        services["iocs"].create(IndicatorIocCreate(**{'name': 'IOC Feeds Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for IOC Feeds.'}))
        services["iocs"].create(IndicatorIocCreate(**{'name': 'IOC Feeds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for IOC Feeds.'}))
        inserted += 2
    if services["threats"].repo.count_items() == 0:
        services["threats"].create(ThreatCampaignCreate(**{'name': 'Threat Actors Record Alpha', 'category': 'intel', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Threat Actors.'}))
        services["threats"].create(ThreatCampaignCreate(**{'name': 'Threat Actors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Threat Actors.'}))
        inserted += 2
    if services["scans"].repo.count_items() == 0:
        services["scans"].create(AuthorizedScanCreate(**{'name': 'Authorized Scans Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Authorized Scans.'}))
        services["scans"].create(AuthorizedScanCreate(**{'name': 'Authorized Scans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Authorized Scans.'}))
        inserted += 2
    if services["patches"].repo.count_items() == 0:
        services["patches"].create(PatchTaskCreate(**{'name': 'Patch Tracking Record Alpha', 'category': 'vulnmgmt', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Patch Tracking.'}))
        services["patches"].create(PatchTaskCreate(**{'name': 'Patch Tracking Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Patch Tracking.'}))
        inserted += 2
    if services["iam_users"].repo.count_items() == 0:
        services["iam_users"].create(IdentityRecordCreate(**{'name': 'IAM Identities Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for IAM Identities.'}))
        services["iam_users"].create(IdentityRecordCreate(**{'name': 'IAM Identities Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for IAM Identities.'}))
        inserted += 2
    if services["iam_roles"].repo.count_items() == 0:
        services["iam_roles"].create(AccessRoleCreate(**{'name': 'IAM Roles Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for IAM Roles.'}))
        services["iam_roles"].create(AccessRoleCreate(**{'name': 'IAM Roles Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for IAM Roles.'}))
        inserted += 2
    if services["access_reviews"].repo.count_items() == 0:
        services["access_reviews"].create(AccessReviewCreate(**{'name': 'Access Reviews Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Access Reviews.'}))
        services["access_reviews"].create(AccessReviewCreate(**{'name': 'Access Reviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Access Reviews.'}))
        inserted += 2
    if services["secrets_meta"].repo.count_items() == 0:
        services["secrets_meta"].create(SecretMetadataCreate(**{'name': 'Secrets Vault Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Secrets Vault.'}))
        services["secrets_meta"].create(SecretMetadataCreate(**{'name': 'Secrets Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Secrets Vault.'}))
        inserted += 2
    if services["certificates"].repo.count_items() == 0:
        services["certificates"].create(TlsCertRecordCreate(**{'name': 'TLS Certificates Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for TLS Certificates.'}))
        services["certificates"].create(TlsCertRecordCreate(**{'name': 'TLS Certificates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for TLS Certificates.'}))
        inserted += 2
    if services["dns_records"].repo.count_items() == 0:
        services["dns_records"].create(DnsAuditItemCreate(**{'name': 'DNS Auditing Record Alpha', 'category': 'network', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for DNS Auditing.'}))
        services["dns_records"].create(DnsAuditItemCreate(**{'name': 'DNS Auditing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for DNS Auditing.'}))
        inserted += 2
    if services["phishing"].repo.count_items() == 0:
        services["phishing"].create(PhishReportCreate(**{'name': 'Phishing Reports Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Phishing Reports.'}))
        services["phishing"].create(PhishReportCreate(**{'name': 'Phishing Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Phishing Reports.'}))
        inserted += 2
    if services["trainings"].repo.count_items() == 0:
        services["trainings"].create(SecTrainingCreate(**{'name': 'Sec Training Record Alpha', 'category': 'awareness', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Sec Training.'}))
        services["trainings"].create(SecTrainingCreate(**{'name': 'Sec Training Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Sec Training.'}))
        inserted += 2
    if services["policies"].repo.count_items() == 0:
        services["policies"].create(SecurityPolicyCreate(**{'name': 'Policies Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Policies.'}))
        services["policies"].create(SecurityPolicyCreate(**{'name': 'Policies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Policies.'}))
        inserted += 2
    if services["controls"].repo.count_items() == 0:
        services["controls"].create(ComplianceCtrlCreate(**{'name': 'Controls Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Controls.'}))
        services["controls"].create(ComplianceCtrlCreate(**{'name': 'Controls Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Controls.'}))
        inserted += 2
    if services["audits"].repo.count_items() == 0:
        services["audits"].create(SecAuditRunCreate(**{'name': 'Audits Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Audits.'}))
        services["audits"].create(SecAuditRunCreate(**{'name': 'Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Audits.'}))
        inserted += 2
    if services["risks"].repo.count_items() == 0:
        services["risks"].create(RiskRegisterCreate(**{'name': 'Risk Register Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Risk Register.'}))
        services["risks"].create(RiskRegisterCreate(**{'name': 'Risk Register Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Risk Register.'}))
        inserted += 2
    if services["exceptions"].repo.count_items() == 0:
        services["exceptions"].create(PolicyExceptionCreate(**{'name': 'Exceptions Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Exceptions.'}))
        services["exceptions"].create(PolicyExceptionCreate(**{'name': 'Exceptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Exceptions.'}))
        inserted += 2
    if services["backups"].repo.count_items() == 0:
        services["backups"].create(RecoveryTestCreate(**{'name': 'DR Tests Record Alpha', 'category': 'resilience', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for DR Tests.'}))
        services["backups"].create(RecoveryTestCreate(**{'name': 'DR Tests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for DR Tests.'}))
        inserted += 2
    if services["honeypots"].repo.count_items() == 0:
        services["honeypots"].create(DecoyEventCreate(**{'name': 'Decoy Logs Record Alpha', 'category': 'detection', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Decoy Logs.'}))
        services["honeypots"].create(DecoyEventCreate(**{'name': 'Decoy Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Decoy Logs.'}))
        inserted += 2
    if services["api_keys"].repo.count_items() == 0:
        services["api_keys"].create(ApiKeyAuditCreate(**{'name': 'API Key Audits Record Alpha', 'category': 'iam', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for API Key Audits.'}))
        services["api_keys"].create(ApiKeyAuditCreate(**{'name': 'API Key Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for API Key Audits.'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(SecWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Webhooks.'}))
        services["webhooks"].create(SecWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Webhooks.'}))
        inserted += 2
    if services["escalations"].repo.count_items() == 0:
        services["escalations"].create(OnCallRotationCreate(**{'name': 'On-Call Shifts Record Alpha', 'category': 'response', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for On-Call Shifts.'}))
        services["escalations"].create(OnCallRotationCreate(**{'name': 'On-Call Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for On-Call Shifts.'}))
        inserted += 2
    if services["sla_metrics"].repo.count_items() == 0:
        services["sla_metrics"].create(MttrMetricCreate(**{'name': 'SLA Metrics Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for SLA Metrics.'}))
        services["sla_metrics"].create(MttrMetricCreate(**{'name': 'SLA Metrics Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for SLA Metrics.'}))
        inserted += 2
    if services["notices"].repo.count_items() == 0:
        services["notices"].create(SecBulletinCreate(**{'name': 'Bulletins Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Bulletins.'}))
        services["notices"].create(SecBulletinCreate(**{'name': 'Bulletins Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Bulletins.'}))
        inserted += 2
    if services["vendors"].repo.count_items() == 0:
        services["vendors"].create(VendorRiskCreate(**{'name': 'Vendor Risk Record Alpha', 'category': 'governance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Vendor Risk.'}))
        services["vendors"].create(VendorRiskCreate(**{'name': 'Vendor Risk Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Risk.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(SecReportCreate(**{'name': 'SOC Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for SOC Reports.'}))
        services["reports"].create(SecReportCreate(**{'name': 'SOC Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for SOC Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(SecSettingCreate(**{'name': 'SOC Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for SOC Config.'}))
        services["settings"].create(SecSettingCreate(**{'name': 'SOC Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for SOC Config.'}))
        inserted += 2
    return inserted

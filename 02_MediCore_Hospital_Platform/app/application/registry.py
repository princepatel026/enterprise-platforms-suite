"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.patients import PatientRecordCreate
from app.application.services.patients import PatientRecordService
from app.infrastructure.repositories.patients import SQLitePatientRecordRepository
from app.presentation.routers.patients import build_patients_router
from app.application.schemas.doctors import DoctorProfileCreate
from app.application.services.doctors import DoctorProfileService
from app.infrastructure.repositories.doctors import SQLiteDoctorProfileRepository
from app.presentation.routers.doctors import build_doctors_router
from app.application.schemas.appointments import AppointmentCreate
from app.application.services.appointments import AppointmentService
from app.infrastructure.repositories.appointments import SQLiteAppointmentRepository
from app.presentation.routers.appointments import build_appointments_router
from app.application.schemas.wards import WardUnitCreate
from app.application.services.wards import WardUnitService
from app.infrastructure.repositories.wards import SQLiteWardUnitRepository
from app.presentation.routers.wards import build_wards_router
from app.application.schemas.beds import BedAllocationCreate
from app.application.services.beds import BedAllocationService
from app.infrastructure.repositories.beds import SQLiteBedAllocationRepository
from app.presentation.routers.beds import build_beds_router
from app.application.schemas.triage import TriageCaseCreate
from app.application.services.triage import TriageCaseService
from app.infrastructure.repositories.triage import SQLiteTriageCaseRepository
from app.presentation.routers.triage import build_triage_router
from app.application.schemas.admissions import AdmissionLogCreate
from app.application.services.admissions import AdmissionLogService
from app.infrastructure.repositories.admissions import SQLiteAdmissionLogRepository
from app.presentation.routers.admissions import build_admissions_router
from app.application.schemas.discharges import DischargePlanCreate
from app.application.services.discharges import DischargePlanService
from app.infrastructure.repositories.discharges import SQLiteDischargePlanRepository
from app.presentation.routers.discharges import build_discharges_router
from app.application.schemas.prescriptions import PrescriptionCreate
from app.application.services.prescriptions import PrescriptionService
from app.infrastructure.repositories.prescriptions import SQLitePrescriptionRepository
from app.presentation.routers.prescriptions import build_prescriptions_router
from app.application.schemas.pharmacy_stock import PharmacyItemCreate
from app.application.services.pharmacy_stock import PharmacyItemService
from app.infrastructure.repositories.pharmacy_stock import SQLitePharmacyItemRepository
from app.presentation.routers.pharmacy_stock import build_pharmacy_stock_router
from app.application.schemas.lab_orders import LabOrderCreate
from app.application.services.lab_orders import LabOrderService
from app.infrastructure.repositories.lab_orders import SQLiteLabOrderRepository
from app.presentation.routers.lab_orders import build_lab_orders_router
from app.application.schemas.lab_results import LabResultCreate
from app.application.services.lab_results import LabResultService
from app.infrastructure.repositories.lab_results import SQLiteLabResultRepository
from app.presentation.routers.lab_results import build_lab_results_router
from app.application.schemas.radiology import RadiologyScanCreate
from app.application.services.radiology import RadiologyScanService
from app.infrastructure.repositories.radiology import SQLiteRadiologyScanRepository
from app.presentation.routers.radiology import build_radiology_router
from app.application.schemas.vitals import VitalsLogCreate
from app.application.services.vitals import VitalsLogService
from app.infrastructure.repositories.vitals import SQLiteVitalsLogRepository
from app.presentation.routers.vitals import build_vitals_router
from app.application.schemas.surgeries import SurgeryScheduleCreate
from app.application.services.surgeries import SurgeryScheduleService
from app.infrastructure.repositories.surgeries import SQLiteSurgeryScheduleRepository
from app.presentation.routers.surgeries import build_surgeries_router
from app.application.schemas.operating_rooms import OperatingRoomCreate
from app.application.services.operating_rooms import OperatingRoomService
from app.infrastructure.repositories.operating_rooms import SQLiteOperatingRoomRepository
from app.presentation.routers.operating_rooms import build_operating_rooms_router
from app.application.schemas.nursing_shifts import NursingShiftCreate
from app.application.services.nursing_shifts import NursingShiftService
from app.infrastructure.repositories.nursing_shifts import SQLiteNursingShiftRepository
from app.presentation.routers.nursing_shifts import build_nursing_shifts_router
from app.application.schemas.blood_bank import BloodUnitCreate
from app.application.services.blood_bank import BloodUnitService
from app.infrastructure.repositories.blood_bank import SQLiteBloodUnitRepository
from app.presentation.routers.blood_bank import build_blood_bank_router
from app.application.schemas.ambulances import AmbulanceUnitCreate
from app.application.services.ambulances import AmbulanceUnitService
from app.infrastructure.repositories.ambulances import SQLiteAmbulanceUnitRepository
from app.presentation.routers.ambulances import build_ambulances_router
from app.application.schemas.vaccinations import VaccineRecordCreate
from app.application.services.vaccinations import VaccineRecordService
from app.infrastructure.repositories.vaccinations import SQLiteVaccineRecordRepository
from app.presentation.routers.vaccinations import build_vaccinations_router
from app.application.schemas.allergies import AllergyRecordCreate
from app.application.services.allergies import AllergyRecordService
from app.infrastructure.repositories.allergies import SQLiteAllergyRecordRepository
from app.presentation.routers.allergies import build_allergies_router
from app.application.schemas.diagnoses import DiagnosisEntryCreate
from app.application.services.diagnoses import DiagnosisEntryService
from app.infrastructure.repositories.diagnoses import SQLiteDiagnosisEntryRepository
from app.presentation.routers.diagnoses import build_diagnoses_router
from app.application.schemas.referrals import ReferralCaseCreate
from app.application.services.referrals import ReferralCaseService
from app.infrastructure.repositories.referrals import SQLiteReferralCaseRepository
from app.presentation.routers.referrals import build_referrals_router
from app.application.schemas.insurance import InsuranceClaimCreate
from app.application.services.insurance import InsuranceClaimService
from app.infrastructure.repositories.insurance import SQLiteInsuranceClaimRepository
from app.presentation.routers.insurance import build_insurance_router
from app.application.schemas.invoices import HospitalInvoiceCreate
from app.application.services.invoices import HospitalInvoiceService
from app.infrastructure.repositories.invoices import SQLiteHospitalInvoiceRepository
from app.presentation.routers.invoices import build_invoices_router
from app.application.schemas.payments import PaymentEntryCreate
from app.application.services.payments import PaymentEntryService
from app.infrastructure.repositories.payments import SQLitePaymentEntryRepository
from app.presentation.routers.payments import build_payments_router
from app.application.schemas.telehealth import TelehealthCallCreate
from app.application.services.telehealth import TelehealthCallService
from app.infrastructure.repositories.telehealth import SQLiteTelehealthCallRepository
from app.presentation.routers.telehealth import build_telehealth_router
from app.application.schemas.equipment import MedicalDeviceCreate
from app.application.services.equipment import MedicalDeviceService
from app.infrastructure.repositories.equipment import SQLiteMedicalDeviceRepository
from app.presentation.routers.equipment import build_equipment_router
from app.application.schemas.sterilization import SterileBatchCreate
from app.application.services.sterilization import SterileBatchService
from app.infrastructure.repositories.sterilization import SQLiteSterileBatchRepository
from app.presentation.routers.sterilization import build_sterilization_router
from app.application.schemas.diet_plans import DietOrderCreate
from app.application.services.diet_plans import DietOrderService
from app.infrastructure.repositories.diet_plans import SQLiteDietOrderRepository
from app.presentation.routers.diet_plans import build_diet_plans_router
from app.application.schemas.rehab import RehabSessionCreate
from app.application.services.rehab import RehabSessionService
from app.infrastructure.repositories.rehab import SQLiteRehabSessionRepository
from app.presentation.routers.rehab import build_rehab_router
from app.application.schemas.icu_logs import IcuObservationCreate
from app.application.services.icu_logs import IcuObservationService
from app.infrastructure.repositories.icu_logs import SQLiteIcuObservationRepository
from app.presentation.routers.icu_logs import build_icu_logs_router
from app.application.schemas.mortuary import MortuaryRecordCreate
from app.application.services.mortuary import MortuaryRecordService
from app.infrastructure.repositories.mortuary import SQLiteMortuaryRecordRepository
from app.presentation.routers.mortuary import build_mortuary_router
from app.application.schemas.feedback import PatientFeedbackCreate
from app.application.services.feedback import PatientFeedbackService
from app.infrastructure.repositories.feedback import SQLitePatientFeedbackRepository
from app.presentation.routers.feedback import build_feedback_router
from app.application.schemas.incidents import SafetyIncidentCreate
from app.application.services.incidents import SafetyIncidentService
from app.infrastructure.repositories.incidents import SQLiteSafetyIncidentRepository
from app.presentation.routers.incidents import build_incidents_router
from app.application.schemas.audits import ClinicalAuditCreate
from app.application.services.audits import ClinicalAuditService
from app.infrastructure.repositories.audits import SQLiteClinicalAuditRepository
from app.presentation.routers.audits import build_audits_router
from app.application.schemas.consent_forms import ConsentFormCreate
from app.application.services.consent_forms import ConsentFormService
from app.infrastructure.repositories.consent_forms import SQLiteConsentFormRepository
from app.presentation.routers.consent_forms import build_consent_forms_router
from app.application.schemas.suppliers import MedSupplierCreate
from app.application.services.suppliers import MedSupplierService
from app.infrastructure.repositories.suppliers import SQLiteMedSupplierRepository
from app.presentation.routers.suppliers import build_suppliers_router
from app.application.schemas.reports import ClinicalReportCreate
from app.application.services.reports import ClinicalReportService
from app.infrastructure.repositories.reports import SQLiteClinicalReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import HospitalSettingCreate
from app.application.services.settings import HospitalSettingService
from app.infrastructure.repositories.settings import SQLiteHospitalSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "patients",
    "title": "Patients",
    "group": "Clinical",
    "icon": "🧑",
    "desc": "Manage patients records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Patients Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Patients."
    }
  },
  {
    "key": "doctors",
    "title": "Doctors",
    "group": "Clinical",
    "icon": "🩺",
    "desc": "Manage doctors records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Doctors Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Doctors."
    }
  },
  {
    "key": "appointments",
    "title": "Appointments",
    "group": "Clinical",
    "icon": "📅",
    "desc": "Manage appointments records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Appointments Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Appointments."
    }
  },
  {
    "key": "wards",
    "title": "Wards",
    "group": "Facilities",
    "icon": "🏨",
    "desc": "Manage wards records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Wards Record Alpha",
      "category": "facilities",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Wards."
    }
  },
  {
    "key": "beds",
    "title": "Beds",
    "group": "Facilities",
    "icon": "🛏️",
    "desc": "Manage beds records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Beds Record Alpha",
      "category": "facilities",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Beds."
    }
  },
  {
    "key": "triage",
    "title": "Triage Queue",
    "group": "Emergency",
    "icon": "🚑",
    "desc": "Manage triage queue records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Triage Queue Record Alpha",
      "category": "emergency",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Triage Queue."
    }
  },
  {
    "key": "admissions",
    "title": "Admissions",
    "group": "Clinical",
    "icon": "📋",
    "desc": "Manage admissions records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Admissions Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Admissions."
    }
  },
  {
    "key": "discharges",
    "title": "Discharges",
    "group": "Clinical",
    "icon": "✅",
    "desc": "Manage discharges records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Discharges Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Discharges."
    }
  },
  {
    "key": "prescriptions",
    "title": "Prescriptions",
    "group": "Pharmacy",
    "icon": "💊",
    "desc": "Manage prescriptions records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Prescriptions Record Alpha",
      "category": "pharmacy",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Prescriptions."
    }
  },
  {
    "key": "pharmacy_stock",
    "title": "Pharmacy Stock",
    "group": "Pharmacy",
    "icon": "🧪",
    "desc": "Manage pharmacy stock records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pharmacy Stock Record Alpha",
      "category": "pharmacy",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Pharmacy Stock."
    }
  },
  {
    "key": "lab_orders",
    "title": "Lab Orders",
    "group": "Diagnostics",
    "icon": "🔬",
    "desc": "Manage lab orders records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Lab Orders Record Alpha",
      "category": "diagnostics",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Lab Orders."
    }
  },
  {
    "key": "lab_results",
    "title": "Lab Results",
    "group": "Diagnostics",
    "icon": "📊",
    "desc": "Manage lab results records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Lab Results Record Alpha",
      "category": "diagnostics",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Lab Results."
    }
  },
  {
    "key": "radiology",
    "title": "Radiology",
    "group": "Diagnostics",
    "icon": "🩻",
    "desc": "Manage radiology records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Radiology Record Alpha",
      "category": "diagnostics",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Radiology."
    }
  },
  {
    "key": "vitals",
    "title": "Vitals Monitor",
    "group": "Clinical",
    "icon": "❤️",
    "desc": "Manage vitals monitor records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vitals Monitor Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Vitals Monitor."
    }
  },
  {
    "key": "surgeries",
    "title": "Surgeries",
    "group": "Operations",
    "icon": "⚕️",
    "desc": "Manage surgeries records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Surgeries Record Alpha",
      "category": "operations",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Surgeries."
    }
  },
  {
    "key": "operating_rooms",
    "title": "Operating Rooms",
    "group": "Facilities",
    "icon": "🚪",
    "desc": "Manage operating rooms records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Operating Rooms Record Alpha",
      "category": "facilities",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Operating Rooms."
    }
  },
  {
    "key": "nursing_shifts",
    "title": "Nursing Shifts",
    "group": "Staff",
    "icon": "👩‍⚕️",
    "desc": "Manage nursing shifts records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Nursing Shifts Record Alpha",
      "category": "staff",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Nursing Shifts."
    }
  },
  {
    "key": "blood_bank",
    "title": "Blood Bank",
    "group": "Emergency",
    "icon": "🩸",
    "desc": "Manage blood bank records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Blood Bank Record Alpha",
      "category": "emergency",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Blood Bank."
    }
  },
  {
    "key": "ambulances",
    "title": "Ambulances",
    "group": "Emergency",
    "icon": "🚨",
    "desc": "Manage ambulances records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Ambulances Record Alpha",
      "category": "emergency",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Ambulances."
    }
  },
  {
    "key": "vaccinations",
    "title": "Vaccinations",
    "group": "Preventive",
    "icon": "💉",
    "desc": "Manage vaccinations records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vaccinations Record Alpha",
      "category": "preventive",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Vaccinations."
    }
  },
  {
    "key": "allergies",
    "title": "Allergies",
    "group": "Clinical",
    "icon": "⚠️",
    "desc": "Manage allergies records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Allergies Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Allergies."
    }
  },
  {
    "key": "diagnoses",
    "title": "Diagnoses",
    "group": "Clinical",
    "icon": "📑",
    "desc": "Manage diagnoses records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Diagnoses Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Diagnoses."
    }
  },
  {
    "key": "referrals",
    "title": "Referrals",
    "group": "Clinical",
    "icon": "🔁",
    "desc": "Manage referrals records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Referrals Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Referrals."
    }
  },
  {
    "key": "insurance",
    "title": "Insurance Claims",
    "group": "Billing",
    "icon": "🛡️",
    "desc": "Manage insurance claims records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Insurance Claims Record Alpha",
      "category": "billing",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Insurance Claims."
    }
  },
  {
    "key": "invoices",
    "title": "Patient Billing",
    "group": "Billing",
    "icon": "🧾",
    "desc": "Manage patient billing records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Patient Billing Record Alpha",
      "category": "billing",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Patient Billing."
    }
  },
  {
    "key": "payments",
    "title": "Payments",
    "group": "Billing",
    "icon": "💳",
    "desc": "Manage payments records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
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
      "category": "billing",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Payments."
    }
  },
  {
    "key": "telehealth",
    "title": "Telehealth",
    "group": "Clinical",
    "icon": "📱",
    "desc": "Manage telehealth records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Telehealth Record Alpha",
      "category": "clinical",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Telehealth."
    }
  },
  {
    "key": "equipment",
    "title": "Medical Devices",
    "group": "Facilities",
    "icon": "⚙️",
    "desc": "Manage medical devices records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Medical Devices Record Alpha",
      "category": "facilities",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for Medical Devices."
    }
  },
  {
    "key": "sterilization",
    "title": "Sterilization",
    "group": "Operations",
    "icon": "🧼",
    "desc": "Manage sterilization records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Sterilization Record Alpha",
      "category": "operations",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Sterilization."
    }
  },
  {
    "key": "diet_plans",
    "title": "Diet Plans",
    "group": "Wellness",
    "icon": "🥗",
    "desc": "Manage diet plans records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Diet Plans Record Alpha",
      "category": "wellness",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Diet Plans."
    }
  },
  {
    "key": "rehab",
    "title": "Rehab Therapy",
    "group": "Wellness",
    "icon": "🏃",
    "desc": "Manage rehab therapy records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Rehab Therapy Record Alpha",
      "category": "wellness",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Rehab Therapy."
    }
  },
  {
    "key": "icu_logs",
    "title": "ICU Logs",
    "group": "Emergency",
    "icon": "📈",
    "desc": "Manage icu logs records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "ICU Logs Record Alpha",
      "category": "emergency",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for ICU Logs."
    }
  },
  {
    "key": "mortuary",
    "title": "Records Vault",
    "group": "Compliance",
    "icon": "🗄️",
    "desc": "Manage records vault records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Records Vault Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Records Vault."
    }
  },
  {
    "key": "feedback",
    "title": "Patient Feedback",
    "group": "Quality",
    "icon": "⭐",
    "desc": "Manage patient feedback records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Patient Feedback Record Alpha",
      "category": "quality",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Patient Feedback."
    }
  },
  {
    "key": "incidents",
    "title": "Safety Incidents",
    "group": "Compliance",
    "icon": "🔒",
    "desc": "Manage safety incidents records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Safety Incidents Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Safety Incidents."
    }
  },
  {
    "key": "audits",
    "title": "Clinical Audits",
    "group": "Compliance",
    "icon": "📝",
    "desc": "Manage clinical audits records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Clinical Audits Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Clinical Audits."
    }
  },
  {
    "key": "consent_forms",
    "title": "Consent Forms",
    "group": "Compliance",
    "icon": "✍️",
    "desc": "Manage consent forms records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Consent Forms Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Consent Forms."
    }
  },
  {
    "key": "suppliers",
    "title": "Med Suppliers",
    "group": "Pharmacy",
    "icon": "📦",
    "desc": "Manage med suppliers records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Med Suppliers Record Alpha",
      "category": "pharmacy",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Med Suppliers."
    }
  },
  {
    "key": "reports",
    "title": "Clinical Reports",
    "group": "Analytics",
    "icon": "📉",
    "desc": "Manage clinical reports records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Clinical Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for Clinical Reports."
    }
  },
  {
    "key": "settings",
    "title": "Hospital Config",
    "group": "Platform",
    "icon": "🔧",
    "desc": "Manage hospital config records, workflow status, analytics, and exports inside MediCore Hospital Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Hospital Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for Hospital Config."
    }
  }
]

MODULE_SPECS = [
    ("patients", SQLitePatientRecordRepository, PatientRecordService, build_patients_router),
    ("doctors", SQLiteDoctorProfileRepository, DoctorProfileService, build_doctors_router),
    ("appointments", SQLiteAppointmentRepository, AppointmentService, build_appointments_router),
    ("wards", SQLiteWardUnitRepository, WardUnitService, build_wards_router),
    ("beds", SQLiteBedAllocationRepository, BedAllocationService, build_beds_router),
    ("triage", SQLiteTriageCaseRepository, TriageCaseService, build_triage_router),
    ("admissions", SQLiteAdmissionLogRepository, AdmissionLogService, build_admissions_router),
    ("discharges", SQLiteDischargePlanRepository, DischargePlanService, build_discharges_router),
    ("prescriptions", SQLitePrescriptionRepository, PrescriptionService, build_prescriptions_router),
    ("pharmacy_stock", SQLitePharmacyItemRepository, PharmacyItemService, build_pharmacy_stock_router),
    ("lab_orders", SQLiteLabOrderRepository, LabOrderService, build_lab_orders_router),
    ("lab_results", SQLiteLabResultRepository, LabResultService, build_lab_results_router),
    ("radiology", SQLiteRadiologyScanRepository, RadiologyScanService, build_radiology_router),
    ("vitals", SQLiteVitalsLogRepository, VitalsLogService, build_vitals_router),
    ("surgeries", SQLiteSurgeryScheduleRepository, SurgeryScheduleService, build_surgeries_router),
    ("operating_rooms", SQLiteOperatingRoomRepository, OperatingRoomService, build_operating_rooms_router),
    ("nursing_shifts", SQLiteNursingShiftRepository, NursingShiftService, build_nursing_shifts_router),
    ("blood_bank", SQLiteBloodUnitRepository, BloodUnitService, build_blood_bank_router),
    ("ambulances", SQLiteAmbulanceUnitRepository, AmbulanceUnitService, build_ambulances_router),
    ("vaccinations", SQLiteVaccineRecordRepository, VaccineRecordService, build_vaccinations_router),
    ("allergies", SQLiteAllergyRecordRepository, AllergyRecordService, build_allergies_router),
    ("diagnoses", SQLiteDiagnosisEntryRepository, DiagnosisEntryService, build_diagnoses_router),
    ("referrals", SQLiteReferralCaseRepository, ReferralCaseService, build_referrals_router),
    ("insurance", SQLiteInsuranceClaimRepository, InsuranceClaimService, build_insurance_router),
    ("invoices", SQLiteHospitalInvoiceRepository, HospitalInvoiceService, build_invoices_router),
    ("payments", SQLitePaymentEntryRepository, PaymentEntryService, build_payments_router),
    ("telehealth", SQLiteTelehealthCallRepository, TelehealthCallService, build_telehealth_router),
    ("equipment", SQLiteMedicalDeviceRepository, MedicalDeviceService, build_equipment_router),
    ("sterilization", SQLiteSterileBatchRepository, SterileBatchService, build_sterilization_router),
    ("diet_plans", SQLiteDietOrderRepository, DietOrderService, build_diet_plans_router),
    ("rehab", SQLiteRehabSessionRepository, RehabSessionService, build_rehab_router),
    ("icu_logs", SQLiteIcuObservationRepository, IcuObservationService, build_icu_logs_router),
    ("mortuary", SQLiteMortuaryRecordRepository, MortuaryRecordService, build_mortuary_router),
    ("feedback", SQLitePatientFeedbackRepository, PatientFeedbackService, build_feedback_router),
    ("incidents", SQLiteSafetyIncidentRepository, SafetyIncidentService, build_incidents_router),
    ("audits", SQLiteClinicalAuditRepository, ClinicalAuditService, build_audits_router),
    ("consent_forms", SQLiteConsentFormRepository, ConsentFormService, build_consent_forms_router),
    ("suppliers", SQLiteMedSupplierRepository, MedSupplierService, build_suppliers_router),
    ("reports", SQLiteClinicalReportRepository, ClinicalReportService, build_reports_router),
    ("settings", SQLiteHospitalSettingRepository, HospitalSettingService, build_settings_router),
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
    if services["patients"].repo.count_items() == 0:
        services["patients"].create(PatientRecordCreate(**{'name': 'Patients Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Patients.'}))
        services["patients"].create(PatientRecordCreate(**{'name': 'Patients Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Patients.'}))
        inserted += 2
    if services["doctors"].repo.count_items() == 0:
        services["doctors"].create(DoctorProfileCreate(**{'name': 'Doctors Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Doctors.'}))
        services["doctors"].create(DoctorProfileCreate(**{'name': 'Doctors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Doctors.'}))
        inserted += 2
    if services["appointments"].repo.count_items() == 0:
        services["appointments"].create(AppointmentCreate(**{'name': 'Appointments Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Appointments.'}))
        services["appointments"].create(AppointmentCreate(**{'name': 'Appointments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Appointments.'}))
        inserted += 2
    if services["wards"].repo.count_items() == 0:
        services["wards"].create(WardUnitCreate(**{'name': 'Wards Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Wards.'}))
        services["wards"].create(WardUnitCreate(**{'name': 'Wards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Wards.'}))
        inserted += 2
    if services["beds"].repo.count_items() == 0:
        services["beds"].create(BedAllocationCreate(**{'name': 'Beds Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Beds.'}))
        services["beds"].create(BedAllocationCreate(**{'name': 'Beds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Beds.'}))
        inserted += 2
    if services["triage"].repo.count_items() == 0:
        services["triage"].create(TriageCaseCreate(**{'name': 'Triage Queue Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Triage Queue.'}))
        services["triage"].create(TriageCaseCreate(**{'name': 'Triage Queue Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Triage Queue.'}))
        inserted += 2
    if services["admissions"].repo.count_items() == 0:
        services["admissions"].create(AdmissionLogCreate(**{'name': 'Admissions Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Admissions.'}))
        services["admissions"].create(AdmissionLogCreate(**{'name': 'Admissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Admissions.'}))
        inserted += 2
    if services["discharges"].repo.count_items() == 0:
        services["discharges"].create(DischargePlanCreate(**{'name': 'Discharges Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Discharges.'}))
        services["discharges"].create(DischargePlanCreate(**{'name': 'Discharges Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Discharges.'}))
        inserted += 2
    if services["prescriptions"].repo.count_items() == 0:
        services["prescriptions"].create(PrescriptionCreate(**{'name': 'Prescriptions Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Prescriptions.'}))
        services["prescriptions"].create(PrescriptionCreate(**{'name': 'Prescriptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Prescriptions.'}))
        inserted += 2
    if services["pharmacy_stock"].repo.count_items() == 0:
        services["pharmacy_stock"].create(PharmacyItemCreate(**{'name': 'Pharmacy Stock Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Pharmacy Stock.'}))
        services["pharmacy_stock"].create(PharmacyItemCreate(**{'name': 'Pharmacy Stock Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Pharmacy Stock.'}))
        inserted += 2
    if services["lab_orders"].repo.count_items() == 0:
        services["lab_orders"].create(LabOrderCreate(**{'name': 'Lab Orders Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Lab Orders.'}))
        services["lab_orders"].create(LabOrderCreate(**{'name': 'Lab Orders Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Lab Orders.'}))
        inserted += 2
    if services["lab_results"].repo.count_items() == 0:
        services["lab_results"].create(LabResultCreate(**{'name': 'Lab Results Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Lab Results.'}))
        services["lab_results"].create(LabResultCreate(**{'name': 'Lab Results Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Lab Results.'}))
        inserted += 2
    if services["radiology"].repo.count_items() == 0:
        services["radiology"].create(RadiologyScanCreate(**{'name': 'Radiology Record Alpha', 'category': 'diagnostics', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Radiology.'}))
        services["radiology"].create(RadiologyScanCreate(**{'name': 'Radiology Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Radiology.'}))
        inserted += 2
    if services["vitals"].repo.count_items() == 0:
        services["vitals"].create(VitalsLogCreate(**{'name': 'Vitals Monitor Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Vitals Monitor.'}))
        services["vitals"].create(VitalsLogCreate(**{'name': 'Vitals Monitor Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Vitals Monitor.'}))
        inserted += 2
    if services["surgeries"].repo.count_items() == 0:
        services["surgeries"].create(SurgeryScheduleCreate(**{'name': 'Surgeries Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Surgeries.'}))
        services["surgeries"].create(SurgeryScheduleCreate(**{'name': 'Surgeries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Surgeries.'}))
        inserted += 2
    if services["operating_rooms"].repo.count_items() == 0:
        services["operating_rooms"].create(OperatingRoomCreate(**{'name': 'Operating Rooms Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Operating Rooms.'}))
        services["operating_rooms"].create(OperatingRoomCreate(**{'name': 'Operating Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Operating Rooms.'}))
        inserted += 2
    if services["nursing_shifts"].repo.count_items() == 0:
        services["nursing_shifts"].create(NursingShiftCreate(**{'name': 'Nursing Shifts Record Alpha', 'category': 'staff', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Nursing Shifts.'}))
        services["nursing_shifts"].create(NursingShiftCreate(**{'name': 'Nursing Shifts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Nursing Shifts.'}))
        inserted += 2
    if services["blood_bank"].repo.count_items() == 0:
        services["blood_bank"].create(BloodUnitCreate(**{'name': 'Blood Bank Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Blood Bank.'}))
        services["blood_bank"].create(BloodUnitCreate(**{'name': 'Blood Bank Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Blood Bank.'}))
        inserted += 2
    if services["ambulances"].repo.count_items() == 0:
        services["ambulances"].create(AmbulanceUnitCreate(**{'name': 'Ambulances Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Ambulances.'}))
        services["ambulances"].create(AmbulanceUnitCreate(**{'name': 'Ambulances Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Ambulances.'}))
        inserted += 2
    if services["vaccinations"].repo.count_items() == 0:
        services["vaccinations"].create(VaccineRecordCreate(**{'name': 'Vaccinations Record Alpha', 'category': 'preventive', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Vaccinations.'}))
        services["vaccinations"].create(VaccineRecordCreate(**{'name': 'Vaccinations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Vaccinations.'}))
        inserted += 2
    if services["allergies"].repo.count_items() == 0:
        services["allergies"].create(AllergyRecordCreate(**{'name': 'Allergies Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Allergies.'}))
        services["allergies"].create(AllergyRecordCreate(**{'name': 'Allergies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Allergies.'}))
        inserted += 2
    if services["diagnoses"].repo.count_items() == 0:
        services["diagnoses"].create(DiagnosisEntryCreate(**{'name': 'Diagnoses Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Diagnoses.'}))
        services["diagnoses"].create(DiagnosisEntryCreate(**{'name': 'Diagnoses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Diagnoses.'}))
        inserted += 2
    if services["referrals"].repo.count_items() == 0:
        services["referrals"].create(ReferralCaseCreate(**{'name': 'Referrals Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Referrals.'}))
        services["referrals"].create(ReferralCaseCreate(**{'name': 'Referrals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Referrals.'}))
        inserted += 2
    if services["insurance"].repo.count_items() == 0:
        services["insurance"].create(InsuranceClaimCreate(**{'name': 'Insurance Claims Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Insurance Claims.'}))
        services["insurance"].create(InsuranceClaimCreate(**{'name': 'Insurance Claims Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Insurance Claims.'}))
        inserted += 2
    if services["invoices"].repo.count_items() == 0:
        services["invoices"].create(HospitalInvoiceCreate(**{'name': 'Patient Billing Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Patient Billing.'}))
        services["invoices"].create(HospitalInvoiceCreate(**{'name': 'Patient Billing Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Patient Billing.'}))
        inserted += 2
    if services["payments"].repo.count_items() == 0:
        services["payments"].create(PaymentEntryCreate(**{'name': 'Payments Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Payments.'}))
        services["payments"].create(PaymentEntryCreate(**{'name': 'Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Payments.'}))
        inserted += 2
    if services["telehealth"].repo.count_items() == 0:
        services["telehealth"].create(TelehealthCallCreate(**{'name': 'Telehealth Record Alpha', 'category': 'clinical', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Telehealth.'}))
        services["telehealth"].create(TelehealthCallCreate(**{'name': 'Telehealth Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Telehealth.'}))
        inserted += 2
    if services["equipment"].repo.count_items() == 0:
        services["equipment"].create(MedicalDeviceCreate(**{'name': 'Medical Devices Record Alpha', 'category': 'facilities', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Medical Devices.'}))
        services["equipment"].create(MedicalDeviceCreate(**{'name': 'Medical Devices Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Medical Devices.'}))
        inserted += 2
    if services["sterilization"].repo.count_items() == 0:
        services["sterilization"].create(SterileBatchCreate(**{'name': 'Sterilization Record Alpha', 'category': 'operations', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Sterilization.'}))
        services["sterilization"].create(SterileBatchCreate(**{'name': 'Sterilization Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Sterilization.'}))
        inserted += 2
    if services["diet_plans"].repo.count_items() == 0:
        services["diet_plans"].create(DietOrderCreate(**{'name': 'Diet Plans Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Diet Plans.'}))
        services["diet_plans"].create(DietOrderCreate(**{'name': 'Diet Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Diet Plans.'}))
        inserted += 2
    if services["rehab"].repo.count_items() == 0:
        services["rehab"].create(RehabSessionCreate(**{'name': 'Rehab Therapy Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Rehab Therapy.'}))
        services["rehab"].create(RehabSessionCreate(**{'name': 'Rehab Therapy Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Rehab Therapy.'}))
        inserted += 2
    if services["icu_logs"].repo.count_items() == 0:
        services["icu_logs"].create(IcuObservationCreate(**{'name': 'ICU Logs Record Alpha', 'category': 'emergency', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for ICU Logs.'}))
        services["icu_logs"].create(IcuObservationCreate(**{'name': 'ICU Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for ICU Logs.'}))
        inserted += 2
    if services["mortuary"].repo.count_items() == 0:
        services["mortuary"].create(MortuaryRecordCreate(**{'name': 'Records Vault Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Records Vault.'}))
        services["mortuary"].create(MortuaryRecordCreate(**{'name': 'Records Vault Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Records Vault.'}))
        inserted += 2
    if services["feedback"].repo.count_items() == 0:
        services["feedback"].create(PatientFeedbackCreate(**{'name': 'Patient Feedback Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Patient Feedback.'}))
        services["feedback"].create(PatientFeedbackCreate(**{'name': 'Patient Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Patient Feedback.'}))
        inserted += 2
    if services["incidents"].repo.count_items() == 0:
        services["incidents"].create(SafetyIncidentCreate(**{'name': 'Safety Incidents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Safety Incidents.'}))
        services["incidents"].create(SafetyIncidentCreate(**{'name': 'Safety Incidents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Safety Incidents.'}))
        inserted += 2
    if services["audits"].repo.count_items() == 0:
        services["audits"].create(ClinicalAuditCreate(**{'name': 'Clinical Audits Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Clinical Audits.'}))
        services["audits"].create(ClinicalAuditCreate(**{'name': 'Clinical Audits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Clinical Audits.'}))
        inserted += 2
    if services["consent_forms"].repo.count_items() == 0:
        services["consent_forms"].create(ConsentFormCreate(**{'name': 'Consent Forms Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Consent Forms.'}))
        services["consent_forms"].create(ConsentFormCreate(**{'name': 'Consent Forms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Consent Forms.'}))
        inserted += 2
    if services["suppliers"].repo.count_items() == 0:
        services["suppliers"].create(MedSupplierCreate(**{'name': 'Med Suppliers Record Alpha', 'category': 'pharmacy', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Med Suppliers.'}))
        services["suppliers"].create(MedSupplierCreate(**{'name': 'Med Suppliers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Med Suppliers.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(ClinicalReportCreate(**{'name': 'Clinical Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Clinical Reports.'}))
        services["reports"].create(ClinicalReportCreate(**{'name': 'Clinical Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Clinical Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(HospitalSettingCreate(**{'name': 'Hospital Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Hospital Config.'}))
        services["settings"].create(HospitalSettingCreate(**{'name': 'Hospital Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Hospital Config.'}))
        inserted += 2
    return inserted

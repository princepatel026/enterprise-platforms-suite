"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.employees import EmployeeRecordCreate
from app.application.services.employees import EmployeeRecordService
from app.infrastructure.repositories.employees import SQLiteEmployeeRecordRepository
from app.presentation.routers.employees import build_employees_router
from app.application.schemas.departments import OrgDepartmentCreate
from app.application.services.departments import OrgDepartmentService
from app.infrastructure.repositories.departments import SQLiteOrgDepartmentRepository
from app.presentation.routers.departments import build_departments_router
from app.application.schemas.positions import JobPositionCreate
from app.application.services.positions import JobPositionService
from app.infrastructure.repositories.positions import SQLiteJobPositionRepository
from app.presentation.routers.positions import build_positions_router
from app.application.schemas.locations import OfficeLocationCreate
from app.application.services.locations import OfficeLocationService
from app.infrastructure.repositories.locations import SQLiteOfficeLocationRepository
from app.presentation.routers.locations import build_locations_router
from app.application.schemas.candidates import CandidateCreate
from app.application.services.candidates import CandidateService
from app.infrastructure.repositories.candidates import SQLiteCandidateRepository
from app.presentation.routers.candidates import build_candidates_router
from app.application.schemas.requisitions import JobRequisitionCreate
from app.application.services.requisitions import JobRequisitionService
from app.infrastructure.repositories.requisitions import SQLiteJobRequisitionRepository
from app.presentation.routers.requisitions import build_requisitions_router
from app.application.schemas.applications import JobApplicationCreate
from app.application.services.applications import JobApplicationService
from app.infrastructure.repositories.applications import SQLiteJobApplicationRepository
from app.presentation.routers.applications import build_applications_router
from app.application.schemas.interviews import InterviewRoundCreate
from app.application.services.interviews import InterviewRoundService
from app.infrastructure.repositories.interviews import SQLiteInterviewRoundRepository
from app.presentation.routers.interviews import build_interviews_router
from app.application.schemas.offers import OfferLetterCreate
from app.application.services.offers import OfferLetterService
from app.infrastructure.repositories.offers import SQLiteOfferLetterRepository
from app.presentation.routers.offers import build_offers_router
from app.application.schemas.onboarding import OnboardingTaskCreate
from app.application.services.onboarding import OnboardingTaskService
from app.infrastructure.repositories.onboarding import SQLiteOnboardingTaskRepository
from app.presentation.routers.onboarding import build_onboarding_router
from app.application.schemas.offboarding import OffboardingTaskCreate
from app.application.services.offboarding import OffboardingTaskService
from app.infrastructure.repositories.offboarding import SQLiteOffboardingTaskRepository
from app.presentation.routers.offboarding import build_offboarding_router
from app.application.schemas.attendance import WorkAttendanceCreate
from app.application.services.attendance import WorkAttendanceService
from app.infrastructure.repositories.attendance import SQLiteWorkAttendanceRepository
from app.presentation.routers.attendance import build_attendance_router
from app.application.schemas.timesheets import TimesheetLogCreate
from app.application.services.timesheets import TimesheetLogService
from app.infrastructure.repositories.timesheets import SQLiteTimesheetLogRepository
from app.presentation.routers.timesheets import build_timesheets_router
from app.application.schemas.leaves import LeaveRequestCreate
from app.application.services.leaves import LeaveRequestService
from app.infrastructure.repositories.leaves import SQLiteLeaveRequestRepository
from app.presentation.routers.leaves import build_leaves_router
from app.application.schemas.holidays import HolidayEntryCreate
from app.application.services.holidays import HolidayEntryService
from app.infrastructure.repositories.holidays import SQLiteHolidayEntryRepository
from app.presentation.routers.holidays import build_holidays_router
from app.application.schemas.shifts import ShiftScheduleCreate
from app.application.services.shifts import ShiftScheduleService
from app.infrastructure.repositories.shifts import SQLiteShiftScheduleRepository
from app.presentation.routers.shifts import build_shifts_router
from app.application.schemas.overtime import OvertimeLogCreate
from app.application.services.overtime import OvertimeLogService
from app.infrastructure.repositories.overtime import SQLiteOvertimeLogRepository
from app.presentation.routers.overtime import build_overtime_router
from app.application.schemas.payroll import PayrollRunCreate
from app.application.services.payroll import PayrollRunService
from app.infrastructure.repositories.payroll import SQLitePayrollRunRepository
from app.presentation.routers.payroll import build_payroll_router
from app.application.schemas.payslips import PayslipRecordCreate
from app.application.services.payslips import PayslipRecordService
from app.infrastructure.repositories.payslips import SQLitePayslipRecordRepository
from app.presentation.routers.payslips import build_payslips_router
from app.application.schemas.bonuses import BonusAwardCreate
from app.application.services.bonuses import BonusAwardService
from app.infrastructure.repositories.bonuses import SQLiteBonusAwardRepository
from app.presentation.routers.bonuses import build_bonuses_router
from app.application.schemas.deductions import TaxDeductionCreate
from app.application.services.deductions import TaxDeductionService
from app.infrastructure.repositories.deductions import SQLiteTaxDeductionRepository
from app.presentation.routers.deductions import build_deductions_router
from app.application.schemas.benefits import BenefitPlanCreate
from app.application.services.benefits import BenefitPlanService
from app.infrastructure.repositories.benefits import SQLiteBenefitPlanRepository
from app.presentation.routers.benefits import build_benefits_router
from app.application.schemas.reimburse import ExpenseClaimCreate
from app.application.services.reimburse import ExpenseClaimService
from app.infrastructure.repositories.reimburse import SQLiteExpenseClaimRepository
from app.presentation.routers.reimburse import build_reimburse_router
from app.application.schemas.goals import PerfGoalCreate
from app.application.services.goals import PerfGoalService
from app.infrastructure.repositories.goals import SQLitePerfGoalRepository
from app.presentation.routers.goals import build_goals_router
from app.application.schemas.appraisals import AppraisalCycleCreate
from app.application.services.appraisals import AppraisalCycleService
from app.infrastructure.repositories.appraisals import SQLiteAppraisalCycleRepository
from app.presentation.routers.appraisals import build_appraisals_router
from app.application.schemas.feedback import PeerFeedbackCreate
from app.application.services.feedback import PeerFeedbackService
from app.infrastructure.repositories.feedback import SQLitePeerFeedbackRepository
from app.presentation.routers.feedback import build_feedback_router
from app.application.schemas.recognition import KudosRecordCreate
from app.application.services.recognition import KudosRecordService
from app.infrastructure.repositories.recognition import SQLiteKudosRecordRepository
from app.presentation.routers.recognition import build_recognition_router
from app.application.schemas.trainings import TrainingCourseCreate
from app.application.services.trainings import TrainingCourseService
from app.infrastructure.repositories.trainings import SQLiteTrainingCourseRepository
from app.presentation.routers.trainings import build_trainings_router
from app.application.schemas.certs import StaffCertCreate
from app.application.services.certs import StaffCertService
from app.infrastructure.repositories.certs import SQLiteStaffCertRepository
from app.presentation.routers.certs import build_certs_router
from app.application.schemas.skills import SkillMatrixCreate
from app.application.services.skills import SkillMatrixService
from app.infrastructure.repositories.skills import SQLiteSkillMatrixRepository
from app.presentation.routers.skills import build_skills_router
from app.application.schemas.surveys import PulseSurveyCreate
from app.application.services.surveys import PulseSurveyService
from app.infrastructure.repositories.surveys import SQLitePulseSurveyRepository
from app.presentation.routers.surveys import build_surveys_router
from app.application.schemas.announcements import HrNoticeCreate
from app.application.services.announcements import HrNoticeService
from app.infrastructure.repositories.announcements import SQLiteHrNoticeRepository
from app.presentation.routers.announcements import build_announcements_router
from app.application.schemas.policies import HrPolicyCreate
from app.application.services.policies import HrPolicyService
from app.infrastructure.repositories.policies import SQLiteHrPolicyRepository
from app.presentation.routers.policies import build_policies_router
from app.application.schemas.documents import StaffDocumentCreate
from app.application.services.documents import StaffDocumentService
from app.infrastructure.repositories.documents import SQLiteStaffDocumentRepository
from app.presentation.routers.documents import build_documents_router
from app.application.schemas.assets import AssignedAssetCreate
from app.application.services.assets import AssignedAssetService
from app.infrastructure.repositories.assets import SQLiteAssignedAssetRepository
from app.presentation.routers.assets import build_assets_router
from app.application.schemas.grievances import HrCaseCreate
from app.application.services.grievances import HrCaseService
from app.infrastructure.repositories.grievances import SQLiteHrCaseRepository
from app.presentation.routers.grievances import build_grievances_router
from app.application.schemas.transfers import RoleTransferCreate
from app.application.services.transfers import RoleTransferService
from app.infrastructure.repositories.transfers import SQLiteRoleTransferRepository
from app.presentation.routers.transfers import build_transfers_router
from app.application.schemas.audits import HrAuditLogCreate
from app.application.services.audits import HrAuditLogService
from app.infrastructure.repositories.audits import SQLiteHrAuditLogRepository
from app.presentation.routers.audits import build_audits_router
from app.application.schemas.reports import HrReportCreate
from app.application.services.reports import HrReportService
from app.infrastructure.repositories.reports import SQLiteHrReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import HrSettingCreate
from app.application.services.settings import HrSettingService
from app.infrastructure.repositories.settings import SQLiteHrSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "employees",
    "title": "Employees",
    "group": "CoreHR",
    "icon": "🧑‍💼",
    "desc": "Manage employees records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Employees Record Alpha",
      "category": "corehr",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Employees."
    }
  },
  {
    "key": "departments",
    "title": "Departments",
    "group": "CoreHR",
    "icon": "🏢",
    "desc": "Manage departments records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Departments Record Alpha",
      "category": "corehr",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Departments."
    }
  },
  {
    "key": "positions",
    "title": "Job Positions",
    "group": "CoreHR",
    "icon": "💼",
    "desc": "Manage job positions records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Job Positions Record Alpha",
      "category": "corehr",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Job Positions."
    }
  },
  {
    "key": "locations",
    "title": "Office Locations",
    "group": "CoreHR",
    "icon": "📍",
    "desc": "Manage office locations records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Office Locations Record Alpha",
      "category": "corehr",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Office Locations."
    }
  },
  {
    "key": "candidates",
    "title": "Candidates",
    "group": "Recruiting",
    "icon": "🙋",
    "desc": "Manage candidates records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Candidates Record Alpha",
      "category": "recruiting",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Candidates."
    }
  },
  {
    "key": "requisitions",
    "title": "Requisitions",
    "group": "Recruiting",
    "icon": "📋",
    "desc": "Manage requisitions records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Requisitions Record Alpha",
      "category": "recruiting",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Requisitions."
    }
  },
  {
    "key": "applications",
    "title": "Applications",
    "group": "Recruiting",
    "icon": "📨",
    "desc": "Manage applications records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Applications Record Alpha",
      "category": "recruiting",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Applications."
    }
  },
  {
    "key": "interviews",
    "title": "Interviews",
    "group": "Recruiting",
    "icon": "🎙️",
    "desc": "Manage interviews records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Interviews Record Alpha",
      "category": "recruiting",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Interviews."
    }
  },
  {
    "key": "offers",
    "title": "Offer Letters",
    "group": "Recruiting",
    "icon": "✉️",
    "desc": "Manage offer letters records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Offer Letters Record Alpha",
      "category": "recruiting",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Offer Letters."
    }
  },
  {
    "key": "onboarding",
    "title": "Onboarding",
    "group": "Lifecycle",
    "icon": "🚀",
    "desc": "Manage onboarding records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Onboarding Record Alpha",
      "category": "lifecycle",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Onboarding."
    }
  },
  {
    "key": "offboarding",
    "title": "Offboarding",
    "group": "Lifecycle",
    "icon": "👋",
    "desc": "Manage offboarding records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Offboarding Record Alpha",
      "category": "lifecycle",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Offboarding."
    }
  },
  {
    "key": "attendance",
    "title": "Attendance",
    "group": "Time",
    "icon": "⏰",
    "desc": "Manage attendance records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Attendance Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Attendance."
    }
  },
  {
    "key": "timesheets",
    "title": "Timesheets",
    "group": "Time",
    "icon": "🗓️",
    "desc": "Manage timesheets records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Timesheets Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Timesheets."
    }
  },
  {
    "key": "leaves",
    "title": "Leave Requests",
    "group": "Time",
    "icon": "🌴",
    "desc": "Manage leave requests records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Leave Requests Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Leave Requests."
    }
  },
  {
    "key": "holidays",
    "title": "Holiday Calendar",
    "group": "Time",
    "icon": "🎉",
    "desc": "Manage holiday calendar records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Holiday Calendar Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Holiday Calendar."
    }
  },
  {
    "key": "shifts",
    "title": "Shift Schedules",
    "group": "Time",
    "icon": "🔄",
    "desc": "Manage shift schedules records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Shift Schedules Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Shift Schedules."
    }
  },
  {
    "key": "overtime",
    "title": "Overtime Logs",
    "group": "Time",
    "icon": "⌛",
    "desc": "Manage overtime logs records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Overtime Logs Record Alpha",
      "category": "time",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Overtime Logs."
    }
  },
  {
    "key": "payroll",
    "title": "Payroll Runs",
    "group": "Compensation",
    "icon": "💰",
    "desc": "Manage payroll runs records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Payroll Runs Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Payroll Runs."
    }
  },
  {
    "key": "payslips",
    "title": "Payslips",
    "group": "Compensation",
    "icon": "🧾",
    "desc": "Manage payslips records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Payslips Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Payslips."
    }
  },
  {
    "key": "bonuses",
    "title": "Bonuses",
    "group": "Compensation",
    "icon": "🎁",
    "desc": "Manage bonuses records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bonuses Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Bonuses."
    }
  },
  {
    "key": "deductions",
    "title": "Deductions",
    "group": "Compensation",
    "icon": "📉",
    "desc": "Manage deductions records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Deductions Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Deductions."
    }
  },
  {
    "key": "benefits",
    "title": "Benefit Plans",
    "group": "Compensation",
    "icon": "🏥",
    "desc": "Manage benefit plans records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Benefit Plans Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Benefit Plans."
    }
  },
  {
    "key": "reimburse",
    "title": "Reimbursements",
    "group": "Compensation",
    "icon": "💳",
    "desc": "Manage reimbursements records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reimbursements Record Alpha",
      "category": "compensation",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Reimbursements."
    }
  },
  {
    "key": "goals",
    "title": "OKRs & Goals",
    "group": "Performance",
    "icon": "🎯",
    "desc": "Manage okrs & goals records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "OKRs & Goals Record Alpha",
      "category": "performance",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for OKRs & Goals."
    }
  },
  {
    "key": "appraisals",
    "title": "Appraisals",
    "group": "Performance",
    "icon": "⭐",
    "desc": "Manage appraisals records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Appraisals Record Alpha",
      "category": "performance",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Appraisals."
    }
  },
  {
    "key": "feedback",
    "title": "360 Feedback",
    "group": "Performance",
    "icon": "💬",
    "desc": "Manage 360 feedback records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "360 Feedback Record Alpha",
      "category": "performance",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for 360 Feedback."
    }
  },
  {
    "key": "recognition",
    "title": "Recognition",
    "group": "Culture",
    "icon": "🏅",
    "desc": "Manage recognition records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Recognition Record Alpha",
      "category": "culture",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Recognition."
    }
  },
  {
    "key": "trainings",
    "title": "L&D Courses",
    "group": "Growth",
    "icon": "📚",
    "desc": "Manage l&d courses records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "L&D Courses Record Alpha",
      "category": "growth",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for L&D Courses."
    }
  },
  {
    "key": "certs",
    "title": "Certifications",
    "group": "Growth",
    "icon": "📜",
    "desc": "Manage certifications records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Certifications Record Alpha",
      "category": "growth",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Certifications."
    }
  },
  {
    "key": "skills",
    "title": "Skill Matrix",
    "group": "Growth",
    "icon": "🧩",
    "desc": "Manage skill matrix records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Skill Matrix Record Alpha",
      "category": "growth",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Skill Matrix."
    }
  },
  {
    "key": "surveys",
    "title": "Pulse Surveys",
    "group": "Culture",
    "icon": "📊",
    "desc": "Manage pulse surveys records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Pulse Surveys Record Alpha",
      "category": "culture",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Pulse Surveys."
    }
  },
  {
    "key": "announcements",
    "title": "Announcements",
    "group": "Culture",
    "icon": "📣",
    "desc": "Manage announcements records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Announcements Record Alpha",
      "category": "culture",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Announcements."
    }
  },
  {
    "key": "policies",
    "title": "HR Policies",
    "group": "Compliance",
    "icon": "⚖️",
    "desc": "Manage hr policies records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "HR Policies Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for HR Policies."
    }
  },
  {
    "key": "documents",
    "title": "Documents",
    "group": "Compliance",
    "icon": "📁",
    "desc": "Manage documents records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Documents Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Documents."
    }
  },
  {
    "key": "assets",
    "title": "Laptops & Assets",
    "group": "IT",
    "icon": "💻",
    "desc": "Manage laptops & assets records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Laptops & Assets Record Alpha",
      "category": "it",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Laptops & Assets."
    }
  },
  {
    "key": "grievances",
    "title": "HR Cases",
    "group": "Compliance",
    "icon": "⚠️",
    "desc": "Manage hr cases records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "HR Cases Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for HR Cases."
    }
  },
  {
    "key": "transfers",
    "title": "Transfers",
    "group": "Lifecycle",
    "icon": "🔁",
    "desc": "Manage transfers records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Transfers Record Alpha",
      "category": "lifecycle",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Transfers."
    }
  },
  {
    "key": "audits",
    "title": "Audit Logs",
    "group": "Compliance",
    "icon": "🕵️",
    "desc": "Manage audit logs records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Audit Logs Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Audit Logs."
    }
  },
  {
    "key": "reports",
    "title": "HR Reports",
    "group": "Analytics",
    "icon": "📈",
    "desc": "Manage hr reports records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "HR Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for HR Reports."
    }
  },
  {
    "key": "settings",
    "title": "HRMS Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage hrms config records, workflow status, analytics, and exports inside TalentHub HRMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "HRMS Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for HRMS Config."
    }
  }
]

MODULE_SPECS = [
    ("employees", SQLiteEmployeeRecordRepository, EmployeeRecordService, build_employees_router),
    ("departments", SQLiteOrgDepartmentRepository, OrgDepartmentService, build_departments_router),
    ("positions", SQLiteJobPositionRepository, JobPositionService, build_positions_router),
    ("locations", SQLiteOfficeLocationRepository, OfficeLocationService, build_locations_router),
    ("candidates", SQLiteCandidateRepository, CandidateService, build_candidates_router),
    ("requisitions", SQLiteJobRequisitionRepository, JobRequisitionService, build_requisitions_router),
    ("applications", SQLiteJobApplicationRepository, JobApplicationService, build_applications_router),
    ("interviews", SQLiteInterviewRoundRepository, InterviewRoundService, build_interviews_router),
    ("offers", SQLiteOfferLetterRepository, OfferLetterService, build_offers_router),
    ("onboarding", SQLiteOnboardingTaskRepository, OnboardingTaskService, build_onboarding_router),
    ("offboarding", SQLiteOffboardingTaskRepository, OffboardingTaskService, build_offboarding_router),
    ("attendance", SQLiteWorkAttendanceRepository, WorkAttendanceService, build_attendance_router),
    ("timesheets", SQLiteTimesheetLogRepository, TimesheetLogService, build_timesheets_router),
    ("leaves", SQLiteLeaveRequestRepository, LeaveRequestService, build_leaves_router),
    ("holidays", SQLiteHolidayEntryRepository, HolidayEntryService, build_holidays_router),
    ("shifts", SQLiteShiftScheduleRepository, ShiftScheduleService, build_shifts_router),
    ("overtime", SQLiteOvertimeLogRepository, OvertimeLogService, build_overtime_router),
    ("payroll", SQLitePayrollRunRepository, PayrollRunService, build_payroll_router),
    ("payslips", SQLitePayslipRecordRepository, PayslipRecordService, build_payslips_router),
    ("bonuses", SQLiteBonusAwardRepository, BonusAwardService, build_bonuses_router),
    ("deductions", SQLiteTaxDeductionRepository, TaxDeductionService, build_deductions_router),
    ("benefits", SQLiteBenefitPlanRepository, BenefitPlanService, build_benefits_router),
    ("reimburse", SQLiteExpenseClaimRepository, ExpenseClaimService, build_reimburse_router),
    ("goals", SQLitePerfGoalRepository, PerfGoalService, build_goals_router),
    ("appraisals", SQLiteAppraisalCycleRepository, AppraisalCycleService, build_appraisals_router),
    ("feedback", SQLitePeerFeedbackRepository, PeerFeedbackService, build_feedback_router),
    ("recognition", SQLiteKudosRecordRepository, KudosRecordService, build_recognition_router),
    ("trainings", SQLiteTrainingCourseRepository, TrainingCourseService, build_trainings_router),
    ("certs", SQLiteStaffCertRepository, StaffCertService, build_certs_router),
    ("skills", SQLiteSkillMatrixRepository, SkillMatrixService, build_skills_router),
    ("surveys", SQLitePulseSurveyRepository, PulseSurveyService, build_surveys_router),
    ("announcements", SQLiteHrNoticeRepository, HrNoticeService, build_announcements_router),
    ("policies", SQLiteHrPolicyRepository, HrPolicyService, build_policies_router),
    ("documents", SQLiteStaffDocumentRepository, StaffDocumentService, build_documents_router),
    ("assets", SQLiteAssignedAssetRepository, AssignedAssetService, build_assets_router),
    ("grievances", SQLiteHrCaseRepository, HrCaseService, build_grievances_router),
    ("transfers", SQLiteRoleTransferRepository, RoleTransferService, build_transfers_router),
    ("audits", SQLiteHrAuditLogRepository, HrAuditLogService, build_audits_router),
    ("reports", SQLiteHrReportRepository, HrReportService, build_reports_router),
    ("settings", SQLiteHrSettingRepository, HrSettingService, build_settings_router),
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
    if services["employees"].repo.count_items() == 0:
        services["employees"].create(EmployeeRecordCreate(**{'name': 'Employees Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Employees.'}))
        services["employees"].create(EmployeeRecordCreate(**{'name': 'Employees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Employees.'}))
        inserted += 2
    if services["departments"].repo.count_items() == 0:
        services["departments"].create(OrgDepartmentCreate(**{'name': 'Departments Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Departments.'}))
        services["departments"].create(OrgDepartmentCreate(**{'name': 'Departments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Departments.'}))
        inserted += 2
    if services["positions"].repo.count_items() == 0:
        services["positions"].create(JobPositionCreate(**{'name': 'Job Positions Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Job Positions.'}))
        services["positions"].create(JobPositionCreate(**{'name': 'Job Positions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Job Positions.'}))
        inserted += 2
    if services["locations"].repo.count_items() == 0:
        services["locations"].create(OfficeLocationCreate(**{'name': 'Office Locations Record Alpha', 'category': 'corehr', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Office Locations.'}))
        services["locations"].create(OfficeLocationCreate(**{'name': 'Office Locations Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Office Locations.'}))
        inserted += 2
    if services["candidates"].repo.count_items() == 0:
        services["candidates"].create(CandidateCreate(**{'name': 'Candidates Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Candidates.'}))
        services["candidates"].create(CandidateCreate(**{'name': 'Candidates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Candidates.'}))
        inserted += 2
    if services["requisitions"].repo.count_items() == 0:
        services["requisitions"].create(JobRequisitionCreate(**{'name': 'Requisitions Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Requisitions.'}))
        services["requisitions"].create(JobRequisitionCreate(**{'name': 'Requisitions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Requisitions.'}))
        inserted += 2
    if services["applications"].repo.count_items() == 0:
        services["applications"].create(JobApplicationCreate(**{'name': 'Applications Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Applications.'}))
        services["applications"].create(JobApplicationCreate(**{'name': 'Applications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Applications.'}))
        inserted += 2
    if services["interviews"].repo.count_items() == 0:
        services["interviews"].create(InterviewRoundCreate(**{'name': 'Interviews Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Interviews.'}))
        services["interviews"].create(InterviewRoundCreate(**{'name': 'Interviews Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Interviews.'}))
        inserted += 2
    if services["offers"].repo.count_items() == 0:
        services["offers"].create(OfferLetterCreate(**{'name': 'Offer Letters Record Alpha', 'category': 'recruiting', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Offer Letters.'}))
        services["offers"].create(OfferLetterCreate(**{'name': 'Offer Letters Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Offer Letters.'}))
        inserted += 2
    if services["onboarding"].repo.count_items() == 0:
        services["onboarding"].create(OnboardingTaskCreate(**{'name': 'Onboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Onboarding.'}))
        services["onboarding"].create(OnboardingTaskCreate(**{'name': 'Onboarding Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Onboarding.'}))
        inserted += 2
    if services["offboarding"].repo.count_items() == 0:
        services["offboarding"].create(OffboardingTaskCreate(**{'name': 'Offboarding Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Offboarding.'}))
        services["offboarding"].create(OffboardingTaskCreate(**{'name': 'Offboarding Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Offboarding.'}))
        inserted += 2
    if services["attendance"].repo.count_items() == 0:
        services["attendance"].create(WorkAttendanceCreate(**{'name': 'Attendance Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Attendance.'}))
        services["attendance"].create(WorkAttendanceCreate(**{'name': 'Attendance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Attendance.'}))
        inserted += 2
    if services["timesheets"].repo.count_items() == 0:
        services["timesheets"].create(TimesheetLogCreate(**{'name': 'Timesheets Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Timesheets.'}))
        services["timesheets"].create(TimesheetLogCreate(**{'name': 'Timesheets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Timesheets.'}))
        inserted += 2
    if services["leaves"].repo.count_items() == 0:
        services["leaves"].create(LeaveRequestCreate(**{'name': 'Leave Requests Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Leave Requests.'}))
        services["leaves"].create(LeaveRequestCreate(**{'name': 'Leave Requests Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Leave Requests.'}))
        inserted += 2
    if services["holidays"].repo.count_items() == 0:
        services["holidays"].create(HolidayEntryCreate(**{'name': 'Holiday Calendar Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Holiday Calendar.'}))
        services["holidays"].create(HolidayEntryCreate(**{'name': 'Holiday Calendar Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Holiday Calendar.'}))
        inserted += 2
    if services["shifts"].repo.count_items() == 0:
        services["shifts"].create(ShiftScheduleCreate(**{'name': 'Shift Schedules Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Shift Schedules.'}))
        services["shifts"].create(ShiftScheduleCreate(**{'name': 'Shift Schedules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Shift Schedules.'}))
        inserted += 2
    if services["overtime"].repo.count_items() == 0:
        services["overtime"].create(OvertimeLogCreate(**{'name': 'Overtime Logs Record Alpha', 'category': 'time', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Overtime Logs.'}))
        services["overtime"].create(OvertimeLogCreate(**{'name': 'Overtime Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Overtime Logs.'}))
        inserted += 2
    if services["payroll"].repo.count_items() == 0:
        services["payroll"].create(PayrollRunCreate(**{'name': 'Payroll Runs Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Payroll Runs.'}))
        services["payroll"].create(PayrollRunCreate(**{'name': 'Payroll Runs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Payroll Runs.'}))
        inserted += 2
    if services["payslips"].repo.count_items() == 0:
        services["payslips"].create(PayslipRecordCreate(**{'name': 'Payslips Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Payslips.'}))
        services["payslips"].create(PayslipRecordCreate(**{'name': 'Payslips Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Payslips.'}))
        inserted += 2
    if services["bonuses"].repo.count_items() == 0:
        services["bonuses"].create(BonusAwardCreate(**{'name': 'Bonuses Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Bonuses.'}))
        services["bonuses"].create(BonusAwardCreate(**{'name': 'Bonuses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Bonuses.'}))
        inserted += 2
    if services["deductions"].repo.count_items() == 0:
        services["deductions"].create(TaxDeductionCreate(**{'name': 'Deductions Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Deductions.'}))
        services["deductions"].create(TaxDeductionCreate(**{'name': 'Deductions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Deductions.'}))
        inserted += 2
    if services["benefits"].repo.count_items() == 0:
        services["benefits"].create(BenefitPlanCreate(**{'name': 'Benefit Plans Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Benefit Plans.'}))
        services["benefits"].create(BenefitPlanCreate(**{'name': 'Benefit Plans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Benefit Plans.'}))
        inserted += 2
    if services["reimburse"].repo.count_items() == 0:
        services["reimburse"].create(ExpenseClaimCreate(**{'name': 'Reimbursements Record Alpha', 'category': 'compensation', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Reimbursements.'}))
        services["reimburse"].create(ExpenseClaimCreate(**{'name': 'Reimbursements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Reimbursements.'}))
        inserted += 2
    if services["goals"].repo.count_items() == 0:
        services["goals"].create(PerfGoalCreate(**{'name': 'OKRs & Goals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for OKRs & Goals.'}))
        services["goals"].create(PerfGoalCreate(**{'name': 'OKRs & Goals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for OKRs & Goals.'}))
        inserted += 2
    if services["appraisals"].repo.count_items() == 0:
        services["appraisals"].create(AppraisalCycleCreate(**{'name': 'Appraisals Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Appraisals.'}))
        services["appraisals"].create(AppraisalCycleCreate(**{'name': 'Appraisals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Appraisals.'}))
        inserted += 2
    if services["feedback"].repo.count_items() == 0:
        services["feedback"].create(PeerFeedbackCreate(**{'name': '360 Feedback Record Alpha', 'category': 'performance', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for 360 Feedback.'}))
        services["feedback"].create(PeerFeedbackCreate(**{'name': '360 Feedback Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for 360 Feedback.'}))
        inserted += 2
    if services["recognition"].repo.count_items() == 0:
        services["recognition"].create(KudosRecordCreate(**{'name': 'Recognition Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Recognition.'}))
        services["recognition"].create(KudosRecordCreate(**{'name': 'Recognition Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Recognition.'}))
        inserted += 2
    if services["trainings"].repo.count_items() == 0:
        services["trainings"].create(TrainingCourseCreate(**{'name': 'L&D Courses Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for L&D Courses.'}))
        services["trainings"].create(TrainingCourseCreate(**{'name': 'L&D Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for L&D Courses.'}))
        inserted += 2
    if services["certs"].repo.count_items() == 0:
        services["certs"].create(StaffCertCreate(**{'name': 'Certifications Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Certifications.'}))
        services["certs"].create(StaffCertCreate(**{'name': 'Certifications Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Certifications.'}))
        inserted += 2
    if services["skills"].repo.count_items() == 0:
        services["skills"].create(SkillMatrixCreate(**{'name': 'Skill Matrix Record Alpha', 'category': 'growth', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Skill Matrix.'}))
        services["skills"].create(SkillMatrixCreate(**{'name': 'Skill Matrix Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Skill Matrix.'}))
        inserted += 2
    if services["surveys"].repo.count_items() == 0:
        services["surveys"].create(PulseSurveyCreate(**{'name': 'Pulse Surveys Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Pulse Surveys.'}))
        services["surveys"].create(PulseSurveyCreate(**{'name': 'Pulse Surveys Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Pulse Surveys.'}))
        inserted += 2
    if services["announcements"].repo.count_items() == 0:
        services["announcements"].create(HrNoticeCreate(**{'name': 'Announcements Record Alpha', 'category': 'culture', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Announcements.'}))
        services["announcements"].create(HrNoticeCreate(**{'name': 'Announcements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Announcements.'}))
        inserted += 2
    if services["policies"].repo.count_items() == 0:
        services["policies"].create(HrPolicyCreate(**{'name': 'HR Policies Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for HR Policies.'}))
        services["policies"].create(HrPolicyCreate(**{'name': 'HR Policies Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for HR Policies.'}))
        inserted += 2
    if services["documents"].repo.count_items() == 0:
        services["documents"].create(StaffDocumentCreate(**{'name': 'Documents Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Documents.'}))
        services["documents"].create(StaffDocumentCreate(**{'name': 'Documents Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Documents.'}))
        inserted += 2
    if services["assets"].repo.count_items() == 0:
        services["assets"].create(AssignedAssetCreate(**{'name': 'Laptops & Assets Record Alpha', 'category': 'it', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Laptops & Assets.'}))
        services["assets"].create(AssignedAssetCreate(**{'name': 'Laptops & Assets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Laptops & Assets.'}))
        inserted += 2
    if services["grievances"].repo.count_items() == 0:
        services["grievances"].create(HrCaseCreate(**{'name': 'HR Cases Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for HR Cases.'}))
        services["grievances"].create(HrCaseCreate(**{'name': 'HR Cases Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for HR Cases.'}))
        inserted += 2
    if services["transfers"].repo.count_items() == 0:
        services["transfers"].create(RoleTransferCreate(**{'name': 'Transfers Record Alpha', 'category': 'lifecycle', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}))
        services["transfers"].create(RoleTransferCreate(**{'name': 'Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Transfers.'}))
        inserted += 2
    if services["audits"].repo.count_items() == 0:
        services["audits"].create(HrAuditLogCreate(**{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Audit Logs.'}))
        services["audits"].create(HrAuditLogCreate(**{'name': 'Audit Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Audit Logs.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(HrReportCreate(**{'name': 'HR Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for HR Reports.'}))
        services["reports"].create(HrReportCreate(**{'name': 'HR Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for HR Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(HrSettingCreate(**{'name': 'HRMS Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for HRMS Config.'}))
        services["settings"].create(HrSettingCreate(**{'name': 'HRMS Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for HRMS Config.'}))
        inserted += 2
    return inserted

"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.students import StudentProfileCreate
from app.application.services.students import StudentProfileService
from app.infrastructure.repositories.students import SQLiteStudentProfileRepository
from app.presentation.routers.students import build_students_router
from app.application.schemas.faculty import FacultyMemberCreate
from app.application.services.faculty import FacultyMemberService
from app.infrastructure.repositories.faculty import SQLiteFacultyMemberRepository
from app.presentation.routers.faculty import build_faculty_router
from app.application.schemas.departments import DepartmentCreate
from app.application.services.departments import DepartmentService
from app.infrastructure.repositories.departments import SQLiteDepartmentRepository
from app.presentation.routers.departments import build_departments_router
from app.application.schemas.courses import CourseCatalogCreate
from app.application.services.courses import CourseCatalogService
from app.infrastructure.repositories.courses import SQLiteCourseCatalogRepository
from app.presentation.routers.courses import build_courses_router
from app.application.schemas.modules import CourseModuleCreate
from app.application.services.modules import CourseModuleService
from app.infrastructure.repositories.modules import SQLiteCourseModuleRepository
from app.presentation.routers.modules import build_modules_router
from app.application.schemas.assignments import AssignmentCreate
from app.application.services.assignments import AssignmentService
from app.infrastructure.repositories.assignments import SQLiteAssignmentRepository
from app.presentation.routers.assignments import build_assignments_router
from app.application.schemas.submissions import SubmissionCreate
from app.application.services.submissions import SubmissionService
from app.infrastructure.repositories.submissions import SQLiteSubmissionRepository
from app.presentation.routers.submissions import build_submissions_router
from app.application.schemas.exams import ExamScheduleCreate
from app.application.services.exams import ExamScheduleService
from app.infrastructure.repositories.exams import SQLiteExamScheduleRepository
from app.presentation.routers.exams import build_exams_router
from app.application.schemas.grades import GradeRecordCreate
from app.application.services.grades import GradeRecordService
from app.infrastructure.repositories.grades import SQLiteGradeRecordRepository
from app.presentation.routers.grades import build_grades_router
from app.application.schemas.attendance import AttendanceLogCreate
from app.application.services.attendance import AttendanceLogService
from app.infrastructure.repositories.attendance import SQLiteAttendanceLogRepository
from app.presentation.routers.attendance import build_attendance_router
from app.application.schemas.classrooms import ClassroomCreate
from app.application.services.classrooms import ClassroomService
from app.infrastructure.repositories.classrooms import SQLiteClassroomRepository
from app.presentation.routers.classrooms import build_classrooms_router
from app.application.schemas.timetables import TimetableSlotCreate
from app.application.services.timetables import TimetableSlotService
from app.infrastructure.repositories.timetables import SQLiteTimetableSlotRepository
from app.presentation.routers.timetables import build_timetables_router
from app.application.schemas.enrollments import EnrollmentCreate
from app.application.services.enrollments import EnrollmentService
from app.infrastructure.repositories.enrollments import SQLiteEnrollmentRepository
from app.presentation.routers.enrollments import build_enrollments_router
from app.application.schemas.library_books import LibraryBookCreate
from app.application.services.library_books import LibraryBookService
from app.infrastructure.repositories.library_books import SQLiteLibraryBookRepository
from app.presentation.routers.library_books import build_library_books_router
from app.application.schemas.book_loans import BookLoanCreate
from app.application.services.book_loans import BookLoanService
from app.infrastructure.repositories.book_loans import SQLiteBookLoanRepository
from app.presentation.routers.book_loans import build_book_loans_router
from app.application.schemas.scholarships import ScholarshipCreate
from app.application.services.scholarships import ScholarshipService
from app.infrastructure.repositories.scholarships import SQLiteScholarshipRepository
from app.presentation.routers.scholarships import build_scholarships_router
from app.application.schemas.tuition_fees import TuitionInvoiceCreate
from app.application.services.tuition_fees import TuitionInvoiceService
from app.infrastructure.repositories.tuition_fees import SQLiteTuitionInvoiceRepository
from app.presentation.routers.tuition_fees import build_tuition_fees_router
from app.application.schemas.payments import FeePaymentCreate
from app.application.services.payments import FeePaymentService
from app.infrastructure.repositories.payments import SQLiteFeePaymentRepository
from app.presentation.routers.payments import build_payments_router
from app.application.schemas.hostels import HostelRoomCreate
from app.application.services.hostels import HostelRoomService
from app.infrastructure.repositories.hostels import SQLiteHostelRoomRepository
from app.presentation.routers.hostels import build_hostels_router
from app.application.schemas.transport import CampusBusCreate
from app.application.services.transport import CampusBusService
from app.infrastructure.repositories.transport import SQLiteCampusBusRepository
from app.presentation.routers.transport import build_transport_router
from app.application.schemas.clubs import StudentClubCreate
from app.application.services.clubs import StudentClubService
from app.infrastructure.repositories.clubs import SQLiteStudentClubRepository
from app.presentation.routers.clubs import build_clubs_router
from app.application.schemas.events import CampusEventCreate
from app.application.services.events import CampusEventService
from app.infrastructure.repositories.events import SQLiteCampusEventRepository
from app.presentation.routers.events import build_events_router
from app.application.schemas.placements import PlacementDriveCreate
from app.application.services.placements import PlacementDriveService
from app.infrastructure.repositories.placements import SQLitePlacementDriveRepository
from app.presentation.routers.placements import build_placements_router
from app.application.schemas.internships import InternshipLogCreate
from app.application.services.internships import InternshipLogService
from app.infrastructure.repositories.internships import SQLiteInternshipLogRepository
from app.presentation.routers.internships import build_internships_router
from app.application.schemas.alumni import AlumniProfileCreate
from app.application.services.alumni import AlumniProfileService
from app.infrastructure.repositories.alumni import SQLiteAlumniProfileRepository
from app.presentation.routers.alumni import build_alumni_router
from app.application.schemas.research import ResearchPaperCreate
from app.application.services.research import ResearchPaperService
from app.infrastructure.repositories.research import SQLiteResearchPaperRepository
from app.presentation.routers.research import build_research_router
from app.application.schemas.labs import LabSessionCreate
from app.application.services.labs import LabSessionService
from app.infrastructure.repositories.labs import SQLiteLabSessionRepository
from app.presentation.routers.labs import build_labs_router
from app.application.schemas.projects import CapstoneProjectCreate
from app.application.services.projects import CapstoneProjectService
from app.infrastructure.repositories.projects import SQLiteCapstoneProjectRepository
from app.presentation.routers.projects import build_projects_router
from app.application.schemas.quizzes import QuizSessionCreate
from app.application.services.quizzes import QuizSessionService
from app.infrastructure.repositories.quizzes import SQLiteQuizSessionRepository
from app.presentation.routers.quizzes import build_quizzes_router
from app.application.schemas.flashcards import StudyDeckCreate
from app.application.services.flashcards import StudyDeckService
from app.infrastructure.repositories.flashcards import SQLiteStudyDeckRepository
from app.presentation.routers.flashcards import build_flashcards_router
from app.application.schemas.mentors import MentorMatchCreate
from app.application.services.mentors import MentorMatchService
from app.infrastructure.repositories.mentors import SQLiteMentorMatchRepository
from app.presentation.routers.mentors import build_mentors_router
from app.application.schemas.counseling import CounselingNoteCreate
from app.application.services.counseling import CounselingNoteService
from app.infrastructure.repositories.counseling import SQLiteCounselingNoteRepository
from app.presentation.routers.counseling import build_counseling_router
from app.application.schemas.badges import DigitalBadgeCreate
from app.application.services.badges import DigitalBadgeService
from app.infrastructure.repositories.badges import SQLiteDigitalBadgeRepository
from app.presentation.routers.badges import build_badges_router
from app.application.schemas.certificates import CertificateCreate
from app.application.services.certificates import CertificateService
from app.infrastructure.repositories.certificates import SQLiteCertificateRepository
from app.presentation.routers.certificates import build_certificates_router
from app.application.schemas.announcements import AnnouncementCreate
from app.application.services.announcements import AnnouncementService
from app.infrastructure.repositories.announcements import SQLiteAnnouncementRepository
from app.presentation.routers.announcements import build_announcements_router
from app.application.schemas.complaints import GrievanceCaseCreate
from app.application.services.complaints import GrievanceCaseService
from app.infrastructure.repositories.complaints import SQLiteGrievanceCaseRepository
from app.presentation.routers.complaints import build_complaints_router
from app.application.schemas.surveys import CourseSurveyCreate
from app.application.services.surveys import CourseSurveyService
from app.infrastructure.repositories.surveys import SQLiteCourseSurveyRepository
from app.presentation.routers.surveys import build_surveys_router
from app.application.schemas.archives import AcademicArchiveCreate
from app.application.services.archives import AcademicArchiveService
from app.infrastructure.repositories.archives import SQLiteAcademicArchiveRepository
from app.presentation.routers.archives import build_archives_router
from app.application.schemas.reports import EduReportCreate
from app.application.services.reports import EduReportService
from app.infrastructure.repositories.reports import SQLiteEduReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import CampusSettingCreate
from app.application.services.settings import CampusSettingService
from app.infrastructure.repositories.settings import SQLiteCampusSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "students",
    "title": "Students",
    "group": "Academics",
    "icon": "🎒",
    "desc": "Manage students records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Students Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Students."
    }
  },
  {
    "key": "faculty",
    "title": "Faculty",
    "group": "Academics",
    "icon": "👨‍🏫",
    "desc": "Manage faculty records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Faculty Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Faculty."
    }
  },
  {
    "key": "departments",
    "title": "Departments",
    "group": "Admin",
    "icon": "🏛️",
    "desc": "Manage departments records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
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
      "category": "admin",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Departments."
    }
  },
  {
    "key": "courses",
    "title": "Courses",
    "group": "Academics",
    "icon": "📚",
    "desc": "Manage courses records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Courses Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Courses."
    }
  },
  {
    "key": "modules",
    "title": "Lesson Modules",
    "group": "Academics",
    "icon": "📖",
    "desc": "Manage lesson modules records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Lesson Modules Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Lesson Modules."
    }
  },
  {
    "key": "assignments",
    "title": "Assignments",
    "group": "Assessment",
    "icon": "📝",
    "desc": "Manage assignments records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Assignments Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Assignments."
    }
  },
  {
    "key": "submissions",
    "title": "Submissions",
    "group": "Assessment",
    "icon": "📤",
    "desc": "Manage submissions records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Submissions Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Submissions."
    }
  },
  {
    "key": "exams",
    "title": "Exams",
    "group": "Assessment",
    "icon": "🧾",
    "desc": "Manage exams records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Exams Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Exams."
    }
  },
  {
    "key": "grades",
    "title": "Grades",
    "group": "Assessment",
    "icon": "🅰️",
    "desc": "Manage grades records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Grades Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Grades."
    }
  },
  {
    "key": "attendance",
    "title": "Attendance",
    "group": "Academics",
    "icon": "☑️",
    "desc": "Manage attendance records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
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
      "category": "academics",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Attendance."
    }
  },
  {
    "key": "classrooms",
    "title": "Classrooms",
    "group": "Campus",
    "icon": "🏫",
    "desc": "Manage classrooms records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Classrooms Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Classrooms."
    }
  },
  {
    "key": "timetables",
    "title": "Timetables",
    "group": "Campus",
    "icon": "🗓️",
    "desc": "Manage timetables records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Timetables Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Timetables."
    }
  },
  {
    "key": "enrollments",
    "title": "Enrollments",
    "group": "Admin",
    "icon": "✍️",
    "desc": "Manage enrollments records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Enrollments Record Alpha",
      "category": "admin",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Enrollments."
    }
  },
  {
    "key": "library_books",
    "title": "Library Books",
    "group": "Library",
    "icon": "📕",
    "desc": "Manage library books records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Library Books Record Alpha",
      "category": "library",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for Library Books."
    }
  },
  {
    "key": "book_loans",
    "title": "Book Loans",
    "group": "Library",
    "icon": "🔁",
    "desc": "Manage book loans records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Book Loans Record Alpha",
      "category": "library",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for Book Loans."
    }
  },
  {
    "key": "scholarships",
    "title": "Scholarships",
    "group": "Finance",
    "icon": "🏅",
    "desc": "Manage scholarships records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Scholarships Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Scholarships."
    }
  },
  {
    "key": "tuition_fees",
    "title": "Tuition Fees",
    "group": "Finance",
    "icon": "💰",
    "desc": "Manage tuition fees records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Tuition Fees Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Tuition Fees."
    }
  },
  {
    "key": "payments",
    "title": "Fee Payments",
    "group": "Finance",
    "icon": "💳",
    "desc": "Manage fee payments records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fee Payments Record Alpha",
      "category": "finance",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Fee Payments."
    }
  },
  {
    "key": "hostels",
    "title": "Hostel Rooms",
    "group": "Campus",
    "icon": "🛏️",
    "desc": "Manage hostel rooms records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Hostel Rooms Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Hostel Rooms."
    }
  },
  {
    "key": "transport",
    "title": "Transport",
    "group": "Campus",
    "icon": "🚌",
    "desc": "Manage transport records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Transport Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Transport."
    }
  },
  {
    "key": "clubs",
    "title": "Student Clubs",
    "group": "Campus",
    "icon": "🎭",
    "desc": "Manage student clubs records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Student Clubs Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for Student Clubs."
    }
  },
  {
    "key": "events",
    "title": "Campus Events",
    "group": "Campus",
    "icon": "🎉",
    "desc": "Manage campus events records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Campus Events Record Alpha",
      "category": "campus",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for Campus Events."
    }
  },
  {
    "key": "placements",
    "title": "Placements",
    "group": "Career",
    "icon": "💼",
    "desc": "Manage placements records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Placements Record Alpha",
      "category": "career",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Placements."
    }
  },
  {
    "key": "internships",
    "title": "Internships",
    "group": "Career",
    "icon": "🚀",
    "desc": "Manage internships records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Internships Record Alpha",
      "category": "career",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Internships."
    }
  },
  {
    "key": "alumni",
    "title": "Alumni Network",
    "group": "Career",
    "icon": "🌐",
    "desc": "Manage alumni network records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Alumni Network Record Alpha",
      "category": "career",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Alumni Network."
    }
  },
  {
    "key": "research",
    "title": "Research Papers",
    "group": "Academics",
    "icon": "🔬",
    "desc": "Manage research papers records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Research Papers Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Research Papers."
    }
  },
  {
    "key": "labs",
    "title": "Lab Sessions",
    "group": "Academics",
    "icon": "🧪",
    "desc": "Manage lab sessions records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Lab Sessions Record Alpha",
      "category": "academics",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Lab Sessions."
    }
  },
  {
    "key": "projects",
    "title": "Capstone Projects",
    "group": "Assessment",
    "icon": "🛠️",
    "desc": "Manage capstone projects records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Capstone Projects Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for Capstone Projects."
    }
  },
  {
    "key": "quizzes",
    "title": "Quizzes",
    "group": "Assessment",
    "icon": "❓",
    "desc": "Manage quizzes records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Quizzes Record Alpha",
      "category": "assessment",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Quizzes."
    }
  },
  {
    "key": "flashcards",
    "title": "Study Decks",
    "group": "Learning",
    "icon": "🃏",
    "desc": "Manage study decks records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Study Decks Record Alpha",
      "category": "learning",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Study Decks."
    }
  },
  {
    "key": "mentors",
    "title": "Mentorships",
    "group": "Career",
    "icon": "🤝",
    "desc": "Manage mentorships records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Mentorships Record Alpha",
      "category": "career",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Mentorships."
    }
  },
  {
    "key": "counseling",
    "title": "Counseling",
    "group": "Wellness",
    "icon": "💬",
    "desc": "Manage counseling records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Counseling Record Alpha",
      "category": "wellness",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Counseling."
    }
  },
  {
    "key": "badges",
    "title": "Skill Badges",
    "group": "Learning",
    "icon": "🏆",
    "desc": "Manage skill badges records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Skill Badges Record Alpha",
      "category": "learning",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Skill Badges."
    }
  },
  {
    "key": "certificates",
    "title": "Certificates",
    "group": "Admin",
    "icon": "📜",
    "desc": "Manage certificates records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Certificates Record Alpha",
      "category": "admin",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Certificates."
    }
  },
  {
    "key": "announcements",
    "title": "Announcements",
    "group": "Admin",
    "icon": "📣",
    "desc": "Manage announcements records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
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
      "category": "admin",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Announcements."
    }
  },
  {
    "key": "complaints",
    "title": "Grievances",
    "group": "Compliance",
    "icon": "⚠️",
    "desc": "Manage grievances records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Grievances Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Grievances."
    }
  },
  {
    "key": "surveys",
    "title": "Course Surveys",
    "group": "Quality",
    "icon": "📊",
    "desc": "Manage course surveys records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Course Surveys Record Alpha",
      "category": "quality",
      "status": "active",
      "metric_value": 87,
      "secondary_value": 4,
      "target_value": 92,
      "priority": 2,
      "notes": "Primary operational entry for Course Surveys."
    }
  },
  {
    "key": "archives",
    "title": "Archives",
    "group": "Admin",
    "icon": "🗄️",
    "desc": "Manage archives records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Archives Record Alpha",
      "category": "admin",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Archives."
    }
  },
  {
    "key": "reports",
    "title": "Analytics Reports",
    "group": "Analytics",
    "icon": "📈",
    "desc": "Manage analytics reports records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Analytics Reports Record Alpha",
      "category": "analytics",
      "status": "active",
      "metric_value": 91,
      "secondary_value": 6,
      "target_value": 96,
      "priority": 4,
      "notes": "Primary operational entry for Analytics Reports."
    }
  },
  {
    "key": "settings",
    "title": "LMS Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage lms config records, workflow status, analytics, and exports inside EduSphere LMS Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "LMS Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for LMS Config."
    }
  }
]

MODULE_SPECS = [
    ("students", SQLiteStudentProfileRepository, StudentProfileService, build_students_router),
    ("faculty", SQLiteFacultyMemberRepository, FacultyMemberService, build_faculty_router),
    ("departments", SQLiteDepartmentRepository, DepartmentService, build_departments_router),
    ("courses", SQLiteCourseCatalogRepository, CourseCatalogService, build_courses_router),
    ("modules", SQLiteCourseModuleRepository, CourseModuleService, build_modules_router),
    ("assignments", SQLiteAssignmentRepository, AssignmentService, build_assignments_router),
    ("submissions", SQLiteSubmissionRepository, SubmissionService, build_submissions_router),
    ("exams", SQLiteExamScheduleRepository, ExamScheduleService, build_exams_router),
    ("grades", SQLiteGradeRecordRepository, GradeRecordService, build_grades_router),
    ("attendance", SQLiteAttendanceLogRepository, AttendanceLogService, build_attendance_router),
    ("classrooms", SQLiteClassroomRepository, ClassroomService, build_classrooms_router),
    ("timetables", SQLiteTimetableSlotRepository, TimetableSlotService, build_timetables_router),
    ("enrollments", SQLiteEnrollmentRepository, EnrollmentService, build_enrollments_router),
    ("library_books", SQLiteLibraryBookRepository, LibraryBookService, build_library_books_router),
    ("book_loans", SQLiteBookLoanRepository, BookLoanService, build_book_loans_router),
    ("scholarships", SQLiteScholarshipRepository, ScholarshipService, build_scholarships_router),
    ("tuition_fees", SQLiteTuitionInvoiceRepository, TuitionInvoiceService, build_tuition_fees_router),
    ("payments", SQLiteFeePaymentRepository, FeePaymentService, build_payments_router),
    ("hostels", SQLiteHostelRoomRepository, HostelRoomService, build_hostels_router),
    ("transport", SQLiteCampusBusRepository, CampusBusService, build_transport_router),
    ("clubs", SQLiteStudentClubRepository, StudentClubService, build_clubs_router),
    ("events", SQLiteCampusEventRepository, CampusEventService, build_events_router),
    ("placements", SQLitePlacementDriveRepository, PlacementDriveService, build_placements_router),
    ("internships", SQLiteInternshipLogRepository, InternshipLogService, build_internships_router),
    ("alumni", SQLiteAlumniProfileRepository, AlumniProfileService, build_alumni_router),
    ("research", SQLiteResearchPaperRepository, ResearchPaperService, build_research_router),
    ("labs", SQLiteLabSessionRepository, LabSessionService, build_labs_router),
    ("projects", SQLiteCapstoneProjectRepository, CapstoneProjectService, build_projects_router),
    ("quizzes", SQLiteQuizSessionRepository, QuizSessionService, build_quizzes_router),
    ("flashcards", SQLiteStudyDeckRepository, StudyDeckService, build_flashcards_router),
    ("mentors", SQLiteMentorMatchRepository, MentorMatchService, build_mentors_router),
    ("counseling", SQLiteCounselingNoteRepository, CounselingNoteService, build_counseling_router),
    ("badges", SQLiteDigitalBadgeRepository, DigitalBadgeService, build_badges_router),
    ("certificates", SQLiteCertificateRepository, CertificateService, build_certificates_router),
    ("announcements", SQLiteAnnouncementRepository, AnnouncementService, build_announcements_router),
    ("complaints", SQLiteGrievanceCaseRepository, GrievanceCaseService, build_complaints_router),
    ("surveys", SQLiteCourseSurveyRepository, CourseSurveyService, build_surveys_router),
    ("archives", SQLiteAcademicArchiveRepository, AcademicArchiveService, build_archives_router),
    ("reports", SQLiteEduReportRepository, EduReportService, build_reports_router),
    ("settings", SQLiteCampusSettingRepository, CampusSettingService, build_settings_router),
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
    if services["students"].repo.count_items() == 0:
        services["students"].create(StudentProfileCreate(**{'name': 'Students Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Students.'}))
        services["students"].create(StudentProfileCreate(**{'name': 'Students Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Students.'}))
        inserted += 2
    if services["faculty"].repo.count_items() == 0:
        services["faculty"].create(FacultyMemberCreate(**{'name': 'Faculty Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Faculty.'}))
        services["faculty"].create(FacultyMemberCreate(**{'name': 'Faculty Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Faculty.'}))
        inserted += 2
    if services["departments"].repo.count_items() == 0:
        services["departments"].create(DepartmentCreate(**{'name': 'Departments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Departments.'}))
        services["departments"].create(DepartmentCreate(**{'name': 'Departments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Departments.'}))
        inserted += 2
    if services["courses"].repo.count_items() == 0:
        services["courses"].create(CourseCatalogCreate(**{'name': 'Courses Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Courses.'}))
        services["courses"].create(CourseCatalogCreate(**{'name': 'Courses Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Courses.'}))
        inserted += 2
    if services["modules"].repo.count_items() == 0:
        services["modules"].create(CourseModuleCreate(**{'name': 'Lesson Modules Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Lesson Modules.'}))
        services["modules"].create(CourseModuleCreate(**{'name': 'Lesson Modules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Lesson Modules.'}))
        inserted += 2
    if services["assignments"].repo.count_items() == 0:
        services["assignments"].create(AssignmentCreate(**{'name': 'Assignments Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Assignments.'}))
        services["assignments"].create(AssignmentCreate(**{'name': 'Assignments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Assignments.'}))
        inserted += 2
    if services["submissions"].repo.count_items() == 0:
        services["submissions"].create(SubmissionCreate(**{'name': 'Submissions Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Submissions.'}))
        services["submissions"].create(SubmissionCreate(**{'name': 'Submissions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Submissions.'}))
        inserted += 2
    if services["exams"].repo.count_items() == 0:
        services["exams"].create(ExamScheduleCreate(**{'name': 'Exams Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Exams.'}))
        services["exams"].create(ExamScheduleCreate(**{'name': 'Exams Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Exams.'}))
        inserted += 2
    if services["grades"].repo.count_items() == 0:
        services["grades"].create(GradeRecordCreate(**{'name': 'Grades Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Grades.'}))
        services["grades"].create(GradeRecordCreate(**{'name': 'Grades Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Grades.'}))
        inserted += 2
    if services["attendance"].repo.count_items() == 0:
        services["attendance"].create(AttendanceLogCreate(**{'name': 'Attendance Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Attendance.'}))
        services["attendance"].create(AttendanceLogCreate(**{'name': 'Attendance Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Attendance.'}))
        inserted += 2
    if services["classrooms"].repo.count_items() == 0:
        services["classrooms"].create(ClassroomCreate(**{'name': 'Classrooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Classrooms.'}))
        services["classrooms"].create(ClassroomCreate(**{'name': 'Classrooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Classrooms.'}))
        inserted += 2
    if services["timetables"].repo.count_items() == 0:
        services["timetables"].create(TimetableSlotCreate(**{'name': 'Timetables Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Timetables.'}))
        services["timetables"].create(TimetableSlotCreate(**{'name': 'Timetables Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Timetables.'}))
        inserted += 2
    if services["enrollments"].repo.count_items() == 0:
        services["enrollments"].create(EnrollmentCreate(**{'name': 'Enrollments Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Enrollments.'}))
        services["enrollments"].create(EnrollmentCreate(**{'name': 'Enrollments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Enrollments.'}))
        inserted += 2
    if services["library_books"].repo.count_items() == 0:
        services["library_books"].create(LibraryBookCreate(**{'name': 'Library Books Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for Library Books.'}))
        services["library_books"].create(LibraryBookCreate(**{'name': 'Library Books Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for Library Books.'}))
        inserted += 2
    if services["book_loans"].repo.count_items() == 0:
        services["book_loans"].create(BookLoanCreate(**{'name': 'Book Loans Record Alpha', 'category': 'library', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for Book Loans.'}))
        services["book_loans"].create(BookLoanCreate(**{'name': 'Book Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for Book Loans.'}))
        inserted += 2
    if services["scholarships"].repo.count_items() == 0:
        services["scholarships"].create(ScholarshipCreate(**{'name': 'Scholarships Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Scholarships.'}))
        services["scholarships"].create(ScholarshipCreate(**{'name': 'Scholarships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Scholarships.'}))
        inserted += 2
    if services["tuition_fees"].repo.count_items() == 0:
        services["tuition_fees"].create(TuitionInvoiceCreate(**{'name': 'Tuition Fees Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Tuition Fees.'}))
        services["tuition_fees"].create(TuitionInvoiceCreate(**{'name': 'Tuition Fees Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Tuition Fees.'}))
        inserted += 2
    if services["payments"].repo.count_items() == 0:
        services["payments"].create(FeePaymentCreate(**{'name': 'Fee Payments Record Alpha', 'category': 'finance', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Fee Payments.'}))
        services["payments"].create(FeePaymentCreate(**{'name': 'Fee Payments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Fee Payments.'}))
        inserted += 2
    if services["hostels"].repo.count_items() == 0:
        services["hostels"].create(HostelRoomCreate(**{'name': 'Hostel Rooms Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Hostel Rooms.'}))
        services["hostels"].create(HostelRoomCreate(**{'name': 'Hostel Rooms Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Hostel Rooms.'}))
        inserted += 2
    if services["transport"].repo.count_items() == 0:
        services["transport"].create(CampusBusCreate(**{'name': 'Transport Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Transport.'}))
        services["transport"].create(CampusBusCreate(**{'name': 'Transport Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Transport.'}))
        inserted += 2
    if services["clubs"].repo.count_items() == 0:
        services["clubs"].create(StudentClubCreate(**{'name': 'Student Clubs Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for Student Clubs.'}))
        services["clubs"].create(StudentClubCreate(**{'name': 'Student Clubs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for Student Clubs.'}))
        inserted += 2
    if services["events"].repo.count_items() == 0:
        services["events"].create(CampusEventCreate(**{'name': 'Campus Events Record Alpha', 'category': 'campus', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for Campus Events.'}))
        services["events"].create(CampusEventCreate(**{'name': 'Campus Events Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for Campus Events.'}))
        inserted += 2
    if services["placements"].repo.count_items() == 0:
        services["placements"].create(PlacementDriveCreate(**{'name': 'Placements Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Placements.'}))
        services["placements"].create(PlacementDriveCreate(**{'name': 'Placements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Placements.'}))
        inserted += 2
    if services["internships"].repo.count_items() == 0:
        services["internships"].create(InternshipLogCreate(**{'name': 'Internships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Internships.'}))
        services["internships"].create(InternshipLogCreate(**{'name': 'Internships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Internships.'}))
        inserted += 2
    if services["alumni"].repo.count_items() == 0:
        services["alumni"].create(AlumniProfileCreate(**{'name': 'Alumni Network Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Alumni Network.'}))
        services["alumni"].create(AlumniProfileCreate(**{'name': 'Alumni Network Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Alumni Network.'}))
        inserted += 2
    if services["research"].repo.count_items() == 0:
        services["research"].create(ResearchPaperCreate(**{'name': 'Research Papers Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Research Papers.'}))
        services["research"].create(ResearchPaperCreate(**{'name': 'Research Papers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Research Papers.'}))
        inserted += 2
    if services["labs"].repo.count_items() == 0:
        services["labs"].create(LabSessionCreate(**{'name': 'Lab Sessions Record Alpha', 'category': 'academics', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Lab Sessions.'}))
        services["labs"].create(LabSessionCreate(**{'name': 'Lab Sessions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Lab Sessions.'}))
        inserted += 2
    if services["projects"].repo.count_items() == 0:
        services["projects"].create(CapstoneProjectCreate(**{'name': 'Capstone Projects Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Capstone Projects.'}))
        services["projects"].create(CapstoneProjectCreate(**{'name': 'Capstone Projects Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Capstone Projects.'}))
        inserted += 2
    if services["quizzes"].repo.count_items() == 0:
        services["quizzes"].create(QuizSessionCreate(**{'name': 'Quizzes Record Alpha', 'category': 'assessment', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Quizzes.'}))
        services["quizzes"].create(QuizSessionCreate(**{'name': 'Quizzes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Quizzes.'}))
        inserted += 2
    if services["flashcards"].repo.count_items() == 0:
        services["flashcards"].create(StudyDeckCreate(**{'name': 'Study Decks Record Alpha', 'category': 'learning', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Study Decks.'}))
        services["flashcards"].create(StudyDeckCreate(**{'name': 'Study Decks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Study Decks.'}))
        inserted += 2
    if services["mentors"].repo.count_items() == 0:
        services["mentors"].create(MentorMatchCreate(**{'name': 'Mentorships Record Alpha', 'category': 'career', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Mentorships.'}))
        services["mentors"].create(MentorMatchCreate(**{'name': 'Mentorships Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Mentorships.'}))
        inserted += 2
    if services["counseling"].repo.count_items() == 0:
        services["counseling"].create(CounselingNoteCreate(**{'name': 'Counseling Record Alpha', 'category': 'wellness', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Counseling.'}))
        services["counseling"].create(CounselingNoteCreate(**{'name': 'Counseling Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Counseling.'}))
        inserted += 2
    if services["badges"].repo.count_items() == 0:
        services["badges"].create(DigitalBadgeCreate(**{'name': 'Skill Badges Record Alpha', 'category': 'learning', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Skill Badges.'}))
        services["badges"].create(DigitalBadgeCreate(**{'name': 'Skill Badges Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Skill Badges.'}))
        inserted += 2
    if services["certificates"].repo.count_items() == 0:
        services["certificates"].create(CertificateCreate(**{'name': 'Certificates Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Certificates.'}))
        services["certificates"].create(CertificateCreate(**{'name': 'Certificates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Certificates.'}))
        inserted += 2
    if services["announcements"].repo.count_items() == 0:
        services["announcements"].create(AnnouncementCreate(**{'name': 'Announcements Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Announcements.'}))
        services["announcements"].create(AnnouncementCreate(**{'name': 'Announcements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Announcements.'}))
        inserted += 2
    if services["complaints"].repo.count_items() == 0:
        services["complaints"].create(GrievanceCaseCreate(**{'name': 'Grievances Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Grievances.'}))
        services["complaints"].create(GrievanceCaseCreate(**{'name': 'Grievances Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Grievances.'}))
        inserted += 2
    if services["surveys"].repo.count_items() == 0:
        services["surveys"].create(CourseSurveyCreate(**{'name': 'Course Surveys Record Alpha', 'category': 'quality', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Course Surveys.'}))
        services["surveys"].create(CourseSurveyCreate(**{'name': 'Course Surveys Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Course Surveys.'}))
        inserted += 2
    if services["archives"].repo.count_items() == 0:
        services["archives"].create(AcademicArchiveCreate(**{'name': 'Archives Record Alpha', 'category': 'admin', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Archives.'}))
        services["archives"].create(AcademicArchiveCreate(**{'name': 'Archives Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Archives.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(EduReportCreate(**{'name': 'Analytics Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Analytics Reports.'}))
        services["reports"].create(EduReportCreate(**{'name': 'Analytics Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Analytics Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(CampusSettingCreate(**{'name': 'LMS Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for LMS Config.'}))
        services["settings"].create(CampusSettingCreate(**{'name': 'LMS Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for LMS Config.'}))
        inserted += 2
    return inserted

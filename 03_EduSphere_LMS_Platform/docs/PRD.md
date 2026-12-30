# PRD — EduSphere LMS Platform

## Vision
EduSphere LMS Platform unifies **28 productivity, finance, wellness, knowledge, operations, and platform-engineering modules** into a single local-first FastAPI + SQLite application with an interactive web portal.

## Target Users
- Developers, solo founders, students, and small teams needing a modular, zero-cost, offline-first personal & operational OS.

## Functional Modules (28)
| # | Module Key | Title | Domain Group | Primary KPI |
|---|---|---|---|---|
| 01 | `students` | Students | Academics | `Score / Value` |
| 02 | `faculty` | Faculty | Academics | `Score / Value` |
| 03 | `departments` | Departments | Admin | `Score / Value` |
| 04 | `courses` | Courses | Academics | `Score / Value` |
| 05 | `modules` | Lesson Modules | Academics | `Score / Value` |
| 06 | `assignments` | Assignments | Assessment | `Score / Value` |
| 07 | `submissions` | Submissions | Assessment | `Score / Value` |
| 08 | `exams` | Exams | Assessment | `Score / Value` |
| 09 | `grades` | Grades | Assessment | `Score / Value` |
| 10 | `attendance` | Attendance | Academics | `Score / Value` |
| 11 | `classrooms` | Classrooms | Campus | `Score / Value` |
| 12 | `timetables` | Timetables | Campus | `Score / Value` |
| 13 | `enrollments` | Enrollments | Admin | `Score / Value` |
| 14 | `library_books` | Library Books | Library | `Score / Value` |
| 15 | `book_loans` | Book Loans | Library | `Score / Value` |
| 16 | `scholarships` | Scholarships | Finance | `Score / Value` |
| 17 | `tuition_fees` | Tuition Fees | Finance | `Score / Value` |
| 18 | `payments` | Fee Payments | Finance | `Score / Value` |
| 19 | `hostels` | Hostel Rooms | Campus | `Score / Value` |
| 20 | `transport` | Transport | Campus | `Score / Value` |
| 21 | `clubs` | Student Clubs | Campus | `Score / Value` |
| 22 | `events` | Campus Events | Campus | `Score / Value` |
| 23 | `placements` | Placements | Career | `Score / Value` |
| 24 | `internships` | Internships | Career | `Score / Value` |
| 25 | `alumni` | Alumni Network | Career | `Score / Value` |
| 26 | `research` | Research Papers | Academics | `Score / Value` |
| 27 | `labs` | Lab Sessions | Academics | `Score / Value` |
| 28 | `projects` | Capstone Projects | Assessment | `Score / Value` |
| 29 | `quizzes` | Quizzes | Assessment | `Score / Value` |
| 30 | `flashcards` | Study Decks | Learning | `Score / Value` |
| 31 | `mentors` | Mentorships | Career | `Score / Value` |
| 32 | `counseling` | Counseling | Wellness | `Score / Value` |
| 33 | `badges` | Skill Badges | Learning | `Score / Value` |
| 34 | `certificates` | Certificates | Admin | `Score / Value` |
| 35 | `announcements` | Announcements | Admin | `Score / Value` |
| 36 | `complaints` | Grievances | Compliance | `Score / Value` |
| 37 | `surveys` | Course Surveys | Quality | `Score / Value` |
| 38 | `archives` | Archives | Admin | `Score / Value` |
| 39 | `reports` | Analytics Reports | Analytics | `Score / Value` |
| 40 | `settings` | LMS Config | Platform | `Score / Value` |

## Core Capabilities
1. Full CRUD, filtering, multi-field search, sorting, pagination, bulk create, and bulk delete across all 28 modules.
2. Explicit status workflow transitions and metric advancement endpoints.
3. Statistical analytics per module (mean, median, stdev, P95, outliers, category/status/priority breakdowns, completion buckets).
4. Export to CSV, JSON, and Markdown on every module.
5. In-process event bus, security/sanitization helpers, CLI management tool, and unified web portal.

"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.habits import HabitCreate
from app.application.services.habits import HabitService
from app.infrastructure.repositories.habits import SQLiteHabitRepository
from app.presentation.routers.habits import build_habits_router
from app.application.schemas.pomodoro import FocusSessionCreate
from app.application.services.pomodoro import FocusSessionService
from app.infrastructure.repositories.pomodoro import SQLiteFocusSessionRepository
from app.presentation.routers.pomodoro import build_pomodoro_router
from app.application.schemas.journal import JournalEntryCreate
from app.application.services.journal import JournalEntryService
from app.infrastructure.repositories.journal import SQLiteJournalEntryRepository
from app.presentation.routers.journal import build_journal_router
from app.application.schemas.bookmarks import BookmarkCreate
from app.application.services.bookmarks import BookmarkService
from app.infrastructure.repositories.bookmarks import SQLiteBookmarkRepository
from app.presentation.routers.bookmarks import build_bookmarks_router
from app.application.schemas.reading import BookRecordCreate
from app.application.services.reading import BookRecordService
from app.infrastructure.repositories.reading import SQLiteBookRecordRepository
from app.presentation.routers.reading import build_reading_router
from app.application.schemas.hydration import HydrationLogCreate
from app.application.services.hydration import HydrationLogService
from app.infrastructure.repositories.hydration import SQLiteHydrationLogRepository
from app.presentation.routers.hydration import build_hydration_router
from app.application.schemas.sleep import SleepLogCreate
from app.application.services.sleep import SleepLogService
from app.infrastructure.repositories.sleep import SQLiteSleepLogRepository
from app.presentation.routers.sleep import build_sleep_router
from app.application.schemas.goals import GoalCreate
from app.application.services.goals import GoalService
from app.infrastructure.repositories.goals import SQLiteGoalRepository
from app.presentation.routers.goals import build_goals_router
from app.application.schemas.notes import NoteCreate
from app.application.services.notes import NoteService
from app.infrastructure.repositories.notes import SQLiteNoteRepository
from app.presentation.routers.notes import build_notes_router
from app.application.schemas.calendar import TimeBlockCreate
from app.application.services.calendar import TimeBlockService
from app.infrastructure.repositories.calendar import SQLiteTimeBlockRepository
from app.presentation.routers.calendar import build_calendar_router
from app.application.schemas.expenses import ExpenseCreate
from app.application.services.expenses import ExpenseService
from app.infrastructure.repositories.expenses import SQLiteExpenseRepository
from app.presentation.routers.expenses import build_expenses_router
from app.application.schemas.invoices import InvoiceCreate
from app.application.services.invoices import InvoiceService
from app.infrastructure.repositories.invoices import SQLiteInvoiceRepository
from app.presentation.routers.invoices import build_invoices_router
from app.application.schemas.subscriptions import SubscriptionCreate
from app.application.services.subscriptions import SubscriptionService
from app.infrastructure.repositories.subscriptions import SQLiteSubscriptionRepository
from app.presentation.routers.subscriptions import build_subscriptions_router
from app.application.schemas.tasks import TaskItemCreate
from app.application.services.tasks import TaskItemService
from app.infrastructure.repositories.tasks import SQLiteTaskItemRepository
from app.presentation.routers.tasks import build_tasks_router
from app.application.schemas.projects import ProjectRecordCreate
from app.application.services.projects import ProjectRecordService
from app.infrastructure.repositories.projects import SQLiteProjectRecordRepository
from app.presentation.routers.projects import build_projects_router
from app.application.schemas.contacts import ContactCreate
from app.application.services.contacts import ContactService
from app.infrastructure.repositories.contacts import SQLiteContactRepository
from app.presentation.routers.contacts import build_contacts_router
from app.application.schemas.inventory import InventoryItemCreate
from app.application.services.inventory import InventoryItemService
from app.infrastructure.repositories.inventory import SQLiteInventoryItemRepository
from app.presentation.routers.inventory import build_inventory_router
from app.application.schemas.tickets import SupportTicketCreate
from app.application.services.tickets import SupportTicketService
from app.infrastructure.repositories.tickets import SQLiteSupportTicketRepository
from app.presentation.routers.tickets import build_tickets_router
from app.application.schemas.snippets import CodeSnippetCreate
from app.application.services.snippets import CodeSnippetService
from app.infrastructure.repositories.snippets import SQLiteCodeSnippetRepository
from app.presentation.routers.snippets import build_snippets_router
from app.application.schemas.knowledge import ArticleCreate
from app.application.services.knowledge import ArticleService
from app.infrastructure.repositories.knowledge import SQLiteArticleRepository
from app.presentation.routers.knowledge import build_knowledge_router
from app.application.schemas.workouts import WorkoutLogCreate
from app.application.services.workouts import WorkoutLogService
from app.infrastructure.repositories.workouts import SQLiteWorkoutLogRepository
from app.presentation.routers.workouts import build_workouts_router
from app.application.schemas.meals import MealLogCreate
from app.application.services.meals import MealLogService
from app.infrastructure.repositories.meals import SQLiteMealLogRepository
from app.presentation.routers.meals import build_meals_router
from app.application.schemas.assets import DigitalAssetCreate
from app.application.services.assets import DigitalAssetService
from app.infrastructure.repositories.assets import SQLiteDigitalAssetRepository
from app.presentation.routers.assets import build_assets_router
from app.application.schemas.notifications import NotificationCreate
from app.application.services.notifications import NotificationService
from app.infrastructure.repositories.notifications import SQLiteNotificationRepository
from app.presentation.routers.notifications import build_notifications_router
from app.application.schemas.audit import AuditEntryCreate
from app.application.services.audit import AuditEntryService
from app.infrastructure.repositories.audit import SQLiteAuditEntryRepository
from app.presentation.routers.audit import build_audit_router
from app.application.schemas.webhooks import WebhookSubCreate
from app.application.services.webhooks import WebhookSubService
from app.infrastructure.repositories.webhooks import SQLiteWebhookSubRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.reports import ReportSpecCreate
from app.application.services.reports import ReportSpecService
from app.infrastructure.repositories.reports import SQLiteReportSpecRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings_store import WorkspaceSettingCreate
from app.application.services.settings_store import WorkspaceSettingService
from app.infrastructure.repositories.settings_store import SQLiteWorkspaceSettingRepository
from app.presentation.routers.settings_store import build_settings_store_router
from app.application.schemas.budgets import BudgetPlanCreate
from app.application.services.budgets import BudgetPlanService
from app.infrastructure.repositories.budgets import SQLiteBudgetPlanRepository
from app.presentation.routers.budgets import build_budgets_router
from app.application.schemas.courses import CourseRecordCreate
from app.application.services.courses import CourseRecordService
from app.infrastructure.repositories.courses import SQLiteCourseRecordRepository
from app.presentation.routers.courses import build_courses_router
from app.application.schemas.flashcards import FlashcardDeckCreate
from app.application.services.flashcards import FlashcardDeckService
from app.infrastructure.repositories.flashcards import SQLiteFlashcardDeckRepository
from app.presentation.routers.flashcards import build_flashcards_router
from app.application.schemas.quizzes import QuizRecordCreate
from app.application.services.quizzes import QuizRecordService
from app.infrastructure.repositories.quizzes import SQLiteQuizRecordRepository
from app.presentation.routers.quizzes import build_quizzes_router
from app.application.schemas.recipes import RecipeItemCreate
from app.application.services.recipes import RecipeItemService
from app.infrastructure.repositories.recipes import SQLiteRecipeItemRepository
from app.presentation.routers.recipes import build_recipes_router
from app.application.schemas.groceries import GroceryItemCreate
from app.application.services.groceries import GroceryItemService
from app.infrastructure.repositories.groceries import SQLiteGroceryItemRepository
from app.presentation.routers.groceries import build_groceries_router
from app.application.schemas.plants import PlantCareCreate
from app.application.services.plants import PlantCareService
from app.infrastructure.repositories.plants import SQLitePlantCareRepository
from app.presentation.routers.plants import build_plants_router
from app.application.schemas.events import EventRecordCreate
from app.application.services.events import EventRecordService
from app.infrastructure.repositories.events import SQLiteEventRecordRepository
from app.presentation.routers.events import build_events_router
from app.application.schemas.polls import PollRecordCreate
from app.application.services.polls import PollRecordService
from app.infrastructure.repositories.polls import SQLitePollRecordRepository
from app.presentation.routers.polls import build_polls_router
from app.application.schemas.uptime_checks import UptimeCheckCreate
from app.application.services.uptime_checks import UptimeCheckService
from app.infrastructure.repositories.uptime_checks import SQLiteUptimeCheckRepository
from app.presentation.routers.uptime_checks import build_uptime_checks_router
from app.application.schemas.deployments import DeploymentLogCreate
from app.application.services.deployments import DeploymentLogService
from app.infrastructure.repositories.deployments import SQLiteDeploymentLogRepository
from app.presentation.routers.deployments import build_deployments_router
from app.application.schemas.incidents import IncidentRecordCreate
from app.application.services.incidents import IncidentRecordService
from app.infrastructure.repositories.incidents import SQLiteIncidentRecordRepository
from app.presentation.routers.incidents import build_incidents_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "habits",
    "title": "Habit Tracker",
    "group": "Productivity",
    "icon": "🔥",
    "desc": "Daily habits, streaks, completion rates, and category analytics.",
    "metric_field": "streak",
    "metric_label": "Streak Days",
    "status_values": [
      "active",
      "paused",
      "archived"
    ],
    "sample": {
      "name": "Morning Run",
      "category": "health",
      "status": "active",
      "streak": 7,
      "best_streak": 14,
      "target_per_week": 5,
      "priority": 2,
      "notes": "5km outdoor jog"
    }
  },
  {
    "key": "pomodoro",
    "title": "Pomodoro Focus Sessions",
    "group": "Productivity",
    "icon": "⏱️",
    "desc": "Deep-work timers, breaks, and focused minute analytics.",
    "metric_field": "duration_minutes",
    "metric_label": "Duration (min)",
    "status_values": [
      "planned",
      "running",
      "completed",
      "cancelled"
    ],
    "sample": {
      "name": "API Architecture",
      "category": "deep_work",
      "status": "completed",
      "duration_minutes": 25,
      "interruptions": 0,
      "target_minutes": 25,
      "priority": 1,
      "notes": "Designed domain ports"
    }
  },
  {
    "key": "journal",
    "title": "Daily Journal",
    "group": "Productivity",
    "icon": "📓",
    "desc": "Daily reflections, mood tracking, and word-count insights.",
    "metric_field": "word_count",
    "metric_label": "Words",
    "status_values": [
      "draft",
      "published",
      "pinned",
      "archived"
    ],
    "sample": {
      "name": "Sprint Kickoff Reflection",
      "category": "work",
      "status": "published",
      "word_count": 420,
      "mood_score": 5,
      "target_words": 300,
      "priority": 2,
      "notes": "Clear milestones ahead"
    }
  },
  {
    "key": "bookmarks",
    "title": "Bookmark Vault",
    "group": "Productivity",
    "icon": "🔖",
    "desc": "Categorized web references, click counts, and curation status.",
    "metric_field": "click_count",
    "metric_label": "Clicks",
    "status_values": [
      "inbox",
      "verified",
      "favorite",
      "archived"
    ],
    "sample": {
      "name": "FastAPI Documentation",
      "category": "engineering",
      "status": "favorite",
      "click_count": 42,
      "quality_rating": 5,
      "review_days": 30,
      "priority": 1,
      "notes": "https://fastapi.tiangolo.com"
    }
  },
  {
    "key": "reading",
    "title": "Reading Tracker",
    "group": "Productivity",
    "icon": "📚",
    "desc": "Books, page progress, ratings, and reading velocity metrics.",
    "metric_field": "pages_read",
    "metric_label": "Pages Read",
    "status_values": [
      "to_read",
      "reading",
      "finished",
      "dropped"
    ],
    "sample": {
      "name": "Designing Data-Intensive Apps",
      "category": "tech",
      "status": "reading",
      "pages_read": 210,
      "rating": 5,
      "total_pages": 616,
      "priority": 1,
      "notes": "Martin Kleppmann"
    }
  },
  {
    "key": "hydration",
    "title": "Hydration Tracker",
    "group": "Wellness",
    "icon": "💧",
    "desc": "Daily fluid intake logs in milliliters against health goals.",
    "metric_field": "amount_ml",
    "metric_label": "Amount (ml)",
    "status_values": [
      "logged",
      "on_track",
      "goal_met",
      "missed"
    ],
    "sample": {
      "name": "Morning Hydration",
      "category": "water",
      "status": "on_track",
      "amount_ml": 500,
      "electrolyte_score": 3,
      "daily_goal_ml": 2500,
      "priority": 2,
      "notes": "With lemon"
    }
  },
  {
    "key": "sleep",
    "title": "Sleep Logger",
    "group": "Wellness",
    "icon": "🌙",
    "desc": "Sleep duration, rest quality, and recovery target tracking.",
    "metric_field": "duration_minutes",
    "metric_label": "Sleep (min)",
    "status_values": [
      "rested",
      "partial",
      "deficit",
      "recovery"
    ],
    "sample": {
      "name": "Monday Night Sleep",
      "category": "night",
      "status": "rested",
      "duration_minutes": 475,
      "quality_score": 5,
      "target_minutes": 480,
      "priority": 1,
      "notes": "23:00 to 06:55"
    }
  },
  {
    "key": "goals",
    "title": "Goal & Milestone Planner",
    "group": "Productivity",
    "icon": "🎯",
    "desc": "Long-term goals, milestone counts, and achievement percentages.",
    "metric_field": "milestones_done",
    "metric_label": "Milestones Done",
    "status_values": [
      "planned",
      "in_progress",
      "achieved",
      "paused"
    ],
    "sample": {
      "name": "Launch NexusOS v1",
      "category": "career",
      "status": "in_progress",
      "milestones_done": 3,
      "confidence_score": 5,
      "milestones_total": 5,
      "priority": 1,
      "notes": "Complete core modules"
    }
  },
  {
    "key": "notes",
    "title": "Knowledge Notes",
    "group": "Knowledge",
    "icon": "🗂️",
    "desc": "Tagged notes, pinning, word counts, and quick search.",
    "metric_field": "word_count",
    "metric_label": "Word Count",
    "status_values": [
      "draft",
      "active",
      "pinned",
      "archived"
    ],
    "sample": {
      "name": "Architecture Checklist",
      "category": "engineering",
      "status": "pinned",
      "word_count": 240,
      "revision_count": 3,
      "target_words": 150,
      "priority": 1,
      "notes": "Verify layer boundaries"
    }
  },
  {
    "key": "calendar",
    "title": "Time Blocking Calendar",
    "group": "Productivity",
    "icon": "📅",
    "desc": "Scheduled time blocks, durations, and focus allocation.",
    "metric_field": "duration_minutes",
    "metric_label": "Minutes",
    "status_values": [
      "scheduled",
      "active",
      "completed",
      "rescheduled"
    ],
    "sample": {
      "name": "Morning Deep Work",
      "category": "engineering",
      "status": "completed",
      "duration_minutes": 120,
      "focus_rating": 5,
      "planned_minutes": 120,
      "priority": 1,
      "notes": "09:00-11:00"
    }
  },
  {
    "key": "expenses",
    "title": "Expense Tracker",
    "group": "Finance",
    "icon": "💸",
    "desc": "Operating expenses, budget thresholds, and category burn.",
    "metric_field": "amount_cents",
    "metric_label": "Amount (cents)",
    "status_values": [
      "pending",
      "approved",
      "reimbursed",
      "rejected"
    ],
    "sample": {
      "name": "Cloud Hosting Invoice",
      "category": "infrastructure",
      "status": "approved",
      "amount_cents": 4900,
      "tax_percent": 18,
      "budget_cents": 20000,
      "priority": 2,
      "notes": "Monthly compute"
    }
  },
  {
    "key": "invoices",
    "title": "Invoice Management",
    "group": "Finance",
    "icon": "🧾",
    "desc": "Client billing invoices, due tracking, and payment status.",
    "metric_field": "amount_cents",
    "metric_label": "Total (cents)",
    "status_values": [
      "draft",
      "sent",
      "paid",
      "overdue"
    ],
    "sample": {
      "name": "INV-2026-001 Acme Corp",
      "category": "consulting",
      "status": "sent",
      "amount_cents": 150000,
      "line_items": 4,
      "due_days": 30,
      "priority": 1,
      "notes": "Net-30 terms"
    }
  },
  {
    "key": "subscriptions",
    "title": "Subscription Tracker",
    "group": "Finance",
    "icon": "🔁",
    "desc": "Recurring SaaS and personal subscriptions with renewal cycles.",
    "metric_field": "monthly_cents",
    "metric_label": "Monthly (cents)",
    "status_values": [
      "active",
      "trial",
      "paused",
      "cancelled"
    ],
    "sample": {
      "name": "GitHub Pro",
      "category": "developer",
      "status": "active",
      "monthly_cents": 400,
      "seats": 1,
      "renewal_day": 12,
      "priority": 2,
      "notes": "Annual billed"
    }
  },
  {
    "key": "tasks",
    "title": "Kanban Task Board",
    "group": "Operations",
    "icon": "✅",
    "desc": "Actionable tasks, story points, states, and priorities.",
    "metric_field": "story_points",
    "metric_label": "Story Points",
    "status_values": [
      "backlog",
      "in_progress",
      "review",
      "done"
    ],
    "sample": {
      "name": "Implement Event Bus",
      "category": "backend",
      "status": "done",
      "story_points": 5,
      "subtasks_done": 3,
      "estimate_hours": 6,
      "priority": 1,
      "notes": "Pub/sub internal bus"
    }
  },
  {
    "key": "projects",
    "title": "Project Portfolio",
    "group": "Operations",
    "icon": "📁",
    "desc": "Portfolio projects, progress percentages, and health tracking.",
    "metric_field": "progress_pct",
    "metric_label": "Progress (%)",
    "status_values": [
      "planning",
      "active",
      "at_risk",
      "completed"
    ],
    "sample": {
      "name": "NexusOS Core",
      "category": "platform",
      "status": "active",
      "progress_pct": 80,
      "team_size": 4,
      "target_pct": 100,
      "priority": 1,
      "notes": "Q4 flagship"
    }
  },
  {
    "key": "contacts",
    "title": "CRM Contacts",
    "group": "Operations",
    "icon": "👥",
    "desc": "Business and personal contacts with interaction counts.",
    "metric_field": "interactions",
    "metric_label": "Interactions",
    "status_values": [
      "lead",
      "active",
      "vip",
      "inactive"
    ],
    "sample": {
      "name": "Aarav Sharma",
      "category": "partner",
      "status": "vip",
      "interactions": 12,
      "score": 92,
      "follow_up_days": 7,
      "priority": 1,
      "notes": "aarav@example.com"
    }
  },
  {
    "key": "inventory",
    "title": "Inventory Registry",
    "group": "Operations",
    "icon": "📦",
    "desc": "Stock levels, reorder thresholds, and unit valuation.",
    "metric_field": "quantity",
    "metric_label": "Quantity",
    "status_values": [
      "in_stock",
      "low_stock",
      "out_of_stock",
      "ordered"
    ],
    "sample": {
      "name": "USB-C Docking Station",
      "category": "hardware",
      "status": "in_stock",
      "quantity": 24,
      "unit_cost_cents": 7900,
      "reorder_level": 5,
      "priority": 2,
      "notes": "Warehouse A"
    }
  },
  {
    "key": "tickets",
    "title": "Support Helpdesk",
    "group": "Operations",
    "icon": "🎫",
    "desc": "Customer and internal issue tickets with SLA response tracking.",
    "metric_field": "response_minutes",
    "metric_label": "Response (min)",
    "status_values": [
      "open",
      "triaged",
      "resolved",
      "closed"
    ],
    "sample": {
      "name": "Export timeout on large DB",
      "category": "bug",
      "status": "triaged",
      "response_minutes": 22,
      "comments_count": 4,
      "sla_minutes": 60,
      "priority": 1,
      "notes": "Streaming fix queued"
    }
  },
  {
    "key": "snippets",
    "title": "Code Snippet Vault",
    "group": "Knowledge",
    "icon": "💻",
    "desc": "Reusable code snippets, usage frequency, and language tags.",
    "metric_field": "use_count",
    "metric_label": "Usage Count",
    "status_values": [
      "draft",
      "verified",
      "favorite",
      "deprecated"
    ],
    "sample": {
      "name": "SQLite WAL Connection",
      "category": "python",
      "status": "favorite",
      "use_count": 31,
      "stars": 5,
      "line_count": 12,
      "priority": 1,
      "notes": "PRAGMA journal_mode=WAL;"
    }
  },
  {
    "key": "knowledge",
    "title": "Knowledge Base",
    "group": "Knowledge",
    "icon": "📖",
    "desc": "Internal documentation articles, views, and helpfulness scores.",
    "metric_field": "view_count",
    "metric_label": "Views",
    "status_values": [
      "draft",
      "reviewed",
      "published",
      "archived"
    ],
    "sample": {
      "name": "Onboarding Runbook",
      "category": "ops",
      "status": "published",
      "view_count": 154,
      "helpful_votes": 28,
      "target_views": 100,
      "priority": 1,
      "notes": "Start-to-finish guide"
    }
  },
  {
    "key": "workouts",
    "title": "Workout Logger",
    "group": "Wellness",
    "icon": "🏋️",
    "desc": "Exercise sessions, volume, sets, and calorie burn estimates.",
    "metric_field": "volume_kg",
    "metric_label": "Volume (kg)",
    "status_values": [
      "planned",
      "completed",
      "skipped",
      "pr_day"
    ],
    "sample": {
      "name": "Upper Body Strength",
      "category": "strength",
      "status": "completed",
      "volume_kg": 2400,
      "sets_completed": 16,
      "target_volume_kg": 2000,
      "priority": 2,
      "notes": "Progressive overload"
    }
  },
  {
    "key": "meals",
    "title": "Meal & Nutrition Log",
    "group": "Wellness",
    "icon": "🥗",
    "desc": "Daily meals, calorie counts, protein grams, and nutrition goals.",
    "metric_field": "calories",
    "metric_label": "Calories",
    "status_values": [
      "planned",
      "logged",
      "balanced",
      "cheat"
    ],
    "sample": {
      "name": "Grilled Chicken Bowl",
      "category": "lunch",
      "status": "balanced",
      "calories": 580,
      "protein_grams": 46,
      "target_calories": 600,
      "priority": 2,
      "notes": "Brown rice & greens"
    }
  },
  {
    "key": "assets",
    "title": "Asset Registry",
    "group": "Platform",
    "icon": "🗄️",
    "desc": "Metadata registry for documents, designs, media, and datasets.",
    "metric_field": "size_kb",
    "metric_label": "Size (KB)",
    "status_values": [
      "staging",
      "active",
      "locked",
      "archived"
    ],
    "sample": {
      "name": "Brand Kit 2026.zip",
      "category": "design",
      "status": "active",
      "size_kb": 4200,
      "downloads": 19,
      "max_size_kb": 10240,
      "priority": 2,
      "notes": "Logos and palette"
    }
  },
  {
    "key": "notifications",
    "title": "Notification Center",
    "group": "Platform",
    "icon": "🔔",
    "desc": "In-app alerts, reminders, read states, and severity counts.",
    "metric_field": "severity",
    "metric_label": "Severity",
    "status_values": [
      "unread",
      "read",
      "snoozed",
      "dismissed"
    ],
    "sample": {
      "name": "Daily Backup Completed",
      "category": "system",
      "status": "unread",
      "severity": 1,
      "retry_count": 0,
      "ttl_hours": 24,
      "priority": 3,
      "notes": "SQLite snapshot ok"
    }
  },
  {
    "key": "audit",
    "title": "Audit Trail",
    "group": "Platform",
    "icon": "🛡️",
    "desc": "Immutable record of platform events, actors, and latency.",
    "metric_field": "latency_ms",
    "metric_label": "Latency (ms)",
    "status_values": [
      "info",
      "warning",
      "critical",
      "verified"
    ],
    "sample": {
      "name": "habit.created",
      "category": "mutation",
      "status": "verified",
      "latency_ms": 14,
      "actor_id": 1,
      "sla_ms": 200,
      "priority": 2,
      "notes": "Created Morning Run"
    }
  },
  {
    "key": "webhooks",
    "title": "Webhook Manager",
    "group": "Platform",
    "icon": "🔌",
    "desc": "Outbound event webhook subscriptions and delivery telemetry.",
    "metric_field": "deliveries",
    "metric_label": "Deliveries",
    "status_values": [
      "active",
      "paused",
      "failing",
      "disabled"
    ],
    "sample": {
      "name": "Slack Alerts Hook",
      "category": "alerts",
      "status": "active",
      "deliveries": 120,
      "failures": 1,
      "max_retries": 5,
      "priority": 1,
      "notes": "https://hooks.example.com/a"
    }
  },
  {
    "key": "reports",
    "title": "Reports Engine",
    "group": "Platform",
    "icon": "📊",
    "desc": "Saved analytical report definitions and run-time metrics.",
    "metric_field": "rows_generated",
    "metric_label": "Rows Exported",
    "status_values": [
      "draft",
      "scheduled",
      "generated",
      "archived"
    ],
    "sample": {
      "name": "Weekly Productivity Summary",
      "category": "executive",
      "status": "generated",
      "rows_generated": 340,
      "run_count": 12,
      "schedule_days": 7,
      "priority": 1,
      "notes": "Cross-module KPI"
    }
  },
  {
    "key": "settings_store",
    "title": "Workspace Settings",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Typed workspace configuration, feature flags, and version history.",
    "metric_field": "version_num",
    "metric_label": "Version",
    "status_values": [
      "enabled",
      "disabled",
      "beta",
      "deprecated"
    ],
    "sample": {
      "name": "feature.dark_mode",
      "category": "ui",
      "status": "enabled",
      "version_num": 2,
      "change_count": 3,
      "rollout_pct": 100,
      "priority": 2,
      "notes": "Default enabled"
    }
  },
  {
    "key": "budgets",
    "title": "Budget Planner",
    "group": "Finance",
    "icon": "💰",
    "desc": "Monthly category budgets, spent tracking, and utilization alerts.",
    "metric_field": "spent_cents",
    "metric_label": "Spent (cents)",
    "status_values": [
      "active",
      "warning",
      "exceeded",
      "closed"
    ],
    "sample": {
      "name": "Groceries Monthly Budget",
      "category": "household",
      "status": "active",
      "spent_cents": 28000,
      "rollover_cents": 3000,
      "limit_cents": 50000,
      "priority": 2,
      "notes": "Monthly food cap"
    }
  },
  {
    "key": "courses",
    "title": "Course Progress Tracker",
    "group": "Learning",
    "icon": "🎓",
    "desc": "Online courses, completed lessons, and study hour metrics.",
    "metric_field": "lessons_done",
    "metric_label": "Lessons Done",
    "status_values": [
      "enrolled",
      "in_progress",
      "completed",
      "paused"
    ],
    "sample": {
      "name": "System Design Fundamentals",
      "category": "architecture",
      "status": "in_progress",
      "lessons_done": 12,
      "hours_spent": 14,
      "lessons_total": 20,
      "priority": 1,
      "notes": "Distributed caching"
    }
  },
  {
    "key": "flashcards",
    "title": "Flashcard Decks",
    "group": "Learning",
    "icon": "🃏",
    "desc": "Spaced-repetition decks, mastered cards, and review counts.",
    "metric_field": "cards_mastered",
    "metric_label": "Cards Mastered",
    "status_values": [
      "new",
      "studying",
      "mastered",
      "archived"
    ],
    "sample": {
      "name": "Python Internals Deck",
      "category": "python",
      "status": "studying",
      "cards_mastered": 34,
      "reviews_done": 120,
      "cards_total": 50,
      "priority": 2,
      "notes": "GIL, asyncio, typing"
    }
  },
  {
    "key": "quizzes",
    "title": "Quiz Bank",
    "group": "Learning",
    "icon": "❓",
    "desc": "Practice quizzes, score tracking, and pass threshold metrics.",
    "metric_field": "score_pct",
    "metric_label": "Score (%)",
    "status_values": [
      "draft",
      "attempted",
      "passed",
      "failed"
    ],
    "sample": {
      "name": "REST API Design Quiz",
      "category": "backend",
      "status": "passed",
      "score_pct": 92,
      "attempts": 2,
      "pass_pct": 75,
      "priority": 2,
      "notes": "Strong on status codes"
    }
  },
  {
    "key": "recipes",
    "title": "Recipe Manager",
    "group": "Lifestyle",
    "icon": "🍳",
    "desc": "Saved recipes, prep times, servings, and cook frequency.",
    "metric_field": "times_cooked",
    "metric_label": "Times Cooked",
    "status_values": [
      "saved",
      "tested",
      "favorite",
      "retired"
    ],
    "sample": {
      "name": "Lemon Herb Pasta",
      "category": "dinner",
      "status": "favorite",
      "times_cooked": 11,
      "servings": 4,
      "prep_minutes": 25,
      "priority": 2,
      "notes": "Quick weeknight meal"
    }
  },
  {
    "key": "groceries",
    "title": "Grocery List",
    "group": "Lifestyle",
    "icon": "🛒",
    "desc": "Shopping items, quantities, pantry targets, and purchase status.",
    "metric_field": "quantity",
    "metric_label": "Quantity",
    "status_values": [
      "needed",
      "in_cart",
      "bought",
      "skipped"
    ],
    "sample": {
      "name": "Rolled Oats",
      "category": "pantry",
      "status": "needed",
      "quantity": 1,
      "est_cost_cents": 450,
      "target_quantity": 2,
      "priority": 2,
      "notes": "1kg bag"
    }
  },
  {
    "key": "plants",
    "title": "Plant Care Schedule",
    "group": "Lifestyle",
    "icon": "🪴",
    "desc": "Houseplant watering intervals, sunlight notes, and health scores.",
    "metric_field": "days_since_water",
    "metric_label": "Days Since Water",
    "status_values": [
      "healthy",
      "needs_water",
      "recovering",
      "dormant"
    ],
    "sample": {
      "name": "Monstera Deliciosa",
      "category": "indoor",
      "status": "healthy",
      "days_since_water": 4,
      "health_score": 9,
      "interval_days": 7,
      "priority": 2,
      "notes": "Bright indirect light"
    }
  },
  {
    "key": "events",
    "title": "Event RSVP Manager",
    "group": "Operations",
    "icon": "🎉",
    "desc": "Meetups, workshops, RSVP counts, and room capacity metrics.",
    "metric_field": "rsvp_count",
    "metric_label": "RSVPs",
    "status_values": [
      "planned",
      "open",
      "full",
      "completed"
    ],
    "sample": {
      "name": "Local Python Meetup",
      "category": "community",
      "status": "open",
      "rsvp_count": 38,
      "waitlist_count": 0,
      "capacity": 50,
      "priority": 1,
      "notes": "Lightning talks"
    }
  },
  {
    "key": "polls",
    "title": "Poll & Voting Tracker",
    "group": "Operations",
    "icon": "🗳️",
    "desc": "Team polls, vote tallies, participation targets, and status.",
    "metric_field": "votes_cast",
    "metric_label": "Votes Cast",
    "status_values": [
      "draft",
      "open",
      "closed",
      "archived"
    ],
    "sample": {
      "name": "Sprint Retro Topic Vote",
      "category": "team",
      "status": "open",
      "votes_cast": 14,
      "options_count": 4,
      "target_votes": 20,
      "priority": 2,
      "notes": "Closes Friday"
    }
  },
  {
    "key": "uptime_checks",
    "title": "Uptime Monitor",
    "group": "Platform",
    "icon": "📡",
    "desc": "Service health pings, response latency, and uptime SLA tracking.",
    "metric_field": "latency_ms",
    "metric_label": "Latency (ms)",
    "status_values": [
      "up",
      "degraded",
      "down",
      "paused"
    ],
    "sample": {
      "name": "Primary API Gateway",
      "category": "api",
      "status": "up",
      "latency_ms": 42,
      "checks_passed": 1440,
      "sla_ms": 250,
      "priority": 1,
      "notes": "https://api.example.com/health"
    }
  },
  {
    "key": "deployments",
    "title": "Deployment Tracker",
    "group": "Platform",
    "icon": "🚀",
    "desc": "Release deployments, rollout durations, and rollback metrics.",
    "metric_field": "duration_seconds",
    "metric_label": "Duration (sec)",
    "status_values": [
      "queued",
      "rolling_out",
      "succeeded",
      "rolled_back"
    ],
    "sample": {
      "name": "Release v1.0.0 Prod",
      "category": "production",
      "status": "succeeded",
      "duration_seconds": 84,
      "services_updated": 3,
      "target_seconds": 120,
      "priority": 1,
      "notes": "Zero-downtime rollout"
    }
  },
  {
    "key": "incidents",
    "title": "Incident Response Log",
    "group": "Platform",
    "icon": "🚨",
    "desc": "Operational incidents, MTTR minutes, severity, and resolution.",
    "metric_field": "mttr_minutes",
    "metric_label": "MTTR (min)",
    "status_values": [
      "investigating",
      "mitigated",
      "resolved",
      "postmortem"
    ],
    "sample": {
      "name": "High Read Latency Spike",
      "category": "database",
      "status": "resolved",
      "mttr_minutes": 28,
      "affected_users": 12,
      "sla_minutes": 60,
      "priority": 1,
      "notes": "Added missing index"
    }
  }
]

MODULE_SPECS = [
    ("habits", SQLiteHabitRepository, HabitService, build_habits_router),
    ("pomodoro", SQLiteFocusSessionRepository, FocusSessionService, build_pomodoro_router),
    ("journal", SQLiteJournalEntryRepository, JournalEntryService, build_journal_router),
    ("bookmarks", SQLiteBookmarkRepository, BookmarkService, build_bookmarks_router),
    ("reading", SQLiteBookRecordRepository, BookRecordService, build_reading_router),
    ("hydration", SQLiteHydrationLogRepository, HydrationLogService, build_hydration_router),
    ("sleep", SQLiteSleepLogRepository, SleepLogService, build_sleep_router),
    ("goals", SQLiteGoalRepository, GoalService, build_goals_router),
    ("notes", SQLiteNoteRepository, NoteService, build_notes_router),
    ("calendar", SQLiteTimeBlockRepository, TimeBlockService, build_calendar_router),
    ("expenses", SQLiteExpenseRepository, ExpenseService, build_expenses_router),
    ("invoices", SQLiteInvoiceRepository, InvoiceService, build_invoices_router),
    ("subscriptions", SQLiteSubscriptionRepository, SubscriptionService, build_subscriptions_router),
    ("tasks", SQLiteTaskItemRepository, TaskItemService, build_tasks_router),
    ("projects", SQLiteProjectRecordRepository, ProjectRecordService, build_projects_router),
    ("contacts", SQLiteContactRepository, ContactService, build_contacts_router),
    ("inventory", SQLiteInventoryItemRepository, InventoryItemService, build_inventory_router),
    ("tickets", SQLiteSupportTicketRepository, SupportTicketService, build_tickets_router),
    ("snippets", SQLiteCodeSnippetRepository, CodeSnippetService, build_snippets_router),
    ("knowledge", SQLiteArticleRepository, ArticleService, build_knowledge_router),
    ("workouts", SQLiteWorkoutLogRepository, WorkoutLogService, build_workouts_router),
    ("meals", SQLiteMealLogRepository, MealLogService, build_meals_router),
    ("assets", SQLiteDigitalAssetRepository, DigitalAssetService, build_assets_router),
    ("notifications", SQLiteNotificationRepository, NotificationService, build_notifications_router),
    ("audit", SQLiteAuditEntryRepository, AuditEntryService, build_audit_router),
    ("webhooks", SQLiteWebhookSubRepository, WebhookSubService, build_webhooks_router),
    ("reports", SQLiteReportSpecRepository, ReportSpecService, build_reports_router),
    ("settings_store", SQLiteWorkspaceSettingRepository, WorkspaceSettingService, build_settings_store_router),
    ("budgets", SQLiteBudgetPlanRepository, BudgetPlanService, build_budgets_router),
    ("courses", SQLiteCourseRecordRepository, CourseRecordService, build_courses_router),
    ("flashcards", SQLiteFlashcardDeckRepository, FlashcardDeckService, build_flashcards_router),
    ("quizzes", SQLiteQuizRecordRepository, QuizRecordService, build_quizzes_router),
    ("recipes", SQLiteRecipeItemRepository, RecipeItemService, build_recipes_router),
    ("groceries", SQLiteGroceryItemRepository, GroceryItemService, build_groceries_router),
    ("plants", SQLitePlantCareRepository, PlantCareService, build_plants_router),
    ("events", SQLiteEventRecordRepository, EventRecordService, build_events_router),
    ("polls", SQLitePollRecordRepository, PollRecordService, build_polls_router),
    ("uptime_checks", SQLiteUptimeCheckRepository, UptimeCheckService, build_uptime_checks_router),
    ("deployments", SQLiteDeploymentLogRepository, DeploymentLogService, build_deployments_router),
    ("incidents", SQLiteIncidentRecordRepository, IncidentRecordService, build_incidents_router),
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
    if services["habits"].repo.count_items() == 0:
        services["habits"].create(HabitCreate(**{'name': 'Morning Run', 'category': 'health', 'status': 'active', 'streak': 7, 'best_streak': 14, 'target_per_week': 5, 'priority': 2, 'notes': '5km outdoor jog'}))
        services["habits"].create(HabitCreate(**{'name': 'Read 20 Pages', 'category': 'learning', 'status': 'paused', 'streak': 3, 'best_streak': 9, 'target_per_week': 6, 'priority': 3, 'notes': 'Non-fiction before bed'}))
        inserted += 2
    if services["pomodoro"].repo.count_items() == 0:
        services["pomodoro"].create(FocusSessionCreate(**{'name': 'API Architecture', 'category': 'deep_work', 'status': 'completed', 'duration_minutes': 25, 'interruptions': 0, 'target_minutes': 25, 'priority': 1, 'notes': 'Designed domain ports'}))
        services["pomodoro"].create(FocusSessionCreate(**{'name': 'Code Review', 'category': 'review', 'status': 'planned', 'duration_minutes': 15, 'interruptions': 1, 'target_minutes': 20, 'priority': 3, 'notes': 'PR batch #42'}))
        inserted += 2
    if services["journal"].repo.count_items() == 0:
        services["journal"].create(JournalEntryCreate(**{'name': 'Sprint Kickoff Reflection', 'category': 'work', 'status': 'published', 'word_count': 420, 'mood_score': 5, 'target_words': 300, 'priority': 2, 'notes': 'Clear milestones ahead'}))
        services["journal"].create(JournalEntryCreate(**{'name': 'Weekend Notes', 'category': 'personal', 'status': 'draft', 'word_count': 180, 'mood_score': 4, 'target_words': 250, 'priority': 4, 'notes': 'Quiet afternoon'}))
        inserted += 2
    if services["bookmarks"].repo.count_items() == 0:
        services["bookmarks"].create(BookmarkCreate(**{'name': 'FastAPI Documentation', 'category': 'engineering', 'status': 'favorite', 'click_count': 42, 'quality_rating': 5, 'review_days': 30, 'priority': 1, 'notes': 'https://fastapi.tiangolo.com'}))
        services["bookmarks"].create(BookmarkCreate(**{'name': 'SQLite WAL Guide', 'category': 'database', 'status': 'verified', 'click_count': 12, 'quality_rating': 4, 'review_days': 60, 'priority': 3, 'notes': 'https://sqlite.org/wal.html'}))
        inserted += 2
    if services["reading"].repo.count_items() == 0:
        services["reading"].create(BookRecordCreate(**{'name': 'Designing Data-Intensive Apps', 'category': 'tech', 'status': 'reading', 'pages_read': 210, 'rating': 5, 'total_pages': 616, 'priority': 1, 'notes': 'Martin Kleppmann'}))
        services["reading"].create(BookRecordCreate(**{'name': 'Deep Work', 'category': 'productivity', 'status': 'finished', 'pages_read': 296, 'rating': 5, 'total_pages': 296, 'priority': 2, 'notes': 'Cal Newport'}))
        inserted += 2
    if services["hydration"].repo.count_items() == 0:
        services["hydration"].create(HydrationLogCreate(**{'name': 'Morning Hydration', 'category': 'water', 'status': 'on_track', 'amount_ml': 500, 'electrolyte_score': 3, 'daily_goal_ml': 2500, 'priority': 2, 'notes': 'With lemon'}))
        services["hydration"].create(HydrationLogCreate(**{'name': 'Post-Workout Bottle', 'category': 'electrolyte', 'status': 'goal_met', 'amount_ml': 750, 'electrolyte_score': 5, 'daily_goal_ml': 2500, 'priority': 1, 'notes': 'After cycling'}))
        inserted += 2
    if services["sleep"].repo.count_items() == 0:
        services["sleep"].create(SleepLogCreate(**{'name': 'Monday Night Sleep', 'category': 'night', 'status': 'rested', 'duration_minutes': 475, 'quality_score': 5, 'target_minutes': 480, 'priority': 1, 'notes': '23:00 to 06:55'}))
        services["sleep"].create(SleepLogCreate(**{'name': 'Short Nap', 'category': 'nap', 'status': 'recovery', 'duration_minutes': 30, 'quality_score': 4, 'target_minutes': 30, 'priority': 3, 'notes': 'Afternoon reset'}))
        inserted += 2
    if services["goals"].repo.count_items() == 0:
        services["goals"].create(GoalCreate(**{'name': 'Launch NexusOS v1', 'category': 'career', 'status': 'in_progress', 'milestones_done': 3, 'confidence_score': 5, 'milestones_total': 5, 'priority': 1, 'notes': 'Complete core modules'}))
        services["goals"].create(GoalCreate(**{'name': 'Run Half Marathon', 'category': 'fitness', 'status': 'planned', 'milestones_done': 1, 'confidence_score': 4, 'milestones_total': 6, 'priority': 2, 'notes': '12-week plan'}))
        inserted += 2
    if services["notes"].repo.count_items() == 0:
        services["notes"].create(NoteCreate(**{'name': 'Architecture Checklist', 'category': 'engineering', 'status': 'pinned', 'word_count': 240, 'revision_count': 3, 'target_words': 150, 'priority': 1, 'notes': 'Verify layer boundaries'}))
        services["notes"].create(NoteCreate(**{'name': 'Meeting Takeaways', 'category': 'team', 'status': 'active', 'word_count': 110, 'revision_count': 1, 'target_words': 100, 'priority': 3, 'notes': 'Weekly sync'}))
        inserted += 2
    if services["calendar"].repo.count_items() == 0:
        services["calendar"].create(TimeBlockCreate(**{'name': 'Morning Deep Work', 'category': 'engineering', 'status': 'completed', 'duration_minutes': 120, 'focus_rating': 5, 'planned_minutes': 120, 'priority': 1, 'notes': '09:00-11:00'}))
        services["calendar"].create(TimeBlockCreate(**{'name': 'Team Standup', 'category': 'meeting', 'status': 'scheduled', 'duration_minutes': 30, 'focus_rating': 4, 'planned_minutes': 30, 'priority': 2, 'notes': '11:15-11:45'}))
        inserted += 2
    if services["expenses"].repo.count_items() == 0:
        services["expenses"].create(ExpenseCreate(**{'name': 'Cloud Hosting Invoice', 'category': 'infrastructure', 'status': 'approved', 'amount_cents': 4900, 'tax_percent': 18, 'budget_cents': 20000, 'priority': 2, 'notes': 'Monthly compute'}))
        services["expenses"].create(ExpenseCreate(**{'name': 'Office Supplies', 'category': 'operations', 'status': 'pending', 'amount_cents': 2350, 'tax_percent': 10, 'budget_cents': 10000, 'priority': 4, 'notes': 'Notebooks and pens'}))
        inserted += 2
    if services["invoices"].repo.count_items() == 0:
        services["invoices"].create(InvoiceCreate(**{'name': 'INV-2026-001 Acme Corp', 'category': 'consulting', 'status': 'sent', 'amount_cents': 150000, 'line_items': 4, 'due_days': 30, 'priority': 1, 'notes': 'Net-30 terms'}))
        services["invoices"].create(InvoiceCreate(**{'name': 'INV-2026-002 Beta Ltd', 'category': 'retainer', 'status': 'paid', 'amount_cents': 85000, 'line_items': 2, 'due_days': 15, 'priority': 2, 'notes': 'Q4 support'}))
        inserted += 2
    if services["subscriptions"].repo.count_items() == 0:
        services["subscriptions"].create(SubscriptionCreate(**{'name': 'GitHub Pro', 'category': 'developer', 'status': 'active', 'monthly_cents': 400, 'seats': 1, 'renewal_day': 12, 'priority': 2, 'notes': 'Annual billed'}))
        services["subscriptions"].create(SubscriptionCreate(**{'name': 'Design Tool Trial', 'category': 'design', 'status': 'trial', 'monthly_cents': 1200, 'seats': 3, 'renewal_day': 28, 'priority': 3, 'notes': 'Review before renewal'}))
        inserted += 2
    if services["tasks"].repo.count_items() == 0:
        services["tasks"].create(TaskItemCreate(**{'name': 'Implement Event Bus', 'category': 'backend', 'status': 'done', 'story_points': 5, 'subtasks_done': 3, 'estimate_hours': 6, 'priority': 1, 'notes': 'Pub/sub internal bus'}))
        services["tasks"].create(TaskItemCreate(**{'name': 'Add Export Dialog', 'category': 'frontend', 'status': 'in_progress', 'story_points': 3, 'subtasks_done': 1, 'estimate_hours': 4, 'priority': 2, 'notes': 'CSV/JSON button'}))
        inserted += 2
    if services["projects"].repo.count_items() == 0:
        services["projects"].create(ProjectRecordCreate(**{'name': 'NexusOS Core', 'category': 'platform', 'status': 'active', 'progress_pct': 80, 'team_size': 4, 'target_pct': 100, 'priority': 1, 'notes': 'Q4 flagship'}))
        services["projects"].create(ProjectRecordCreate(**{'name': 'Mobile Companion', 'category': 'mobile', 'status': 'planning', 'progress_pct': 15, 'team_size': 2, 'target_pct': 100, 'priority': 3, 'notes': 'Discovery phase'}))
        inserted += 2
    if services["contacts"].repo.count_items() == 0:
        services["contacts"].create(ContactCreate(**{'name': 'Aarav Sharma', 'category': 'partner', 'status': 'vip', 'interactions': 12, 'score': 92, 'follow_up_days': 7, 'priority': 1, 'notes': 'aarav@example.com'}))
        services["contacts"].create(ContactCreate(**{'name': 'Maya Patel', 'category': 'client', 'status': 'lead', 'interactions': 3, 'score': 68, 'follow_up_days': 14, 'priority': 3, 'notes': 'maya@example.com'}))
        inserted += 2
    if services["inventory"].repo.count_items() == 0:
        services["inventory"].create(InventoryItemCreate(**{'name': 'USB-C Docking Station', 'category': 'hardware', 'status': 'in_stock', 'quantity': 24, 'unit_cost_cents': 7900, 'reorder_level': 5, 'priority': 2, 'notes': 'Warehouse A'}))
        services["inventory"].create(InventoryItemCreate(**{'name': 'Thermal Labels Pack', 'category': 'supplies', 'status': 'low_stock', 'quantity': 3, 'unit_cost_cents': 1200, 'reorder_level': 10, 'priority': 1, 'notes': 'Reorder this week'}))
        inserted += 2
    if services["tickets"].repo.count_items() == 0:
        services["tickets"].create(SupportTicketCreate(**{'name': 'Export timeout on large DB', 'category': 'bug', 'status': 'triaged', 'response_minutes': 22, 'comments_count': 4, 'sla_minutes': 60, 'priority': 1, 'notes': 'Streaming fix queued'}))
        services["tickets"].create(SupportTicketCreate(**{'name': 'Add dark mode contrast option', 'category': 'feature', 'status': 'open', 'response_minutes': 45, 'comments_count': 1, 'sla_minutes': 240, 'priority': 4, 'notes': 'UX backlog'}))
        inserted += 2
    if services["snippets"].repo.count_items() == 0:
        services["snippets"].create(CodeSnippetCreate(**{'name': 'SQLite WAL Connection', 'category': 'python', 'status': 'favorite', 'use_count': 31, 'stars': 5, 'line_count': 12, 'priority': 1, 'notes': 'PRAGMA journal_mode=WAL;'}))
        services["snippets"].create(CodeSnippetCreate(**{'name': 'Pytest Fixture Factory', 'category': 'testing', 'status': 'verified', 'use_count': 18, 'stars': 4, 'line_count': 18, 'priority': 2, 'notes': 'Reusable tmp_path DB'}))
        inserted += 2
    if services["knowledge"].repo.count_items() == 0:
        services["knowledge"].create(ArticleCreate(**{'name': 'Onboarding Runbook', 'category': 'ops', 'status': 'published', 'view_count': 154, 'helpful_votes': 28, 'target_views': 100, 'priority': 1, 'notes': 'Start-to-finish guide'}))
        services["knowledge"].create(ArticleCreate(**{'name': 'Release Checklist', 'category': 'engineering', 'status': 'reviewed', 'view_count': 64, 'helpful_votes': 11, 'target_views': 80, 'priority': 2, 'notes': 'Verify CI green'}))
        inserted += 2
    if services["workouts"].repo.count_items() == 0:
        services["workouts"].create(WorkoutLogCreate(**{'name': 'Upper Body Strength', 'category': 'strength', 'status': 'completed', 'volume_kg': 2400, 'sets_completed': 16, 'target_volume_kg': 2000, 'priority': 2, 'notes': 'Progressive overload'}))
        services["workouts"].create(WorkoutLogCreate(**{'name': 'Zone 2 Cardio', 'category': 'cardio', 'status': 'pr_day', 'volume_kg': 600, 'sets_completed': 1, 'target_volume_kg': 500, 'priority': 3, 'notes': '45m steady pace'}))
        inserted += 2
    if services["meals"].repo.count_items() == 0:
        services["meals"].create(MealLogCreate(**{'name': 'Grilled Chicken Bowl', 'category': 'lunch', 'status': 'balanced', 'calories': 580, 'protein_grams': 46, 'target_calories': 600, 'priority': 2, 'notes': 'Brown rice & greens'}))
        services["meals"].create(MealLogCreate(**{'name': 'Greek Yogurt Parfait', 'category': 'breakfast', 'status': 'logged', 'calories': 320, 'protein_grams': 24, 'target_calories': 400, 'priority': 3, 'notes': 'Berries and oats'}))
        inserted += 2
    if services["assets"].repo.count_items() == 0:
        services["assets"].create(DigitalAssetCreate(**{'name': 'Brand Kit 2026.zip', 'category': 'design', 'status': 'active', 'size_kb': 4200, 'downloads': 19, 'max_size_kb': 10240, 'priority': 2, 'notes': 'Logos and palette'}))
        services["assets"].create(DigitalAssetCreate(**{'name': 'Architecture Diagram.svg', 'category': 'docs', 'status': 'locked', 'size_kb': 180, 'downloads': 44, 'max_size_kb': 2048, 'priority': 1, 'notes': 'v1.0 approved'}))
        inserted += 2
    if services["notifications"].repo.count_items() == 0:
        services["notifications"].create(NotificationCreate(**{'name': 'Daily Backup Completed', 'category': 'system', 'status': 'unread', 'severity': 1, 'retry_count': 0, 'ttl_hours': 24, 'priority': 3, 'notes': 'SQLite snapshot ok'}))
        services["notifications"].create(NotificationCreate(**{'name': 'Invoice Due Soon', 'category': 'finance', 'status': 'read', 'severity': 3, 'retry_count': 1, 'ttl_hours': 72, 'priority': 1, 'notes': 'INV-2026-001'}))
        inserted += 2
    if services["audit"].repo.count_items() == 0:
        services["audit"].create(AuditEntryCreate(**{'name': 'habit.created', 'category': 'mutation', 'status': 'verified', 'latency_ms': 14, 'actor_id': 1, 'sla_ms': 200, 'priority': 2, 'notes': 'Created Morning Run'}))
        services["audit"].create(AuditEntryCreate(**{'name': 'backup.exported', 'category': 'security', 'status': 'info', 'latency_ms': 88, 'actor_id': 1, 'sla_ms': 500, 'priority': 1, 'notes': 'Nightly archive'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(WebhookSubCreate(**{'name': 'Slack Alerts Hook', 'category': 'alerts', 'status': 'active', 'deliveries': 120, 'failures': 1, 'max_retries': 5, 'priority': 1, 'notes': 'https://hooks.example.com/a'}))
        services["webhooks"].create(WebhookSubCreate(**{'name': 'Analytics Sink', 'category': 'metrics', 'status': 'paused', 'deliveries': 45, 'failures': 4, 'max_retries': 3, 'priority': 3, 'notes': 'https://sink.example.com/b'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(ReportSpecCreate(**{'name': 'Weekly Productivity Summary', 'category': 'executive', 'status': 'generated', 'rows_generated': 340, 'run_count': 12, 'schedule_days': 7, 'priority': 1, 'notes': 'Cross-module KPI'}))
        services["reports"].create(ReportSpecCreate(**{'name': 'Monthly Burn Report', 'category': 'finance', 'status': 'scheduled', 'rows_generated': 85, 'run_count': 4, 'schedule_days': 30, 'priority': 2, 'notes': 'Expenses + Subscriptions'}))
        inserted += 2
    if services["settings_store"].repo.count_items() == 0:
        services["settings_store"].create(WorkspaceSettingCreate(**{'name': 'feature.dark_mode', 'category': 'ui', 'status': 'enabled', 'version_num': 2, 'change_count': 3, 'rollout_pct': 100, 'priority': 2, 'notes': 'Default enabled'}))
        services["settings_store"].create(WorkspaceSettingCreate(**{'name': 'feature.ai_assistant', 'category': 'beta', 'status': 'beta', 'version_num': 1, 'change_count': 1, 'rollout_pct': 25, 'priority': 3, 'notes': 'Opt-in flag'}))
        inserted += 2
    if services["budgets"].repo.count_items() == 0:
        services["budgets"].create(BudgetPlanCreate(**{'name': 'Groceries Monthly Budget', 'category': 'household', 'status': 'active', 'spent_cents': 28000, 'rollover_cents': 3000, 'limit_cents': 50000, 'priority': 2, 'notes': 'Monthly food cap'}))
        services["budgets"].create(BudgetPlanCreate(**{'name': 'Software Tools Budget', 'category': 'engineering', 'status': 'warning', 'spent_cents': 19000, 'rollover_cents': 0, 'limit_cents': 20000, 'priority': 1, 'notes': 'SaaS renewals'}))
        inserted += 2
    if services["courses"].repo.count_items() == 0:
        services["courses"].create(CourseRecordCreate(**{'name': 'System Design Fundamentals', 'category': 'architecture', 'status': 'in_progress', 'lessons_done': 12, 'hours_spent': 14, 'lessons_total': 20, 'priority': 1, 'notes': 'Distributed caching'}))
        services["courses"].create(CourseRecordCreate(**{'name': 'Advanced SQL Tuning', 'category': 'database', 'status': 'enrolled', 'lessons_done': 2, 'hours_spent': 2, 'lessons_total': 15, 'priority': 3, 'notes': 'Indexes and query plans'}))
        inserted += 2
    if services["flashcards"].repo.count_items() == 0:
        services["flashcards"].create(FlashcardDeckCreate(**{'name': 'Python Internals Deck', 'category': 'python', 'status': 'studying', 'cards_mastered': 34, 'reviews_done': 120, 'cards_total': 50, 'priority': 2, 'notes': 'GIL, asyncio, typing'}))
        services["flashcards"].create(FlashcardDeckCreate(**{'name': 'HTTP Status Codes', 'category': 'web', 'status': 'mastered', 'cards_mastered': 25, 'reviews_done': 60, 'cards_total': 25, 'priority': 3, 'notes': 'Quick recall'}))
        inserted += 2
    if services["quizzes"].repo.count_items() == 0:
        services["quizzes"].create(QuizRecordCreate(**{'name': 'REST API Design Quiz', 'category': 'backend', 'status': 'passed', 'score_pct': 92, 'attempts': 2, 'pass_pct': 75, 'priority': 2, 'notes': 'Strong on status codes'}))
        services["quizzes"].create(QuizRecordCreate(**{'name': 'Security Basics Quiz', 'category': 'security', 'status': 'attempted', 'score_pct': 68, 'attempts': 1, 'pass_pct': 75, 'priority': 1, 'notes': 'Review OWASP Top 10'}))
        inserted += 2
    if services["recipes"].repo.count_items() == 0:
        services["recipes"].create(RecipeItemCreate(**{'name': 'Lemon Herb Pasta', 'category': 'dinner', 'status': 'favorite', 'times_cooked': 11, 'servings': 4, 'prep_minutes': 25, 'priority': 2, 'notes': 'Quick weeknight meal'}))
        services["recipes"].create(RecipeItemCreate(**{'name': 'Veggie Stir Fry', 'category': 'lunch', 'status': 'tested', 'times_cooked': 4, 'servings': 2, 'prep_minutes': 20, 'priority': 3, 'notes': 'High protein tofu'}))
        inserted += 2
    if services["groceries"].repo.count_items() == 0:
        services["groceries"].create(GroceryItemCreate(**{'name': 'Rolled Oats', 'category': 'pantry', 'status': 'needed', 'quantity': 1, 'est_cost_cents': 450, 'target_quantity': 2, 'priority': 2, 'notes': '1kg bag'}))
        services["groceries"].create(GroceryItemCreate(**{'name': 'Olive Oil', 'category': 'cooking', 'status': 'bought', 'quantity': 1, 'est_cost_cents': 1200, 'target_quantity': 1, 'priority': 3, 'notes': 'Extra virgin'}))
        inserted += 2
    if services["plants"].repo.count_items() == 0:
        services["plants"].create(PlantCareCreate(**{'name': 'Monstera Deliciosa', 'category': 'indoor', 'status': 'healthy', 'days_since_water': 4, 'health_score': 9, 'interval_days': 7, 'priority': 2, 'notes': 'Bright indirect light'}))
        services["plants"].create(PlantCareCreate(**{'name': 'Snake Plant', 'category': 'succulent', 'status': 'needs_water', 'days_since_water': 14, 'health_score': 8, 'interval_days': 14, 'priority': 3, 'notes': 'Bedroom corner'}))
        inserted += 2
    if services["events"].repo.count_items() == 0:
        services["events"].create(EventRecordCreate(**{'name': 'Local Python Meetup', 'category': 'community', 'status': 'open', 'rsvp_count': 38, 'waitlist_count': 0, 'capacity': 50, 'priority': 1, 'notes': 'Lightning talks'}))
        services["events"].create(EventRecordCreate(**{'name': 'API Security Workshop', 'category': 'training', 'status': 'full', 'rsvp_count': 30, 'waitlist_count': 6, 'capacity': 30, 'priority': 2, 'notes': 'Hands-on lab'}))
        inserted += 2
    if services["polls"].repo.count_items() == 0:
        services["polls"].create(PollRecordCreate(**{'name': 'Sprint Retro Topic Vote', 'category': 'team', 'status': 'open', 'votes_cast': 14, 'options_count': 4, 'target_votes': 20, 'priority': 2, 'notes': 'Closes Friday'}))
        services["polls"].create(PollRecordCreate(**{'name': 'Office Lunch Choice', 'category': 'social', 'status': 'closed', 'votes_cast': 18, 'options_count': 3, 'target_votes': 15, 'priority': 4, 'notes': 'Winner: Thai'}))
        inserted += 2
    if services["uptime_checks"].repo.count_items() == 0:
        services["uptime_checks"].create(UptimeCheckCreate(**{'name': 'Primary API Gateway', 'category': 'api', 'status': 'up', 'latency_ms': 42, 'checks_passed': 1440, 'sla_ms': 250, 'priority': 1, 'notes': 'https://api.example.com/health'}))
        services["uptime_checks"].create(UptimeCheckCreate(**{'name': 'Docs Static Site', 'category': 'web', 'status': 'up', 'latency_ms': 19, 'checks_passed': 1440, 'sla_ms': 300, 'priority': 3, 'notes': 'CDN edge'}))
        inserted += 2
    if services["deployments"].repo.count_items() == 0:
        services["deployments"].create(DeploymentLogCreate(**{'name': 'Release v1.0.0 Prod', 'category': 'production', 'status': 'succeeded', 'duration_seconds': 84, 'services_updated': 3, 'target_seconds': 120, 'priority': 1, 'notes': 'Zero-downtime rollout'}))
        services["deployments"].create(DeploymentLogCreate(**{'name': 'Staging Hotfix', 'category': 'staging', 'status': 'queued', 'duration_seconds': 0, 'services_updated': 1, 'target_seconds': 60, 'priority': 2, 'notes': 'Fix CSV header escaping'}))
        inserted += 2
    if services["incidents"].repo.count_items() == 0:
        services["incidents"].create(IncidentRecordCreate(**{'name': 'High Read Latency Spike', 'category': 'database', 'status': 'resolved', 'mttr_minutes': 28, 'affected_users': 12, 'sla_minutes': 60, 'priority': 1, 'notes': 'Added missing index'}))
        services["incidents"].create(IncidentRecordCreate(**{'name': 'Webhook Retry Backlog', 'category': 'integrations', 'status': 'mitigated', 'mttr_minutes': 41, 'affected_users': 3, 'sla_minutes': 90, 'priority': 2, 'notes': 'Drained queue'}))
        inserted += 2
    return inserted

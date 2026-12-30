"""Central registry wiring all 28 NexusOS domain modules."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.database import DatabaseManager
from app.core.events import EventBus
from app.application.schemas.accounts import BankAccountCreate
from app.application.services.accounts import BankAccountService
from app.infrastructure.repositories.accounts import SQLiteBankAccountRepository
from app.presentation.routers.accounts import build_accounts_router
from app.application.schemas.customers import BankCustomerCreate
from app.application.services.customers import BankCustomerService
from app.infrastructure.repositories.customers import SQLiteBankCustomerRepository
from app.presentation.routers.customers import build_customers_router
from app.application.schemas.transactions import LedgerTxCreate
from app.application.services.transactions import LedgerTxService
from app.infrastructure.repositories.transactions import SQLiteLedgerTxRepository
from app.presentation.routers.transactions import build_transactions_router
from app.application.schemas.journals import JournalBatchCreate
from app.application.services.journals import JournalBatchService
from app.infrastructure.repositories.journals import SQLiteJournalBatchRepository
from app.presentation.routers.journals import build_journals_router
from app.application.schemas.wallets import DigitalWalletCreate
from app.application.services.wallets import DigitalWalletService
from app.infrastructure.repositories.wallets import SQLiteDigitalWalletRepository
from app.presentation.routers.wallets import build_wallets_router
from app.application.schemas.cards import PaymentCardCreate
from app.application.services.cards import PaymentCardService
from app.infrastructure.repositories.cards import SQLitePaymentCardRepository
from app.presentation.routers.cards import build_cards_router
from app.application.schemas.transfers import WireTransferCreate
from app.application.services.transfers import WireTransferService
from app.infrastructure.repositories.transfers import SQLiteWireTransferRepository
from app.presentation.routers.transfers import build_transfers_router
from app.application.schemas.payouts import PayoutBatchCreate
from app.application.services.payouts import PayoutBatchService
from app.infrastructure.repositories.payouts import SQLitePayoutBatchRepository
from app.presentation.routers.payouts import build_payouts_router
from app.application.schemas.deposits import TermDepositCreate
from app.application.services.deposits import TermDepositService
from app.infrastructure.repositories.deposits import SQLiteTermDepositRepository
from app.presentation.routers.deposits import build_deposits_router
from app.application.schemas.loans import LoanAccountCreate
from app.application.services.loans import LoanAccountService
from app.infrastructure.repositories.loans import SQLiteLoanAccountRepository
from app.presentation.routers.loans import build_loans_router
from app.application.schemas.repayments import LoanRepaymentCreate
from app.application.services.repayments import LoanRepaymentService
from app.infrastructure.repositories.repayments import SQLiteLoanRepaymentRepository
from app.presentation.routers.repayments import build_repayments_router
from app.application.schemas.collaterals import CollateralAssetCreate
from app.application.services.collaterals import CollateralAssetService
from app.infrastructure.repositories.collaterals import SQLiteCollateralAssetRepository
from app.presentation.routers.collaterals import build_collaterals_router
from app.application.schemas.credit_scores import CreditCheckCreate
from app.application.services.credit_scores import CreditCheckService
from app.infrastructure.repositories.credit_scores import SQLiteCreditCheckRepository
from app.presentation.routers.credit_scores import build_credit_scores_router
from app.application.schemas.kyc_cases import KycCaseCreate
from app.application.services.kyc_cases import KycCaseService
from app.infrastructure.repositories.kyc_cases import SQLiteKycCaseRepository
from app.presentation.routers.kyc_cases import build_kyc_cases_router
from app.application.schemas.aml_alerts import AmlAlertCreate
from app.application.services.aml_alerts import AmlAlertService
from app.infrastructure.repositories.aml_alerts import SQLiteAmlAlertRepository
from app.presentation.routers.aml_alerts import build_aml_alerts_router
from app.application.schemas.fraud_rules import FraudRuleCreate
from app.application.services.fraud_rules import FraudRuleService
from app.infrastructure.repositories.fraud_rules import SQLiteFraudRuleRepository
from app.presentation.routers.fraud_rules import build_fraud_rules_router
from app.application.schemas.invoices import FinInvoiceCreate
from app.application.services.invoices import FinInvoiceService
from app.infrastructure.repositories.invoices import SQLiteFinInvoiceRepository
from app.presentation.routers.invoices import build_invoices_router
from app.application.schemas.bills import VendorBillCreate
from app.application.services.bills import VendorBillService
from app.infrastructure.repositories.bills import SQLiteVendorBillRepository
from app.presentation.routers.bills import build_bills_router
from app.application.schemas.budgets import CostBudgetCreate
from app.application.services.budgets import CostBudgetService
from app.infrastructure.repositories.budgets import SQLiteCostBudgetRepository
from app.presentation.routers.budgets import build_budgets_router
from app.application.schemas.tax_filings import TaxFilingCreate
from app.application.services.tax_filings import TaxFilingService
from app.infrastructure.repositories.tax_filings import SQLiteTaxFilingRepository
from app.presentation.routers.tax_filings import build_tax_filings_router
from app.application.schemas.fx_rates import FxRateQuoteCreate
from app.application.services.fx_rates import FxRateQuoteService
from app.infrastructure.repositories.fx_rates import SQLiteFxRateQuoteRepository
from app.presentation.routers.fx_rates import build_fx_rates_router
from app.application.schemas.hedges import FxHedgeCreate
from app.application.services.hedges import FxHedgeService
from app.infrastructure.repositories.hedges import SQLiteFxHedgeRepository
from app.presentation.routers.hedges import build_hedges_router
from app.application.schemas.portfolios import AssetPortfolioCreate
from app.application.services.portfolios import AssetPortfolioService
from app.infrastructure.repositories.portfolios import SQLiteAssetPortfolioRepository
from app.presentation.routers.portfolios import build_portfolios_router
from app.application.schemas.holdings import EquityHoldingCreate
from app.application.services.holdings import EquityHoldingService
from app.infrastructure.repositories.holdings import SQLiteEquityHoldingRepository
from app.presentation.routers.holdings import build_holdings_router
from app.application.schemas.dividends import DividendPayoutCreate
from app.application.services.dividends import DividendPayoutService
from app.infrastructure.repositories.dividends import SQLiteDividendPayoutRepository
from app.presentation.routers.dividends import build_dividends_router
from app.application.schemas.merchants import MerchantProfileCreate
from app.application.services.merchants import MerchantProfileService
from app.infrastructure.repositories.merchants import SQLiteMerchantProfileRepository
from app.presentation.routers.merchants import build_merchants_router
from app.application.schemas.chargebacks import ChargebackCaseCreate
from app.application.services.chargebacks import ChargebackCaseService
from app.infrastructure.repositories.chargebacks import SQLiteChargebackCaseRepository
from app.presentation.routers.chargebacks import build_chargebacks_router
from app.application.schemas.settlements import SettlementRunCreate
from app.application.services.settlements import SettlementRunService
from app.infrastructure.repositories.settlements import SQLiteSettlementRunRepository
from app.presentation.routers.settlements import build_settlements_router
from app.application.schemas.escrows import EscrowHoldCreate
from app.application.services.escrows import EscrowHoldService
from app.infrastructure.repositories.escrows import SQLiteEscrowHoldRepository
from app.presentation.routers.escrows import build_escrows_router
from app.application.schemas.subscriptions import RecurringPlanCreate
from app.application.services.subscriptions import RecurringPlanService
from app.infrastructure.repositories.subscriptions import SQLiteRecurringPlanRepository
from app.presentation.routers.subscriptions import build_subscriptions_router
from app.application.schemas.receipts import ReceiptRecordCreate
from app.application.services.receipts import ReceiptRecordService
from app.infrastructure.repositories.receipts import SQLiteReceiptRecordRepository
from app.presentation.routers.receipts import build_receipts_router
from app.application.schemas.reconcile import ReconcileJobCreate
from app.application.services.reconcile import ReconcileJobService
from app.infrastructure.repositories.reconcile import SQLiteReconcileJobRepository
from app.presentation.routers.reconcile import build_reconcile_router
from app.application.schemas.branches import BranchOfficeCreate
from app.application.services.branches import BranchOfficeService
from app.infrastructure.repositories.branches import SQLiteBranchOfficeRepository
from app.presentation.routers.branches import build_branches_router
from app.application.schemas.advisors import AdvisorProfileCreate
from app.application.services.advisors import AdvisorProfileService
from app.infrastructure.repositories.advisors import SQLiteAdvisorProfileRepository
from app.presentation.routers.advisors import build_advisors_router
from app.application.schemas.disputes import ClientDisputeCreate
from app.application.services.disputes import ClientDisputeService
from app.infrastructure.repositories.disputes import SQLiteClientDisputeRepository
from app.presentation.routers.disputes import build_disputes_router
from app.application.schemas.audits import FinAuditLogCreate
from app.application.services.audits import FinAuditLogService
from app.infrastructure.repositories.audits import SQLiteFinAuditLogRepository
from app.presentation.routers.audits import build_audits_router
from app.application.schemas.webhooks import BankWebhookCreate
from app.application.services.webhooks import BankWebhookService
from app.infrastructure.repositories.webhooks import SQLiteBankWebhookRepository
from app.presentation.routers.webhooks import build_webhooks_router
from app.application.schemas.notices import BankNoticeCreate
from app.application.services.notices import BankNoticeService
from app.infrastructure.repositories.notices import SQLiteBankNoticeRepository
from app.presentation.routers.notices import build_notices_router
from app.application.schemas.reports import FinReportCreate
from app.application.services.reports import FinReportService
from app.infrastructure.repositories.reports import SQLiteFinReportRepository
from app.presentation.routers.reports import build_reports_router
from app.application.schemas.settings import LedgerSettingCreate
from app.application.services.settings import LedgerSettingService
from app.infrastructure.repositories.settings import SQLiteLedgerSettingRepository
from app.presentation.routers.settings import build_settings_router

MODULE_CATALOG: list[dict[str, Any]] = [
  {
    "key": "accounts",
    "title": "Accounts",
    "group": "Core",
    "icon": "🏦",
    "desc": "Manage accounts records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Accounts Record Alpha",
      "category": "core",
      "status": "active",
      "metric_value": 15,
      "secondary_value": 3,
      "target_value": 20,
      "priority": 1,
      "notes": "Primary operational entry for Accounts."
    }
  },
  {
    "key": "customers",
    "title": "Customers",
    "group": "Core",
    "icon": "👤",
    "desc": "Manage customers records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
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
      "category": "core",
      "status": "active",
      "metric_value": 17,
      "secondary_value": 4,
      "target_value": 22,
      "priority": 2,
      "notes": "Primary operational entry for Customers."
    }
  },
  {
    "key": "transactions",
    "title": "Transactions",
    "group": "Ledger",
    "icon": "💸",
    "desc": "Manage transactions records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Transactions Record Alpha",
      "category": "ledger",
      "status": "active",
      "metric_value": 19,
      "secondary_value": 5,
      "target_value": 24,
      "priority": 3,
      "notes": "Primary operational entry for Transactions."
    }
  },
  {
    "key": "journals",
    "title": "Journal Entries",
    "group": "Ledger",
    "icon": "📒",
    "desc": "Manage journal entries records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Journal Entries Record Alpha",
      "category": "ledger",
      "status": "active",
      "metric_value": 21,
      "secondary_value": 6,
      "target_value": 26,
      "priority": 4,
      "notes": "Primary operational entry for Journal Entries."
    }
  },
  {
    "key": "wallets",
    "title": "Wallets",
    "group": "Core",
    "icon": "👛",
    "desc": "Manage wallets records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Wallets Record Alpha",
      "category": "core",
      "status": "active",
      "metric_value": 23,
      "secondary_value": 7,
      "target_value": 28,
      "priority": 5,
      "notes": "Primary operational entry for Wallets."
    }
  },
  {
    "key": "cards",
    "title": "Cards",
    "group": "Payments",
    "icon": "💳",
    "desc": "Manage cards records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Cards Record Alpha",
      "category": "payments",
      "status": "active",
      "metric_value": 25,
      "secondary_value": 8,
      "target_value": 30,
      "priority": 1,
      "notes": "Primary operational entry for Cards."
    }
  },
  {
    "key": "transfers",
    "title": "Transfers",
    "group": "Payments",
    "icon": "🔁",
    "desc": "Manage transfers records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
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
      "category": "payments",
      "status": "active",
      "metric_value": 27,
      "secondary_value": 9,
      "target_value": 32,
      "priority": 2,
      "notes": "Primary operational entry for Transfers."
    }
  },
  {
    "key": "payouts",
    "title": "Payouts",
    "group": "Payments",
    "icon": "📤",
    "desc": "Manage payouts records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Payouts Record Alpha",
      "category": "payments",
      "status": "active",
      "metric_value": 29,
      "secondary_value": 3,
      "target_value": 34,
      "priority": 3,
      "notes": "Primary operational entry for Payouts."
    }
  },
  {
    "key": "deposits",
    "title": "Term Deposits",
    "group": "Treasury",
    "icon": "💰",
    "desc": "Manage term deposits records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Term Deposits Record Alpha",
      "category": "treasury",
      "status": "active",
      "metric_value": 31,
      "secondary_value": 4,
      "target_value": 36,
      "priority": 4,
      "notes": "Primary operational entry for Term Deposits."
    }
  },
  {
    "key": "loans",
    "title": "Loans",
    "group": "Lending",
    "icon": "📄",
    "desc": "Manage loans records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Loans Record Alpha",
      "category": "lending",
      "status": "active",
      "metric_value": 33,
      "secondary_value": 5,
      "target_value": 38,
      "priority": 5,
      "notes": "Primary operational entry for Loans."
    }
  },
  {
    "key": "repayments",
    "title": "Repayments",
    "group": "Lending",
    "icon": "📆",
    "desc": "Manage repayments records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Repayments Record Alpha",
      "category": "lending",
      "status": "active",
      "metric_value": 35,
      "secondary_value": 6,
      "target_value": 40,
      "priority": 1,
      "notes": "Primary operational entry for Repayments."
    }
  },
  {
    "key": "collaterals",
    "title": "Collaterals",
    "group": "Lending",
    "icon": "🏠",
    "desc": "Manage collaterals records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Collaterals Record Alpha",
      "category": "lending",
      "status": "active",
      "metric_value": 37,
      "secondary_value": 7,
      "target_value": 42,
      "priority": 2,
      "notes": "Primary operational entry for Collaterals."
    }
  },
  {
    "key": "credit_scores",
    "title": "Credit Checks",
    "group": "Risk",
    "icon": "📊",
    "desc": "Manage credit checks records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Credit Checks Record Alpha",
      "category": "risk",
      "status": "active",
      "metric_value": 39,
      "secondary_value": 8,
      "target_value": 44,
      "priority": 3,
      "notes": "Primary operational entry for Credit Checks."
    }
  },
  {
    "key": "kyc_cases",
    "title": "KYC Verification",
    "group": "Compliance",
    "icon": "🪪",
    "desc": "Manage kyc verification records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "KYC Verification Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 41,
      "secondary_value": 9,
      "target_value": 46,
      "priority": 4,
      "notes": "Primary operational entry for KYC Verification."
    }
  },
  {
    "key": "aml_alerts",
    "title": "AML Alerts",
    "group": "Compliance",
    "icon": "🚨",
    "desc": "Manage aml alerts records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "AML Alerts Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 43,
      "secondary_value": 3,
      "target_value": 48,
      "priority": 5,
      "notes": "Primary operational entry for AML Alerts."
    }
  },
  {
    "key": "fraud_rules",
    "title": "Fraud Rules",
    "group": "Risk",
    "icon": "🛡️",
    "desc": "Manage fraud rules records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Fraud Rules Record Alpha",
      "category": "risk",
      "status": "active",
      "metric_value": 45,
      "secondary_value": 4,
      "target_value": 50,
      "priority": 1,
      "notes": "Primary operational entry for Fraud Rules."
    }
  },
  {
    "key": "invoices",
    "title": "Invoices",
    "group": "Billing",
    "icon": "🧾",
    "desc": "Manage invoices records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Invoices Record Alpha",
      "category": "billing",
      "status": "active",
      "metric_value": 47,
      "secondary_value": 5,
      "target_value": 52,
      "priority": 2,
      "notes": "Primary operational entry for Invoices."
    }
  },
  {
    "key": "bills",
    "title": "Vendor Bills",
    "group": "Billing",
    "icon": "📑",
    "desc": "Manage vendor bills records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Vendor Bills Record Alpha",
      "category": "billing",
      "status": "active",
      "metric_value": 49,
      "secondary_value": 6,
      "target_value": 54,
      "priority": 3,
      "notes": "Primary operational entry for Vendor Bills."
    }
  },
  {
    "key": "budgets",
    "title": "Budgets",
    "group": "Accounting",
    "icon": "📉",
    "desc": "Manage budgets records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Budgets Record Alpha",
      "category": "accounting",
      "status": "active",
      "metric_value": 51,
      "secondary_value": 7,
      "target_value": 56,
      "priority": 4,
      "notes": "Primary operational entry for Budgets."
    }
  },
  {
    "key": "tax_filings",
    "title": "Tax Filings",
    "group": "Compliance",
    "icon": "🏛️",
    "desc": "Manage tax filings records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Tax Filings Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 53,
      "secondary_value": 8,
      "target_value": 58,
      "priority": 5,
      "notes": "Primary operational entry for Tax Filings."
    }
  },
  {
    "key": "fx_rates",
    "title": "FX Rates",
    "group": "Treasury",
    "icon": "💱",
    "desc": "Manage fx rates records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "FX Rates Record Alpha",
      "category": "treasury",
      "status": "active",
      "metric_value": 55,
      "secondary_value": 9,
      "target_value": 60,
      "priority": 1,
      "notes": "Primary operational entry for FX Rates."
    }
  },
  {
    "key": "hedges",
    "title": "FX Hedges",
    "group": "Treasury",
    "icon": "⚖️",
    "desc": "Manage fx hedges records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "FX Hedges Record Alpha",
      "category": "treasury",
      "status": "active",
      "metric_value": 57,
      "secondary_value": 3,
      "target_value": 62,
      "priority": 2,
      "notes": "Primary operational entry for FX Hedges."
    }
  },
  {
    "key": "portfolios",
    "title": "Portfolios",
    "group": "Wealth",
    "icon": "📈",
    "desc": "Manage portfolios records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Portfolios Record Alpha",
      "category": "wealth",
      "status": "active",
      "metric_value": 59,
      "secondary_value": 4,
      "target_value": 64,
      "priority": 3,
      "notes": "Primary operational entry for Portfolios."
    }
  },
  {
    "key": "holdings",
    "title": "Holdings",
    "group": "Wealth",
    "icon": "💎",
    "desc": "Manage holdings records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Holdings Record Alpha",
      "category": "wealth",
      "status": "active",
      "metric_value": 61,
      "secondary_value": 5,
      "target_value": 66,
      "priority": 4,
      "notes": "Primary operational entry for Holdings."
    }
  },
  {
    "key": "dividends",
    "title": "Dividends",
    "group": "Wealth",
    "icon": "🪙",
    "desc": "Manage dividends records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Dividends Record Alpha",
      "category": "wealth",
      "status": "active",
      "metric_value": 63,
      "secondary_value": 6,
      "target_value": 68,
      "priority": 5,
      "notes": "Primary operational entry for Dividends."
    }
  },
  {
    "key": "merchants",
    "title": "Merchants",
    "group": "Payments",
    "icon": "🏪",
    "desc": "Manage merchants records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Merchants Record Alpha",
      "category": "payments",
      "status": "active",
      "metric_value": 65,
      "secondary_value": 7,
      "target_value": 70,
      "priority": 1,
      "notes": "Primary operational entry for Merchants."
    }
  },
  {
    "key": "chargebacks",
    "title": "Chargebacks",
    "group": "Risk",
    "icon": "↩️",
    "desc": "Manage chargebacks records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Chargebacks Record Alpha",
      "category": "risk",
      "status": "active",
      "metric_value": 67,
      "secondary_value": 8,
      "target_value": 72,
      "priority": 2,
      "notes": "Primary operational entry for Chargebacks."
    }
  },
  {
    "key": "settlements",
    "title": "Settlements",
    "group": "Treasury",
    "icon": "🤝",
    "desc": "Manage settlements records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Settlements Record Alpha",
      "category": "treasury",
      "status": "active",
      "metric_value": 69,
      "secondary_value": 9,
      "target_value": 74,
      "priority": 3,
      "notes": "Primary operational entry for Settlements."
    }
  },
  {
    "key": "escrows",
    "title": "Escrow Holds",
    "group": "Payments",
    "icon": "🔒",
    "desc": "Manage escrow holds records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Escrow Holds Record Alpha",
      "category": "payments",
      "status": "active",
      "metric_value": 71,
      "secondary_value": 3,
      "target_value": 76,
      "priority": 4,
      "notes": "Primary operational entry for Escrow Holds."
    }
  },
  {
    "key": "subscriptions",
    "title": "Subscriptions",
    "group": "Billing",
    "icon": "🔄",
    "desc": "Manage subscriptions records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Subscriptions Record Alpha",
      "category": "billing",
      "status": "active",
      "metric_value": 73,
      "secondary_value": 4,
      "target_value": 78,
      "priority": 5,
      "notes": "Primary operational entry for Subscriptions."
    }
  },
  {
    "key": "receipts",
    "title": "Receipts",
    "group": "Accounting",
    "icon": "🧾",
    "desc": "Manage receipts records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Receipts Record Alpha",
      "category": "accounting",
      "status": "active",
      "metric_value": 75,
      "secondary_value": 5,
      "target_value": 80,
      "priority": 1,
      "notes": "Primary operational entry for Receipts."
    }
  },
  {
    "key": "reconcile",
    "title": "Reconciliation",
    "group": "Accounting",
    "icon": "✔️",
    "desc": "Manage reconciliation records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Reconciliation Record Alpha",
      "category": "accounting",
      "status": "active",
      "metric_value": 77,
      "secondary_value": 6,
      "target_value": 82,
      "priority": 2,
      "notes": "Primary operational entry for Reconciliation."
    }
  },
  {
    "key": "branches",
    "title": "Branches",
    "group": "Core",
    "icon": "🏢",
    "desc": "Manage branches records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Branches Record Alpha",
      "category": "core",
      "status": "active",
      "metric_value": 79,
      "secondary_value": 7,
      "target_value": 84,
      "priority": 3,
      "notes": "Primary operational entry for Branches."
    }
  },
  {
    "key": "advisors",
    "title": "Advisors",
    "group": "Wealth",
    "icon": "👔",
    "desc": "Manage advisors records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Advisors Record Alpha",
      "category": "wealth",
      "status": "active",
      "metric_value": 81,
      "secondary_value": 8,
      "target_value": 86,
      "priority": 4,
      "notes": "Primary operational entry for Advisors."
    }
  },
  {
    "key": "disputes",
    "title": "Disputes",
    "group": "Compliance",
    "icon": "⚠️",
    "desc": "Manage disputes records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Disputes Record Alpha",
      "category": "compliance",
      "status": "active",
      "metric_value": 83,
      "secondary_value": 9,
      "target_value": 88,
      "priority": 5,
      "notes": "Primary operational entry for Disputes."
    }
  },
  {
    "key": "audits",
    "title": "Audit Logs",
    "group": "Compliance",
    "icon": "🕵️",
    "desc": "Manage audit logs records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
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
      "metric_value": 85,
      "secondary_value": 3,
      "target_value": 90,
      "priority": 1,
      "notes": "Primary operational entry for Audit Logs."
    }
  },
  {
    "key": "webhooks",
    "title": "Webhooks",
    "group": "Platform",
    "icon": "🔌",
    "desc": "Manage webhooks records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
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
    "key": "notices",
    "title": "Notices",
    "group": "Platform",
    "icon": "🔔",
    "desc": "Manage notices records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Notices Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 89,
      "secondary_value": 5,
      "target_value": 94,
      "priority": 3,
      "notes": "Primary operational entry for Notices."
    }
  },
  {
    "key": "reports",
    "title": "Reports",
    "group": "Analytics",
    "icon": "📋",
    "desc": "Manage reports records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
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
    "title": "Bank Config",
    "group": "Platform",
    "icon": "⚙️",
    "desc": "Manage bank config records, workflow status, analytics, and exports inside FinLedger Banking Platform.",
    "metric_field": "metric_value",
    "metric_label": "Score / Value",
    "status_values": [
      "planned",
      "active",
      "review",
      "completed"
    ],
    "sample": {
      "name": "Bank Config Record Alpha",
      "category": "platform",
      "status": "active",
      "metric_value": 93,
      "secondary_value": 7,
      "target_value": 98,
      "priority": 5,
      "notes": "Primary operational entry for Bank Config."
    }
  }
]

MODULE_SPECS = [
    ("accounts", SQLiteBankAccountRepository, BankAccountService, build_accounts_router),
    ("customers", SQLiteBankCustomerRepository, BankCustomerService, build_customers_router),
    ("transactions", SQLiteLedgerTxRepository, LedgerTxService, build_transactions_router),
    ("journals", SQLiteJournalBatchRepository, JournalBatchService, build_journals_router),
    ("wallets", SQLiteDigitalWalletRepository, DigitalWalletService, build_wallets_router),
    ("cards", SQLitePaymentCardRepository, PaymentCardService, build_cards_router),
    ("transfers", SQLiteWireTransferRepository, WireTransferService, build_transfers_router),
    ("payouts", SQLitePayoutBatchRepository, PayoutBatchService, build_payouts_router),
    ("deposits", SQLiteTermDepositRepository, TermDepositService, build_deposits_router),
    ("loans", SQLiteLoanAccountRepository, LoanAccountService, build_loans_router),
    ("repayments", SQLiteLoanRepaymentRepository, LoanRepaymentService, build_repayments_router),
    ("collaterals", SQLiteCollateralAssetRepository, CollateralAssetService, build_collaterals_router),
    ("credit_scores", SQLiteCreditCheckRepository, CreditCheckService, build_credit_scores_router),
    ("kyc_cases", SQLiteKycCaseRepository, KycCaseService, build_kyc_cases_router),
    ("aml_alerts", SQLiteAmlAlertRepository, AmlAlertService, build_aml_alerts_router),
    ("fraud_rules", SQLiteFraudRuleRepository, FraudRuleService, build_fraud_rules_router),
    ("invoices", SQLiteFinInvoiceRepository, FinInvoiceService, build_invoices_router),
    ("bills", SQLiteVendorBillRepository, VendorBillService, build_bills_router),
    ("budgets", SQLiteCostBudgetRepository, CostBudgetService, build_budgets_router),
    ("tax_filings", SQLiteTaxFilingRepository, TaxFilingService, build_tax_filings_router),
    ("fx_rates", SQLiteFxRateQuoteRepository, FxRateQuoteService, build_fx_rates_router),
    ("hedges", SQLiteFxHedgeRepository, FxHedgeService, build_hedges_router),
    ("portfolios", SQLiteAssetPortfolioRepository, AssetPortfolioService, build_portfolios_router),
    ("holdings", SQLiteEquityHoldingRepository, EquityHoldingService, build_holdings_router),
    ("dividends", SQLiteDividendPayoutRepository, DividendPayoutService, build_dividends_router),
    ("merchants", SQLiteMerchantProfileRepository, MerchantProfileService, build_merchants_router),
    ("chargebacks", SQLiteChargebackCaseRepository, ChargebackCaseService, build_chargebacks_router),
    ("settlements", SQLiteSettlementRunRepository, SettlementRunService, build_settlements_router),
    ("escrows", SQLiteEscrowHoldRepository, EscrowHoldService, build_escrows_router),
    ("subscriptions", SQLiteRecurringPlanRepository, RecurringPlanService, build_subscriptions_router),
    ("receipts", SQLiteReceiptRecordRepository, ReceiptRecordService, build_receipts_router),
    ("reconcile", SQLiteReconcileJobRepository, ReconcileJobService, build_reconcile_router),
    ("branches", SQLiteBranchOfficeRepository, BranchOfficeService, build_branches_router),
    ("advisors", SQLiteAdvisorProfileRepository, AdvisorProfileService, build_advisors_router),
    ("disputes", SQLiteClientDisputeRepository, ClientDisputeService, build_disputes_router),
    ("audits", SQLiteFinAuditLogRepository, FinAuditLogService, build_audits_router),
    ("webhooks", SQLiteBankWebhookRepository, BankWebhookService, build_webhooks_router),
    ("notices", SQLiteBankNoticeRepository, BankNoticeService, build_notices_router),
    ("reports", SQLiteFinReportRepository, FinReportService, build_reports_router),
    ("settings", SQLiteLedgerSettingRepository, LedgerSettingService, build_settings_router),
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
    if services["accounts"].repo.count_items() == 0:
        services["accounts"].create(BankAccountCreate(**{'name': 'Accounts Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 15, 'secondary_value': 3, 'target_value': 20, 'priority': 1, 'notes': 'Primary operational entry for Accounts.'}))
        services["accounts"].create(BankAccountCreate(**{'name': 'Accounts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 5, 'secondary_value': 1, 'target_value': 15, 'priority': 3, 'notes': 'Secondary baseline record for Accounts.'}))
        inserted += 2
    if services["customers"].repo.count_items() == 0:
        services["customers"].create(BankCustomerCreate(**{'name': 'Customers Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 17, 'secondary_value': 4, 'target_value': 22, 'priority': 2, 'notes': 'Primary operational entry for Customers.'}))
        services["customers"].create(BankCustomerCreate(**{'name': 'Customers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 6, 'secondary_value': 2, 'target_value': 16, 'priority': 4, 'notes': 'Secondary baseline record for Customers.'}))
        inserted += 2
    if services["transactions"].repo.count_items() == 0:
        services["transactions"].create(LedgerTxCreate(**{'name': 'Transactions Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 19, 'secondary_value': 5, 'target_value': 24, 'priority': 3, 'notes': 'Primary operational entry for Transactions.'}))
        services["transactions"].create(LedgerTxCreate(**{'name': 'Transactions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 7, 'secondary_value': 3, 'target_value': 17, 'priority': 5, 'notes': 'Secondary baseline record for Transactions.'}))
        inserted += 2
    if services["journals"].repo.count_items() == 0:
        services["journals"].create(JournalBatchCreate(**{'name': 'Journal Entries Record Alpha', 'category': 'ledger', 'status': 'active', 'metric_value': 21, 'secondary_value': 6, 'target_value': 26, 'priority': 4, 'notes': 'Primary operational entry for Journal Entries.'}))
        services["journals"].create(JournalBatchCreate(**{'name': 'Journal Entries Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 8, 'secondary_value': 4, 'target_value': 18, 'priority': 1, 'notes': 'Secondary baseline record for Journal Entries.'}))
        inserted += 2
    if services["wallets"].repo.count_items() == 0:
        services["wallets"].create(DigitalWalletCreate(**{'name': 'Wallets Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 23, 'secondary_value': 7, 'target_value': 28, 'priority': 5, 'notes': 'Primary operational entry for Wallets.'}))
        services["wallets"].create(DigitalWalletCreate(**{'name': 'Wallets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 9, 'secondary_value': 1, 'target_value': 19, 'priority': 2, 'notes': 'Secondary baseline record for Wallets.'}))
        inserted += 2
    if services["cards"].repo.count_items() == 0:
        services["cards"].create(PaymentCardCreate(**{'name': 'Cards Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 25, 'secondary_value': 8, 'target_value': 30, 'priority': 1, 'notes': 'Primary operational entry for Cards.'}))
        services["cards"].create(PaymentCardCreate(**{'name': 'Cards Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 10, 'secondary_value': 2, 'target_value': 20, 'priority': 3, 'notes': 'Secondary baseline record for Cards.'}))
        inserted += 2
    if services["transfers"].repo.count_items() == 0:
        services["transfers"].create(WireTransferCreate(**{'name': 'Transfers Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 27, 'secondary_value': 9, 'target_value': 32, 'priority': 2, 'notes': 'Primary operational entry for Transfers.'}))
        services["transfers"].create(WireTransferCreate(**{'name': 'Transfers Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 11, 'secondary_value': 3, 'target_value': 21, 'priority': 4, 'notes': 'Secondary baseline record for Transfers.'}))
        inserted += 2
    if services["payouts"].repo.count_items() == 0:
        services["payouts"].create(PayoutBatchCreate(**{'name': 'Payouts Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 29, 'secondary_value': 3, 'target_value': 34, 'priority': 3, 'notes': 'Primary operational entry for Payouts.'}))
        services["payouts"].create(PayoutBatchCreate(**{'name': 'Payouts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 12, 'secondary_value': 4, 'target_value': 22, 'priority': 5, 'notes': 'Secondary baseline record for Payouts.'}))
        inserted += 2
    if services["deposits"].repo.count_items() == 0:
        services["deposits"].create(TermDepositCreate(**{'name': 'Term Deposits Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 31, 'secondary_value': 4, 'target_value': 36, 'priority': 4, 'notes': 'Primary operational entry for Term Deposits.'}))
        services["deposits"].create(TermDepositCreate(**{'name': 'Term Deposits Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 13, 'secondary_value': 1, 'target_value': 23, 'priority': 1, 'notes': 'Secondary baseline record for Term Deposits.'}))
        inserted += 2
    if services["loans"].repo.count_items() == 0:
        services["loans"].create(LoanAccountCreate(**{'name': 'Loans Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 33, 'secondary_value': 5, 'target_value': 38, 'priority': 5, 'notes': 'Primary operational entry for Loans.'}))
        services["loans"].create(LoanAccountCreate(**{'name': 'Loans Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 14, 'secondary_value': 2, 'target_value': 24, 'priority': 2, 'notes': 'Secondary baseline record for Loans.'}))
        inserted += 2
    if services["repayments"].repo.count_items() == 0:
        services["repayments"].create(LoanRepaymentCreate(**{'name': 'Repayments Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 35, 'secondary_value': 6, 'target_value': 40, 'priority': 1, 'notes': 'Primary operational entry for Repayments.'}))
        services["repayments"].create(LoanRepaymentCreate(**{'name': 'Repayments Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 15, 'secondary_value': 3, 'target_value': 25, 'priority': 3, 'notes': 'Secondary baseline record for Repayments.'}))
        inserted += 2
    if services["collaterals"].repo.count_items() == 0:
        services["collaterals"].create(CollateralAssetCreate(**{'name': 'Collaterals Record Alpha', 'category': 'lending', 'status': 'active', 'metric_value': 37, 'secondary_value': 7, 'target_value': 42, 'priority': 2, 'notes': 'Primary operational entry for Collaterals.'}))
        services["collaterals"].create(CollateralAssetCreate(**{'name': 'Collaterals Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 16, 'secondary_value': 4, 'target_value': 26, 'priority': 4, 'notes': 'Secondary baseline record for Collaterals.'}))
        inserted += 2
    if services["credit_scores"].repo.count_items() == 0:
        services["credit_scores"].create(CreditCheckCreate(**{'name': 'Credit Checks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 39, 'secondary_value': 8, 'target_value': 44, 'priority': 3, 'notes': 'Primary operational entry for Credit Checks.'}))
        services["credit_scores"].create(CreditCheckCreate(**{'name': 'Credit Checks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 17, 'secondary_value': 1, 'target_value': 27, 'priority': 5, 'notes': 'Secondary baseline record for Credit Checks.'}))
        inserted += 2
    if services["kyc_cases"].repo.count_items() == 0:
        services["kyc_cases"].create(KycCaseCreate(**{'name': 'KYC Verification Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 41, 'secondary_value': 9, 'target_value': 46, 'priority': 4, 'notes': 'Primary operational entry for KYC Verification.'}))
        services["kyc_cases"].create(KycCaseCreate(**{'name': 'KYC Verification Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 18, 'secondary_value': 2, 'target_value': 28, 'priority': 1, 'notes': 'Secondary baseline record for KYC Verification.'}))
        inserted += 2
    if services["aml_alerts"].repo.count_items() == 0:
        services["aml_alerts"].create(AmlAlertCreate(**{'name': 'AML Alerts Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 43, 'secondary_value': 3, 'target_value': 48, 'priority': 5, 'notes': 'Primary operational entry for AML Alerts.'}))
        services["aml_alerts"].create(AmlAlertCreate(**{'name': 'AML Alerts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 19, 'secondary_value': 3, 'target_value': 29, 'priority': 2, 'notes': 'Secondary baseline record for AML Alerts.'}))
        inserted += 2
    if services["fraud_rules"].repo.count_items() == 0:
        services["fraud_rules"].create(FraudRuleCreate(**{'name': 'Fraud Rules Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 45, 'secondary_value': 4, 'target_value': 50, 'priority': 1, 'notes': 'Primary operational entry for Fraud Rules.'}))
        services["fraud_rules"].create(FraudRuleCreate(**{'name': 'Fraud Rules Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 20, 'secondary_value': 4, 'target_value': 30, 'priority': 3, 'notes': 'Secondary baseline record for Fraud Rules.'}))
        inserted += 2
    if services["invoices"].repo.count_items() == 0:
        services["invoices"].create(FinInvoiceCreate(**{'name': 'Invoices Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 47, 'secondary_value': 5, 'target_value': 52, 'priority': 2, 'notes': 'Primary operational entry for Invoices.'}))
        services["invoices"].create(FinInvoiceCreate(**{'name': 'Invoices Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 21, 'secondary_value': 1, 'target_value': 31, 'priority': 4, 'notes': 'Secondary baseline record for Invoices.'}))
        inserted += 2
    if services["bills"].repo.count_items() == 0:
        services["bills"].create(VendorBillCreate(**{'name': 'Vendor Bills Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 49, 'secondary_value': 6, 'target_value': 54, 'priority': 3, 'notes': 'Primary operational entry for Vendor Bills.'}))
        services["bills"].create(VendorBillCreate(**{'name': 'Vendor Bills Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 22, 'secondary_value': 2, 'target_value': 32, 'priority': 5, 'notes': 'Secondary baseline record for Vendor Bills.'}))
        inserted += 2
    if services["budgets"].repo.count_items() == 0:
        services["budgets"].create(CostBudgetCreate(**{'name': 'Budgets Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 51, 'secondary_value': 7, 'target_value': 56, 'priority': 4, 'notes': 'Primary operational entry for Budgets.'}))
        services["budgets"].create(CostBudgetCreate(**{'name': 'Budgets Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 23, 'secondary_value': 3, 'target_value': 33, 'priority': 1, 'notes': 'Secondary baseline record for Budgets.'}))
        inserted += 2
    if services["tax_filings"].repo.count_items() == 0:
        services["tax_filings"].create(TaxFilingCreate(**{'name': 'Tax Filings Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 53, 'secondary_value': 8, 'target_value': 58, 'priority': 5, 'notes': 'Primary operational entry for Tax Filings.'}))
        services["tax_filings"].create(TaxFilingCreate(**{'name': 'Tax Filings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 24, 'secondary_value': 4, 'target_value': 34, 'priority': 2, 'notes': 'Secondary baseline record for Tax Filings.'}))
        inserted += 2
    if services["fx_rates"].repo.count_items() == 0:
        services["fx_rates"].create(FxRateQuoteCreate(**{'name': 'FX Rates Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 55, 'secondary_value': 9, 'target_value': 60, 'priority': 1, 'notes': 'Primary operational entry for FX Rates.'}))
        services["fx_rates"].create(FxRateQuoteCreate(**{'name': 'FX Rates Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 25, 'secondary_value': 1, 'target_value': 35, 'priority': 3, 'notes': 'Secondary baseline record for FX Rates.'}))
        inserted += 2
    if services["hedges"].repo.count_items() == 0:
        services["hedges"].create(FxHedgeCreate(**{'name': 'FX Hedges Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 57, 'secondary_value': 3, 'target_value': 62, 'priority': 2, 'notes': 'Primary operational entry for FX Hedges.'}))
        services["hedges"].create(FxHedgeCreate(**{'name': 'FX Hedges Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 26, 'secondary_value': 2, 'target_value': 36, 'priority': 4, 'notes': 'Secondary baseline record for FX Hedges.'}))
        inserted += 2
    if services["portfolios"].repo.count_items() == 0:
        services["portfolios"].create(AssetPortfolioCreate(**{'name': 'Portfolios Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 59, 'secondary_value': 4, 'target_value': 64, 'priority': 3, 'notes': 'Primary operational entry for Portfolios.'}))
        services["portfolios"].create(AssetPortfolioCreate(**{'name': 'Portfolios Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 27, 'secondary_value': 3, 'target_value': 37, 'priority': 5, 'notes': 'Secondary baseline record for Portfolios.'}))
        inserted += 2
    if services["holdings"].repo.count_items() == 0:
        services["holdings"].create(EquityHoldingCreate(**{'name': 'Holdings Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 61, 'secondary_value': 5, 'target_value': 66, 'priority': 4, 'notes': 'Primary operational entry for Holdings.'}))
        services["holdings"].create(EquityHoldingCreate(**{'name': 'Holdings Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 28, 'secondary_value': 4, 'target_value': 38, 'priority': 1, 'notes': 'Secondary baseline record for Holdings.'}))
        inserted += 2
    if services["dividends"].repo.count_items() == 0:
        services["dividends"].create(DividendPayoutCreate(**{'name': 'Dividends Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 63, 'secondary_value': 6, 'target_value': 68, 'priority': 5, 'notes': 'Primary operational entry for Dividends.'}))
        services["dividends"].create(DividendPayoutCreate(**{'name': 'Dividends Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 29, 'secondary_value': 1, 'target_value': 39, 'priority': 2, 'notes': 'Secondary baseline record for Dividends.'}))
        inserted += 2
    if services["merchants"].repo.count_items() == 0:
        services["merchants"].create(MerchantProfileCreate(**{'name': 'Merchants Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 65, 'secondary_value': 7, 'target_value': 70, 'priority': 1, 'notes': 'Primary operational entry for Merchants.'}))
        services["merchants"].create(MerchantProfileCreate(**{'name': 'Merchants Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 30, 'secondary_value': 2, 'target_value': 40, 'priority': 3, 'notes': 'Secondary baseline record for Merchants.'}))
        inserted += 2
    if services["chargebacks"].repo.count_items() == 0:
        services["chargebacks"].create(ChargebackCaseCreate(**{'name': 'Chargebacks Record Alpha', 'category': 'risk', 'status': 'active', 'metric_value': 67, 'secondary_value': 8, 'target_value': 72, 'priority': 2, 'notes': 'Primary operational entry for Chargebacks.'}))
        services["chargebacks"].create(ChargebackCaseCreate(**{'name': 'Chargebacks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 31, 'secondary_value': 3, 'target_value': 41, 'priority': 4, 'notes': 'Secondary baseline record for Chargebacks.'}))
        inserted += 2
    if services["settlements"].repo.count_items() == 0:
        services["settlements"].create(SettlementRunCreate(**{'name': 'Settlements Record Alpha', 'category': 'treasury', 'status': 'active', 'metric_value': 69, 'secondary_value': 9, 'target_value': 74, 'priority': 3, 'notes': 'Primary operational entry for Settlements.'}))
        services["settlements"].create(SettlementRunCreate(**{'name': 'Settlements Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 32, 'secondary_value': 4, 'target_value': 42, 'priority': 5, 'notes': 'Secondary baseline record for Settlements.'}))
        inserted += 2
    if services["escrows"].repo.count_items() == 0:
        services["escrows"].create(EscrowHoldCreate(**{'name': 'Escrow Holds Record Alpha', 'category': 'payments', 'status': 'active', 'metric_value': 71, 'secondary_value': 3, 'target_value': 76, 'priority': 4, 'notes': 'Primary operational entry for Escrow Holds.'}))
        services["escrows"].create(EscrowHoldCreate(**{'name': 'Escrow Holds Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 33, 'secondary_value': 1, 'target_value': 43, 'priority': 1, 'notes': 'Secondary baseline record for Escrow Holds.'}))
        inserted += 2
    if services["subscriptions"].repo.count_items() == 0:
        services["subscriptions"].create(RecurringPlanCreate(**{'name': 'Subscriptions Record Alpha', 'category': 'billing', 'status': 'active', 'metric_value': 73, 'secondary_value': 4, 'target_value': 78, 'priority': 5, 'notes': 'Primary operational entry for Subscriptions.'}))
        services["subscriptions"].create(RecurringPlanCreate(**{'name': 'Subscriptions Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 34, 'secondary_value': 2, 'target_value': 44, 'priority': 2, 'notes': 'Secondary baseline record for Subscriptions.'}))
        inserted += 2
    if services["receipts"].repo.count_items() == 0:
        services["receipts"].create(ReceiptRecordCreate(**{'name': 'Receipts Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 75, 'secondary_value': 5, 'target_value': 80, 'priority': 1, 'notes': 'Primary operational entry for Receipts.'}))
        services["receipts"].create(ReceiptRecordCreate(**{'name': 'Receipts Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 35, 'secondary_value': 3, 'target_value': 45, 'priority': 3, 'notes': 'Secondary baseline record for Receipts.'}))
        inserted += 2
    if services["reconcile"].repo.count_items() == 0:
        services["reconcile"].create(ReconcileJobCreate(**{'name': 'Reconciliation Record Alpha', 'category': 'accounting', 'status': 'active', 'metric_value': 77, 'secondary_value': 6, 'target_value': 82, 'priority': 2, 'notes': 'Primary operational entry for Reconciliation.'}))
        services["reconcile"].create(ReconcileJobCreate(**{'name': 'Reconciliation Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 36, 'secondary_value': 4, 'target_value': 46, 'priority': 4, 'notes': 'Secondary baseline record for Reconciliation.'}))
        inserted += 2
    if services["branches"].repo.count_items() == 0:
        services["branches"].create(BranchOfficeCreate(**{'name': 'Branches Record Alpha', 'category': 'core', 'status': 'active', 'metric_value': 79, 'secondary_value': 7, 'target_value': 84, 'priority': 3, 'notes': 'Primary operational entry for Branches.'}))
        services["branches"].create(BranchOfficeCreate(**{'name': 'Branches Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 37, 'secondary_value': 1, 'target_value': 47, 'priority': 5, 'notes': 'Secondary baseline record for Branches.'}))
        inserted += 2
    if services["advisors"].repo.count_items() == 0:
        services["advisors"].create(AdvisorProfileCreate(**{'name': 'Advisors Record Alpha', 'category': 'wealth', 'status': 'active', 'metric_value': 81, 'secondary_value': 8, 'target_value': 86, 'priority': 4, 'notes': 'Primary operational entry for Advisors.'}))
        services["advisors"].create(AdvisorProfileCreate(**{'name': 'Advisors Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 38, 'secondary_value': 2, 'target_value': 48, 'priority': 1, 'notes': 'Secondary baseline record for Advisors.'}))
        inserted += 2
    if services["disputes"].repo.count_items() == 0:
        services["disputes"].create(ClientDisputeCreate(**{'name': 'Disputes Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 83, 'secondary_value': 9, 'target_value': 88, 'priority': 5, 'notes': 'Primary operational entry for Disputes.'}))
        services["disputes"].create(ClientDisputeCreate(**{'name': 'Disputes Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 39, 'secondary_value': 3, 'target_value': 49, 'priority': 2, 'notes': 'Secondary baseline record for Disputes.'}))
        inserted += 2
    if services["audits"].repo.count_items() == 0:
        services["audits"].create(FinAuditLogCreate(**{'name': 'Audit Logs Record Alpha', 'category': 'compliance', 'status': 'active', 'metric_value': 85, 'secondary_value': 3, 'target_value': 90, 'priority': 1, 'notes': 'Primary operational entry for Audit Logs.'}))
        services["audits"].create(FinAuditLogCreate(**{'name': 'Audit Logs Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 40, 'secondary_value': 4, 'target_value': 50, 'priority': 3, 'notes': 'Secondary baseline record for Audit Logs.'}))
        inserted += 2
    if services["webhooks"].repo.count_items() == 0:
        services["webhooks"].create(BankWebhookCreate(**{'name': 'Webhooks Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 87, 'secondary_value': 4, 'target_value': 92, 'priority': 2, 'notes': 'Primary operational entry for Webhooks.'}))
        services["webhooks"].create(BankWebhookCreate(**{'name': 'Webhooks Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 41, 'secondary_value': 1, 'target_value': 51, 'priority': 4, 'notes': 'Secondary baseline record for Webhooks.'}))
        inserted += 2
    if services["notices"].repo.count_items() == 0:
        services["notices"].create(BankNoticeCreate(**{'name': 'Notices Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 89, 'secondary_value': 5, 'target_value': 94, 'priority': 3, 'notes': 'Primary operational entry for Notices.'}))
        services["notices"].create(BankNoticeCreate(**{'name': 'Notices Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 42, 'secondary_value': 2, 'target_value': 52, 'priority': 5, 'notes': 'Secondary baseline record for Notices.'}))
        inserted += 2
    if services["reports"].repo.count_items() == 0:
        services["reports"].create(FinReportCreate(**{'name': 'Reports Record Alpha', 'category': 'analytics', 'status': 'active', 'metric_value': 91, 'secondary_value': 6, 'target_value': 96, 'priority': 4, 'notes': 'Primary operational entry for Reports.'}))
        services["reports"].create(FinReportCreate(**{'name': 'Reports Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 43, 'secondary_value': 3, 'target_value': 53, 'priority': 1, 'notes': 'Secondary baseline record for Reports.'}))
        inserted += 2
    if services["settings"].repo.count_items() == 0:
        services["settings"].create(LedgerSettingCreate(**{'name': 'Bank Config Record Alpha', 'category': 'platform', 'status': 'active', 'metric_value': 93, 'secondary_value': 7, 'target_value': 98, 'priority': 5, 'notes': 'Primary operational entry for Bank Config.'}))
        services["settings"].create(LedgerSettingCreate(**{'name': 'Bank Config Record Beta', 'category': 'operations', 'status': 'planned', 'metric_value': 44, 'secondary_value': 4, 'target_value': 54, 'priority': 2, 'notes': 'Secondary baseline record for Bank Config.'}))
        inserted += 2
    return inserted

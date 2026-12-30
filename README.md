# Enterprise Platforms Suite

A collection of **10 completed local-first FastAPI enterprise platforms**, each built with a unified 8-layer architecture, 40 domain modules, SQLite (WAL mode), Pydantic v2, statistical analytics, CSV/JSON/Markdown exporters, an in-process event bus, CLI tools, Docker support, CI workflows, an interactive web portal, and automated pytest suites.

## Platforms

| Platform | Domain |
|---|---|
| [`NexusOS_Enterprise_Platform`](NexusOS_Enterprise_Platform/) | Unified enterprise operations & productivity OS |
| [`02_MediCore_Hospital_Platform`](02_MediCore_Hospital_Platform/) | Hospital & healthcare operations |
| [`03_EduSphere_LMS_Platform`](03_EduSphere_LMS_Platform/) | Learning Management System (LMS) |
| [`04_FinLedger_Banking_Platform`](04_FinLedger_Banking_Platform/) | Banking, ledger & AML compliance |
| [`05_ShopGrid_Commerce_Platform`](05_ShopGrid_Commerce_Platform/) | E-commerce & catalog operations |
| [`06_LogiTrack_SupplyChain_Platform`](06_LogiTrack_SupplyChain_Platform/) | Supply chain & logistics |
| [`07_SecOps_CyberDefense_Platform`](07_SecOps_CyberDefense_Platform/) | Cybersecurity & SecOps |
| [`08_CloudPulse_DevOps_Platform`](08_CloudPulse_DevOps_Platform/) | DevOps & cloud operations |
| [`09_TalentHub_HRMS_Platform`](09_TalentHub_HRMS_Platform/) | Human Resources Management (HRMS) |
| [`10_SmartCity_IoT_Platform`](10_SmartCity_IoT_Platform/) | Smart city & IoT telemetry |

## Quick Start

Create a virtual environment once at the repo root and install dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r NexusOS_Enterprise_Platform/requirements.txt
```

Then run any platform (for example `NexusOS_Enterprise_Platform`):

```bash
cd NexusOS_Enterprise_Platform
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Or on Windows, double-click `start.bat` inside any platform directory.

Open:
- Web Portal: `http://127.0.0.1:8000`
- Swagger API Docs: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

## Running Tests

From inside a platform directory (with `PYTHONPATH` set to that directory):

```bash
# PowerShell:
$env:PYTHONPATH = (Get-Location).Path
python -m pytest -q

# bash:
PYTHONPATH="$(pwd)" python -m pytest -q
```

## Docker (Optional)

Each platform includes a `Dockerfile` and `docker-compose.yml`:

```bash
cd <Platform_Folder>
docker compose up --build
```

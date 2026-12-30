# Architecture — LogiTrack SupplyChain Platform

## 8-Layer Clean Architecture
1. **`app/core/`**: Configuration, typed exceptions, thread-safe SQLite WAL manager, event bus, security, pagination, statistical math, logging.
2. **`app/domain/`**: Pure dataclasses (`models/`), abstract repository ports (`repositories/`), and typed domain events (`events/`).
3. **`app/application/`**: Pydantic v2 DTO schemas (`schemas/`), business validators (`validators/`), use-case services (`services/`), and module registry (`registry.py`).
4. **`app/infrastructure/`**: Concrete SQLite repositories with indexes (`repositories/`) and CSV/JSON/Markdown exporters (`exporters/`).
5. **`app/presentation/`**: FastAPI REST routers (`routers/`) and unified dark-mode interactive portal (`dashboard.py`).
6. **`app/analytics/`**: Per-module KPI, distribution, top-performer, and z-score outlier engines (`metrics/`).
7. **`app/integrations/`**: Free-tier AI API config, signed webhook payloads, and iCalendar (`.ics`) exporter.
8. **`app/cli/`**: Command-line administration tool (`stats`, `seed`).

## Data Flow
`Browser / Client -> Presentation (FastAPI) -> Application (Service + Validator) -> Domain (Entity + Port) -> Infrastructure (SQLite / Exporters) -> EventBus -> Analytics`

"""CLI helper to seed demo data, print platform stats, or export snapshots."""
from __future__ import annotations

import argparse
import json

from app.core.config import settings
from app.main import build_container


def cmd_stats() -> None:
    container = build_container(settings.db_path)
    summary = {key: svc.summarize()["total_items"] for key, svc in container.services.items()}
    print(json.dumps({"total_modules": len(summary), "counts": summary}, indent=2))


def cmd_seed() -> None:
    container = build_container(settings.db_path)
    from app.application.registry import seed_demo_data
    inserted = seed_demo_data(container.services)
    print(f"Seeded {inserted} sample records across {len(container.services)} modules.")


def main() -> None:
    parser = argparse.ArgumentParser(description="NexusOS CLI Manager")
    parser.add_argument("command", choices=["stats", "seed"])
    args = parser.parse_args()
    if args.command == "stats":
        cmd_stats()
    elif args.command == "seed":
        cmd_seed()


if __name__ == "__main__":
    main()

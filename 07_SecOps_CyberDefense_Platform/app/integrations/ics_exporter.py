"""iCalendar (.ics) generator for schedule and deadline items."""
from __future__ import annotations


def build_ics_event(uid: str, summary: str, dtstart: str, dtend: str, description: str = "") -> str:
    return "\n".join([
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//NexusOS//Enterprise Platform//EN",
        "BEGIN:VEVENT",
        f"UID:{uid}@nexusos.local",
        f"SUMMARY:{summary}",
        f"DTSTART:{dtstart}",
        f"DTEND:{dtend}",
        f"DESCRIPTION:{description}",
        "END:VEVENT",
        "END:VCALENDAR",
        "",
    ])

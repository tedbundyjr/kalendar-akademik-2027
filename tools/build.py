#!/usr/bin/env python3
"""Build the Kalendar Akademik 2027 iCalendar files (Kumpulan A and B).

Usage:
    python3 tools/build.py           # write calendars/*.ics
    python3 tools/build.py --check   # verify committed files are up to date

Data source of truth: data/events-2027.json
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "events-2027.json"
OUT_DIR = ROOT / "calendars"

# Fixed DTSTAMP keeps builds reproducible (same bytes on every run).
DTSTAMP = "20261222T000000Z"
PRODID = "-//OpenCode//Kalendar Akademik 2027 KPM//MS"
UID_DOMAIN = "kalendar-akademik-2027.my"
CALDESC_SUFFIX = (
    "Sumber: Surat Siaran Kementerian Pendidikan Bil. 1 Tahun 2026 "
    "(Kalendar Akademik Tahun 2027) & Surat Pekeliling Akauntan Negara "
    "Malaysia Bil. 5 Tahun 2026 (Tarikh dan Peraturan Pembayaran Emolumen Tahun 2027)."
)


def esc(text: str) -> str:
    """Escape an iCalendar TEXT value (RFC 5545 §3.3.11)."""
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\n")
        .replace("\n", "\\n")
    )


def fold(line: str) -> str:
    """Fold a content line to at most 75 octets per physical line."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    out: list[str] = []
    pos = 0
    first = True
    while pos < len(raw):
        max_octets = 75 if first else 74  # continuation line has 1 leading space
        end = min(len(raw), pos + max_octets)
        if end < len(raw):
            # never split a UTF-8 multi-byte character
            while end > pos and (raw[end] & 0xC0) == 0x80:
                end -= 1
        out.append(("" if first else " ") + raw[pos:end].decode("utf-8"))
        pos = end
        first = False
    return "\r\n".join(out)


def _parse_date(value: str) -> date:
    return date.fromisoformat(value)


def render_event(ev: dict, group: str) -> list[str]:
    start = _parse_date(ev["start"])
    end_inclusive = _parse_date(ev["end"])
    if end_inclusive < start:
        raise ValueError(f"{ev['id']}: end < start")

    summary = ev["summary"].format(group=group)
    description = ev["description"].format(group=group)
    props = [
        "BEGIN:VEVENT",
        f"UID:{ev['id']}-{group.lower()}@{UID_DOMAIN}",
        f"DTSTAMP:{DTSTAMP}",
        f"DTSTART;VALUE=DATE:{start.strftime('%Y%m%d')}",
        f"DTEND;VALUE=DATE:{(end_inclusive + timedelta(days=1)).strftime('%Y%m%d')}",
        f"SUMMARY:{esc(summary)}",
        f"DESCRIPTION:{esc(description)}",
        f"CATEGORIES:{esc(ev['category'])}",
    ]
    if ev["category"] in ("Pembayaran", "Sambutan"):
        props.append("TRANSP:TRANSPARENT")
    props.append("END:VEVENT")
    return props


def render_calendar(data: dict, group: str) -> bytes:
    group_data = data["groups"][group]
    calname = f"Kalendar Akademik 2027 — {group_data['label']}"
    caldesc = (
        f"Kalendar Akademik Tahun 2027 Malaysia (KPM) — {group_data['label']}. "
        + CALDESC_SUFFIX
    )

    events = [
        ev
        for ev in data["events"]
        if ev["scope"] in (group, "both")
    ]
    events.sort(key=lambda ev: (ev["start"], ev["end"], ev["category"], ev["id"]))

    lines: list[str] = []
    lines += [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{esc(calname)}",
        f"X-WR-CALDESC:{esc(caldesc)}",
        "X-WR-TIMEZONE:Asia/Kuala_Lumpur",
        "REFRESH-INTERVAL;VALUE=DURATION:P1W",
        "X-PUBLISHED-TTL:P1W",
        "BEGIN:VTIMEZONE",
        "TZID:Asia/Kuala_Lumpur",
        "BEGIN:STANDARD",
        "DTSTART:19700101T000000",
        "TZOFFSETFROM:+0800",
        "TZOFFSETTO:+0800",
        "TZNAME:MYT",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]
    for ev in events:
        lines.extend(render_event(ev, group))
    lines.append("END:VCALENDAR")

    return ("\r\n".join(fold(line) for line in lines) + "\r\n").encode("utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="do not write; exit non-zero if committed calendars differ",
    )
    args = parser.parse_args(argv)

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(exist_ok=True)

    stale = False
    for group in ("A", "B"):
        target = OUT_DIR / data["groups"][group]["calendar"]
        content = render_calendar(data, group)
        if args.check:
            existing = target.read_bytes() if target.exists() else None
            if existing != content:
                print(f"STALE: {target.relative_to(ROOT)}", file=sys.stderr)
                stale = True
            else:
                n = content.count(b"BEGIN:VEVENT")
                print(f"ok: {target.name} ({n} events, up to date)")
        else:
            target.write_bytes(content)
            n = content.count(b"BEGIN:VEVENT")
            print(f"wrote {target.relative_to(ROOT)} ({n} events, {len(content)} bytes)")
    return 1 if stale else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate the generated Kalendar Akademik 2027 iCalendar files.

Checks RFC 5545 structure (all-day events, CRLF, folding), group isolation,
data-to-calendar equality, and parses with the `icalendar` library when available.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "events-2027.json"
OUT_DIR = ROOT / "calendars"

ALLOWED_CATEGORIES = {
    "Sesi Persekolahan",
    "Cuti Penggal",
    "Cuti Tambahan KPM",
    "Cuti Perayaan",
    "Cuti Umum",
    "Sambutan",
    "Pembayaran",
}
REQUIRED_PROPS = {
    "UID",
    "DTSTAMP",
    "DTSTART;VALUE=DATE",
    "DTEND;VALUE=DATE",
    "SUMMARY",
    "DESCRIPTION",
    "CATEGORIES",
}


def unescape(text: str) -> str:
    """Unescape an iCalendar TEXT value."""
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            i += 1
            if i >= len(text):
                raise ValueError(f"dangling backslash in {text!r}")
            nxt = text[i]
            out.append("\n" if nxt in ("n", "N") else nxt)
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def parse_components(lines: list[str]) -> dict:
    stack = [{"name": "ROOT", "props": [], "components": []}]
    for line in lines:
        if line.startswith("BEGIN:"):
            comp = {"name": line[6:], "props": [], "components": []}
            stack[-1]["components"].append(comp)
            stack.append(comp)
        elif line.startswith("END:"):
            if len(stack) == 1:
                raise AssertionError(f"unexpected {line}")
            opened = stack.pop()
            if opened["name"] != line[4:]:
                raise AssertionError(f"mismatched END:{line[4:]} for BEGIN:{opened['name']}")
        else:
            name_params, sep, value = line.partition(":")
            if not sep:
                raise AssertionError(f"malformed content line: {line!r}")
            stack[-1]["props"].append((name_params, value))
    if len(stack) != 1:
        raise AssertionError("unclosed component")
    return stack[0]


def validate_file(path: Path, data: dict, group: str) -> None:
    raw = path.read_bytes()
    if not raw.startswith(b"BEGIN:VCALENDAR\r\n"):
        raise AssertionError(f"{path.name}: must start with BEGIN:VCALENDAR CRLF")
    if not raw.endswith(b"END:VCALENDAR\r\n"):
        raise AssertionError(f"{path.name}: must end with END:VCALENDAR CRLF")
    if b"\n" in raw.replace(b"\r\n", b""):
        raise AssertionError(f"{path.name}: lone LF found (CRLF required)")
    if b"\r" in raw.replace(b"\r\n", b""):
        raise AssertionError(f"{path.name}: lone CR found")

    physical = raw.split(b"\r\n")[:-1]
    for n, line in enumerate(physical, 1):
        if len(line) > 75:
            raise AssertionError(f"{path.name}:{n}: line > 75 octets ({len(line)})")
        if len(line) == 0:
            raise AssertionError(f"{path.name}:{n}: blank line")
    text_lines = [b.decode("utf-8") for b in physical]

    # Unfold RFC 5545 folded lines.
    lines: list[str] = []
    for line in text_lines:
        if line[0] in (" ", "\t"):
            if not lines:
                raise AssertionError(f"{path.name}: continuation line without parent")
            lines[-1] += line[1:]
        else:
            lines.append(line)

    root = parse_components(lines)
    if len(root["components"]) != 1 or root["components"][0]["name"] != "VCALENDAR":
        raise AssertionError(f"{path.name}: expected a single VCALENDAR component")
    calendar = root["components"][0]
    cal_props = {name: value for name, value in calendar["props"]}
    for key, expected in {
        "VERSION": "2.0",
        "CALSCALE": "GREGORIAN",
        "METHOD": "PUBLISH",
        "X-WR-TIMEZONE": "Asia/Kuala_Lumpur",
    }.items():
        if cal_props.get(key) != expected:
            raise AssertionError(f"{path.name}: {key} = {cal_props.get(key)!r}, expected {expected!r}")
    for key in ("PRODID", "X-WR-CALNAME", "X-WR-CALDESC"):
        if not cal_props.get(key):
            raise AssertionError(f"{path.name}: missing {key}")
    calname = unescape(cal_props["X-WR-CALNAME"])
    if not calname.startswith("Kalendar Akademik 2027 — "):
        raise AssertionError(f"{path.name}: unexpected X-WR-CALNAME {calname!r}")

    timezones = [c for c in calendar["components"] if c["name"] == "VTIMEZONE"]
    if len(timezones) != 1:
        raise AssertionError(f"{path.name}: expected 1 VTIMEZONE, got {len(timezones)}")
    tz_props = {n: v for n, v in timezones[0]["props"]}
    if tz_props.get("TZID") != "Asia/Kuala_Lumpur":
        raise AssertionError(f"{path.name}: unexpected TZID")

    events = [c for c in calendar["components"] if c["name"] == "VEVENT"]
    if not events:
        raise AssertionError(f"{path.name}: no VEVENTs")

    rendered = []
    seen_uids = set()
    cats = Counter()
    for ev in events:
        # each property appears exactly once on our events
        names = [name for name, _ in ev["props"]]
        if len(names) != len(set(names)):
            raise AssertionError(f"{path.name}: duplicate property in VEVENT")
        prop_map = {name: value for name, value in ev["props"]}
        missing = REQUIRED_PROPS - set(prop_map)
        if missing:
            raise AssertionError(f"{path.name}: VEVENT missing {sorted(missing)}")
        uid = prop_map["UID"]
        if uid in seen_uids:
            raise AssertionError(f"{path.name}: duplicate UID {uid}")
        seen_uids.add(uid)
        if not uid.endswith(f"-{group.lower()}@kalendar-akademik-2027.my"):
            raise AssertionError(f"{path.name}: UID does not belong to group {group}: {uid}")
        if not (len(prop_map["DTSTAMP"]) == 16 and prop_map["DTSTAMP"].endswith("Z")):
            raise AssertionError(f"{path.name}: bad DTSTAMP {prop_map['DTSTAMP']!r}")

        def parse_dt(name: str) -> date:
            value = prop_map[name]
            if len(value) != 8 or not value.isdigit():
                raise AssertionError(f"{path.name}: bad {name} {value!r}")
            return date(int(value[:4]), int(value[4:6]), int(value[6:]))

        start = parse_dt("DTSTART;VALUE=DATE")
        end_excl = parse_dt("DTEND;VALUE=DATE")
        if not (date(2027, 1, 1) <= start < end_excl <= date(2028, 1, 1)):
            raise AssertionError(f"{path.name}: event date out of range: {uid} {start}..{end_excl}")
        cat = unescape(prop_map["CATEGORIES"])
        if cat not in ALLOWED_CATEGORIES:
            raise AssertionError(f"{path.name}: unexpected category {cat!r}")
        cats[cat] += 1
        rendered.append(
            (
                start.isoformat(),
                end_excl.isoformat(),
                unescape(prop_map["SUMMARY"]),
                unescape(prop_map["DESCRIPTION"]),
                cat,
                uid,
            )
        )

    expected = []
    for ev in data["events"]:
        if ev["scope"] not in (group, "both"):
            continue
        end_excl = date.fromisoformat(ev["end"]) + timedelta(days=1)
        expected.append(
            (
                ev["start"],
                end_excl.isoformat(),
                ev["summary"].format(group=group),
                ev["description"].format(group=group),
                ev["category"],
                f"{ev['id']}-{group.lower()}@kalendar-akademik-2027.my",
            )
        )
    if sorted(rendered) != sorted(expected):
        missing = set(expected) - set(rendered)
        extra = set(rendered) - set(expected)
        raise AssertionError(
            f"{path.name}: calendar does not match data/events-2027.json "
            f"(missing={len(missing)}, extra={len(extra)})"
        )

    # Optional real-parser check.
    parser_note = "icalendar parser not installed (skipped)"
    try:
        from icalendar import Calendar  # type: ignore
    except ImportError:
        pass
    else:
        cal = Calendar.from_ical(raw)
        parsed = [c for c in cal.walk() if c.name == "VEVENT"]
        if len(parsed) != len(events):
            raise AssertionError(f"{path.name}: icalendar parsed {len(parsed)} != {len(events)}")
        parser_note = "icalendar parser ok"

    print(
        f"OK {path.name}: {len(events)} events | "
        + ", ".join(f"{k}={v}" for k, v in sorted(cats.items()))
        + f" | {parser_note}"
    )


def main() -> int:
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    for group in ("A", "B"):
        path = OUT_DIR / data["groups"][group]["calendar"]
        if not path.exists():
            raise AssertionError(f"missing calendar: {path}")
        validate_file(path, data, group)
    print("All calendar validations passed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)

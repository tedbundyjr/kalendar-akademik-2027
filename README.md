# Kalendar Akademik 2027 — Malaysia (KPM)

Downloadable all-day iCalendar (`.ics`) files for the Malaysian school academic calendar 2027 (Kementerian Pendidikan Malaysia), split by school group.

**Release:** [v1.0.1](https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v1.0.1) — stable patch release. See [CHANGELOG.md](CHANGELOG.md) and [docs/releases/v1.0.1.md](docs/releases/v1.0.1.md).

## Legal notice

Unofficial community compilation — not affiliated with or endorsed by Kementerian Pendidikan Malaysia or any government body. Dates are compiled from public KPM/SPANM circulars and may change; the official circulars and your school's notices prevail. See [NOTICE.md](NOTICE.md) for sources, attribution, accuracy, licence and privacy details.

## Calendars

| File | Group | States / territories | Events |
|---|---|---|---:|
| [Kalendar-Akademik-2027-Kumpulan-A.ics](calendars/Kalendar-Akademik-2027-Kumpulan-A.ics) | Kumpulan A | Kedah, Kelantan, Terengganu | 57 |
| [Kalendar-Akademik-2027-Kumpulan-B.ics](calendars/Kalendar-Akademik-2027-Kumpulan-B.ics) | Kumpulan B | Johor, Melaka, Negeri Sembilan, Pahang, Perak, Perlis, Pulau Pinang, Sabah, Sarawak, Selangor, W.P. Kuala Lumpur, W.P. Labuan, W.P. Putrajaya | 71 |

Both groups begin the 2027 school session on **4 January 2027 (Isnin)**.

Choose the file for your school's kumpulan. Each file is self-contained: term breaks, school holiday allocations, public holidays, observances, and monthly salary/pension payment dates.

## Preview

![Kalendar Akademik 2027 — Kumpulan B preview](docs/preview-kumpulan-b.png)

<details>
<summary>Kumpulan A preview (57 events)</summary>

![Kalendar Akademik 2027 — Kumpulan A preview](docs/preview-kumpulan-a.png)

</details>

Interactive preview: [tedbundyjr.github.io/kalendar-akademik-2027](https://tedbundyjr.github.io/kalendar-akademik-2027/preview.html) — opens on **Kumpulan B** by default, remembers your Kumpulan selection in the browser, and shows event details when you hover or tap any coloured day. The standalone page is [`docs/preview.html`](docs/preview.html).

## What's inside

Events are all-day entries with an `Asia/Kuala_Lumpur` calendar timezone and a Malay `CATEGORIES` value:

| Category | Meaning | Kumpulan A | Kumpulan B |
|---|---|---:|---:|
| `Sesi Persekolahan` | School session start | 1 | 1 |
| `Cuti Penggal` | Term breaks, mid-year break, year-end break | 4 | 4 |
| `Cuti Tambahan KPM` | Extra KPM school leave (CNY, Aidilfitri, Deepavali/Sarawak) | 3 | 3 |
| `Cuti Perayaan` | Deepavali school holidays | 1 | 2 |
| `Cuti Umum` | National and state public holidays | 21 | 34 |
| `Sambutan` | Observances (Hari Ibu, Hari Guru, Hari Bapa) | 3 | 3 |
| `Pembayaran` | Monthly salary and pension payment dates | 24 | 24 |
| **Total** | | **57** | **71** |

Multi-day periods are one event each; an event count is not a day count.

### Key dates

| Item | Kumpulan A | Kumpulan B |
|---|---|---|
| Sesi Persekolahan 2027 bermula | 4 Januari 2027 (Isnin) | 4 Januari 2027 (Isnin) |
| Cuti Penggal 1 (9 hari) | 5–13 Mac 2027 | 6–14 Mac 2027 |
| Cuti Tahun Baru Cina | 6–7 Feb (umum); 9–11 Feb Cuti Tambahan KPM; 8 Feb Kelantan & Terengganu sahaja | 6–7 Feb (umum); 5 Feb + 9–12 Feb Cuti Tambahan KPM |
| Hari Raya Aidilfitri | 10–11 Mac; Cuti Tambahan KPM 14 Mac | 10–11 Mac |
| Cuti Pertengahan Tahun (16 hari) | 21 Mei – 5 Jun 2027 | 22 Mei – 6 Jun 2027 |
| Cuti Penggal 2 (9 hari) | 27 Ogos – 4 Sep 2027 | 28 Ogos – 5 Sep 2027 |
| Deepavali | 28 Okt (umum); cuti sekolah 27 Okt | 28 Okt (umum, kecuali Sarawak); cuti sekolah 27 & 29 Okt; Sarawak 28 Okt sahaja |
| Cuti Akhir Persekolahan | 3–31 Dis 2027 (29 hari) | 4–31 Dis 2027 (28 hari) |

### State public holidays

State public holidays are included with the state name in the event title and are placed in the calendar for the group that contains that state:

- **Kumpulan A** — Terengganu (4 Mac, 26 Apr), Kedah (20 Jun), Kelantan (29–30 Sep).
- **Kumpulan B** — the 17 state/territory holidays for Negeri Sembilan, W.P. Kuala Lumpur/Labuan/Putrajaya, Johor, Sabah, Perlis, Pahang, Pesta Keamatan (Sabah & Labuan), Hari Gawai (Sarawak), Pulau Pinang, Sarawak, Melaka, Perak and Selangor.

Because Kumpulan B covers 10 states and 3 Federal Territories, its file includes state holidays for all of them. Filter to your own state after import if you prefer a single calendar.

## Add to your calendar

Pick the file for your school group:

| Your school | File | Events |
|---|---|---:|
| **Kumpulan A** — Kedah, Kelantan, Terengganu | [Kalendar-Akademik-2027-Kumpulan-A.ics](calendars/Kalendar-Akademik-2027-Kumpulan-A.ics) | 57 |
| **Kumpulan B** — all other states and W.P. | [Kalendar-Akademik-2027-Kumpulan-B.ics](calendars/Kalendar-Akademik-2027-Kumpulan-B.ics) | 71 |

Import into its own calendar (for example **"Kalendar Akademik 2027 — Kumpulan A"**) so you can show, hide or delete it as one calendar.

### macOS Calendar app

1. **Download the `.ics`** — click the file link above, then **Download raw file** (or get it from the [v1.0.1 release](https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v1.0.1)). It saves in `Downloads`.
2. **Create a dedicated calendar** (recommended): open **Calendar** → `File → New Calendar` → name it `Kalendar Akademik 2027 — Kumpulan A` (or B) and pick a colour.
3. **Import** — double-click the `.ics` in Finder (or in Calendar: `File → Import…`), select the new calendar under **Add to Calendar**, then click **Import**.
4. **Confirm** — the dialog reports 57 events (Kumpulan A) or 71 events (Kumpulan B). Click **OK**.
5. **Check 2027** — go to January 2027: **Sesi Persekolahan 2027 Bermula** appears on **4 January 2027**.
6. **Hide/remove** — tick or untick the calendar in the Calendar sidebar; right-click → **Delete** removes the imported events. An iCloud calendar syncs to iPhone/iPad automatically.

### Google Calendar

Import on a computer browser (the phone app cannot import `.ics` files).

1. **Download the `.ics`** for your kumpulan (link above or [v1.0.1 release asset](https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v1.0.1)).
2. **Create a dedicated calendar** — open [calendar.google.com](https://calendar.google.com), click **+** beside **Other calendars** → **Create new calendar**, name it `Kalendar Akademik 2027 — Kumpulan A` (or B), set time zone to `Kuala Lumpur (GMT+08:00)`, click **Create calendar**.
3. **Open import** — gear ⚙ → **Settings** → **Import & export**.
4. **Import** — under *Import* click **Select file from your computer**, choose the `.ics`, set **Add to calendar** to your new calendar, click **Import**.
5. **Verify** — Google reports 57 (Kumpulan A) or 71 (Kumpulan B) imported events; tick the calendar under **My calendars** to show it.
6. **Replace/remove** — re-importing the same file creates duplicates; delete the dedicated calendar (`Settings → My calendars → ⋮ → Remove calendar`) and import again if needed.

Full steps for iPhone/iPad, Outlook, and troubleshooting: [docs/IMPORT.md](docs/IMPORT.md).

All dates are all-day events; no alarms or reminders are attached.

## Repository layout

```text
.
├── README.md
├── CHANGELOG.md
├── LICENSE
├── NOTICE.md                     # legal notice: unofficial, sources, accuracy, privacy
├── calendars/
│   ├── Kalendar-Akademik-2027-Kumpulan-A.ics
│   └── Kalendar-Akademik-2027-Kumpulan-B.ics
├── data/
│   └── events-2027.json          # source of truth for every event
├── docs/
│   ├── SOURCE.md                 # provenance and extraction decisions
│   ├── IMPORT.md                 # macOS Calendar / Google Calendar import guide
│   ├── preview.html              # interactive year preview (standalone)
│   ├── index.html                # GitHub Pages redirect to preview.html
│   ├── preview-kumpulan-a.png    # README preview image — Kumpulan A
│   ├── preview-kumpulan-b.png    # README preview image — Kumpulan B
│   ├── RELEASE_PLAN.md           # v0.9 release checklist (historical)
│   └── releases/
│       ├── v0.9.md               # v0.9 release notes
│       ├── v1.0.md               # v1.0 release notes
│       └── v1.0.1.md             # v1.0.1 release notes
├── tools/
│   ├── build.py                  # deterministic ICS builder
│   └── validate.py               # RFC 5545 + data consistency checks
├── .github/workflows/
│   ├── ci.yml                    # build check + validation on push/PR
│   └── release.yml               # tag-triggered GitHub Release with .ics assets
└── Makefile
```

## Development

Requires Python 3.10+ (no runtime dependencies; `icalendar` adds an optional real-parser check).

```bash
make check                               # rebuild check + validator
python3 tools/build.py                   # write calendars/*.ics from data/events-2027.json
python3 tools/build.py --check           # fail if committed calendars are stale
python3 tools/validate.py                # RFC 5545 structure and data equality
uv run --with icalendar python3 tools/validate.py   # same check with icalendar parser
```

Edit `data/events-2027.json`, not the `.ics` files directly, then run `make build` and `make check`. Builds are deterministic (fixed `DTSTAMP`). CI runs both checks with the `icalendar` parser installed.

## Source, caveats and licence

Compiled from the 12-page **Kalendar Akademik 2027** PDF (`KALENDAR AKADEMIK 2027 - CIKGU SHARE.pdf`), based on:

- Surat Siaran Kementerian Pendidikan Bil. 1 Tahun 2026 — *Kalendar Akademik Tahun 2027 Bagi Sekolah Kerajaan dan Sekolah Bantuan Kerajaan Kementerian Pendidikan*
- Surat Pekeliling Akauntan Negara Malaysia (SPANM) Bil. 5 Tahun 2026 — *Tarikh dan Peraturan Pembayaran Emolumen Tahun 2027*

See [docs/SOURCE.md](docs/SOURCE.md) for provenance, group definitions and extraction notes, and [NOTICE.md](NOTICE.md) for the full legal notice.

- Not affiliated with or endorsed by Kementerian Pendidikan Malaysia. In case of any discrepancy, the official circular and your school prevail.
- Dates are factual government calendar data; the build scripts, documentation and compilation are [MIT licensed](LICENSE).

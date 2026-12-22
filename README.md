# Kalendar Akademik 2027 — Malaysia (KPM)

Downloadable all-day iCalendar (`.ics`) files for the Malaysian school academic calendar 2027 (Kementerian Pendidikan Malaysia), split by school group.

**Release:** [v0.9](https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v0.9) — first public preview. See [CHANGELOG.md](CHANGELOG.md) and [docs/RELEASE_PLAN.md](docs/RELEASE_PLAN.md).

## Calendars

| File | Group | States / territories | Events |
|---|---|---|---:|
| [Kalendar-Akademik-2027-Kumpulan-A.ics](calendars/Kalendar-Akademik-2027-Kumpulan-A.ics) | Kumpulan A | Kedah, Kelantan, Terengganu | 57 |
| [Kalendar-Akademik-2027-Kumpulan-B.ics](calendars/Kalendar-Akademik-2027-Kumpulan-B.ics) | Kumpulan B | Johor, Melaka, Negeri Sembilan, Pahang, Perak, Perlis, Pulau Pinang, Sabah, Sarawak, Selangor, W.P. Kuala Lumpur, W.P. Labuan, W.P. Putrajaya | 71 |

Both groups begin the 2027 school session on **4 January 2027 (Isnin)**.

Choose the file for your school's kumpulan. Each file is self-contained: term breaks, school holiday allocations, public holidays, observances, and monthly salary/pension payment dates.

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

## How to import

Each file opens as a separate calendar; importing it into its own calendar (for example **"Kalendar Akademik 2027 — Kumpulan A"**) keeps it easy to show or hide.

- **macOS Calendar**: `File → Import…` (or double-click the `.ics`), then choose a new calendar.
- **iPhone / iPad**: save the `.ics` to Files, tap it, then choose **Add All**.
- **Google Calendar**: Settings → *Import & export* → *Import*; create a dedicated calendar first if possible.
- **Outlook**: Add calendar → *Import from file*.

All dates are all-day events; no alarms or reminders are attached.

## Repository layout

```text
.
├── README.md
├── CHANGELOG.md
├── LICENSE
├── calendars/
│   ├── Kalendar-Akademik-2027-Kumpulan-A.ics
│   └── Kalendar-Akademik-2027-Kumpulan-B.ics
├── data/
│   └── events-2027.json          # source of truth for every event
├── docs/
│   ├── SOURCE.md                 # provenance and extraction decisions
│   ├── RELEASE_PLAN.md           # v0.9 release checklist and commands
│   └── releases/v0.9.md          # GitHub Release notes draft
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

See [docs/SOURCE.md](docs/SOURCE.md) for provenance, group definitions and extraction notes.

- Not affiliated with or endorsed by Kementerian Pendidikan Malaysia. In case of any discrepancy, the official circular and your school prevail.
- Dates are factual government calendar data; the build scripts, documentation and compilation are [MIT licensed](LICENSE).

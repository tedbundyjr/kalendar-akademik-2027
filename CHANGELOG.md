# Changelog

All notable changes to this project are documented in this file. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [v1.0.1] — 2026-12-22

Patch release: calendar files are unchanged and byte-identical to v1.0; adds the legal notice, preview default/remembering and documentation updates.

### Added

- `NOTICE.md` — legal notice covering unofficial status, sources/attribution, accuracy disclaimer, copyright and licence scope, privacy, and corrections/takedown requests
- `docs/releases/v1.0.1.md` — v1.0.1 release notes

### Changed

- README gained a "Legal notice" section near the top linking to `NOTICE.md`
- Interactive preview footer now carries an unofficial/no-endorsement disclaimer and a Legal notice link; preview PNGs regenerated
- Interactive preview now defaults to **Kumpulan B** and remembers the selected kumpulan in `localStorage`
- README preview now shows Kumpulan B first (Kumpulan A under a collapsible block)
- Download and release links updated to v1.0.1

## [v1.0] — 2026-12-22

First stable release. The calendar files are unchanged from v0.9 — same 57 / 71 events and identical SHA-256 checksums — with new documentation, previews and the live GitHub Pages site.

### Added

- `docs/IMPORT.md` — step-by-step import guide for macOS Calendar, Google Calendar, iPhone/iPad and Outlook, plus troubleshooting
- `docs/preview.html` — standalone interactive preview (toggle Kumpulan A/B, hover/tap any coloured day for event details), served via GitHub Pages at <https://tedbundyjr.github.io/kalendar-akademik-2027/preview.html> (`docs/index.html` redirects to it)
- `docs/preview-kumpulan-a.png` and `docs/preview-kumpulan-b.png` — preview images embedded in README
- `docs/releases/v1.0.md` — v1.0 release notes

### Changed

- README gained a "Preview" section with the year heatmap and import guide screenshots
- README "Add to your calendar" section expanded with Google Calendar and macOS Calendar walkthroughs
- Download and release links updated to v1.0
- Repository homepage set to the live interactive preview

## [v0.9] — 2026-12-22

First public preview.

### Added

- **Kumpulan A** iCal calendar (Kedah, Kelantan, Terengganu) — 57 all-day events
- **Kumpulan B** iCal calendar (Johor, Melaka, Negeri Sembilan, Pahang, Perak, Perlis, Pulau Pinang, Sabah, Sarawak, Selangor, W.P. Kuala Lumpur, W.P. Labuan, W.P. Putrajaya) — 71 all-day events
- 83 unique source events in `data/events-2027.json` covering:
  - school session start (4 Januari 2027) and term breaks: Cuti Penggal 1, Cuti Pertengahan Tahun, Cuti Penggal 2 and Cuti Akhir Persekolahan (group-specific dates)
  - KPM additional/festival school leave (Tahun Baru Cina, Hari Raya Aidilfitri, Deepavali incl. Sarawak)
  - national and state public holidays for each group
  - observances (Hari Ibu, Hari Guru, Hari Bapa)
  - monthly salary and pension payment dates (12 each)
- Deterministic builder (`tools/build.py`) and validator (`tools/validate.py`) with RFC 5545 checks, CRLF/folding checks, data-equality checks and optional `icalendar` parser check
- GitHub Actions CI (`ci.yml`) and tag-triggered release workflow (`release.yml`)
- Documentation: README, source notes (`docs/SOURCE.md`), v0.9 release notes and release plan
- MIT licence

### Notes

- Event counts differ between groups because state public holidays are assigned only to the group that contains the state (Kumpulan B covers 10 states + 3 Federal Territories), and Kumpulan B has two Deepavali school-holiday events (27 & 29 Okt) versus one for Kumpulan A (27 Okt).
- Kumpulan B includes state holidays for all Kumpulan B states, labelled by state; filter to your own state after import if desired.
- Not affiliated with Kementerian Pendidikan Malaysia. Official circulars prevail.

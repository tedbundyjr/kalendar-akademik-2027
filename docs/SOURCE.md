# Source and extraction notes

## Provenance

The calendars are compiled from the 12-page PDF **`KALENDAR AKADEMIK 2027 - CIKGU SHARE.pdf`** (one page per month, January–December 2027; distributed as "CIKGU SHARE"). The PDF itself is not redistributed in this repository.

Every page cites the same two official references:

- **Surat Siaran Kementerian Pendidikan Bilangan 1 Tahun 2026** — *Kalendar Akademik Tahun 2027 Bagi Sekolah Kerajaan dan Sekolah Bantuan Kerajaan Kementerian Pendidikan*
- **Surat Pekeliling Akauntan Negara Malaysia (SPANM) Bil. 5 Tahun 2026** — *Tarikh dan Peraturan Pembayaran Emolumen Tahun 2027*

All dates were read from the monthly grids and the `CATATAN` sidebar, then cross-checked against the printed Gregorian dates, weekday rows and Islamic-calendar annotations on each page.

## Group definitions

| Group | States / territories |
|---|---|
| **Kumpulan A** | Kedah, Kelantan, Terengganu |
| **Kumpulan B** | Johor, Melaka, Negeri Sembilan, Pahang, Perak, Perlis, Pulau Pinang, Sabah, Sarawak, Selangor, W.P. Kuala Lumpur, W.P. Labuan, W.P. Putrajaya |

The group split follows the KPM 2027 academic calendar references. Group-specific dates (term breaks, KPM additional leave) are kept only in the matching calendar.

## How the PDF maps to events

- **Range conversions:** multi-day periods are stored as inclusive `start`–`end` dates in `data/events-2027.json`. In each `.ics` event, `DTSTART;VALUE=DATE` is the first day and `DTEND;VALUE=DATE` is the day after the last day, as required by RFC 5545. One multi-day range is one event, which is why event counts are not day counts.
- **Sesi Persekolahan:** 4 Januari 2027 (Isnin) for both groups.
- **Cuti Penggal:** Cuti Penggal 1, Cuti Pertengahan Tahun, Cuti Penggal 2 and Cuti Akhir Persekolahan, with separate Kumpulan A and B date ranges.
- **Tahun Baru Cina:**
  - Common public holiday: 6–7 Februari 2027.
  - Kumpulan A: 8 Februari 2027 (`*Kelantan & Terengganu sahaja`), 9–11 Februari 2027 — three days for Kedah, four days for Kelantan & Terengganu.
  - Kumpulan B: 5 Februari 2027 and 9–12 Februari 2027 — five days.
- **Hari Raya Aidilfitri:** 10–11 Mac 2027 (public holiday); 14 Mac 2027 is one additional KPM leave day for Kumpulan A.
- **Deepavali:**
  - Public holiday: 28 Oktober 2027 (Khamis), except Sarawak.
  - Kumpulan A: cuti perayaan 27 Oktober 2027 (Rabu).
  - Kumpulan B: cuti perayaan 27 Oktober 2027 (Rabu) and 29 Oktober 2027 (Jumaat) for all Kumpulan B states except Sarawak; Sarawak observes 28 Oktober 2027 (Khamis) only. The KPM note describes one day for Kumpulan A, two days of Cuti Peruntukan KPM for Kumpulan B, and one extra KPM leave day for Kumpulan B (Sarawak).
- **State public holidays:** assigned only to the group containing that state and labelled with the state in the event title. Kumpulan B contains 17 state/territory holiday events because it covers 10 states and 3 Federal Territories; only the events for the user's state apply.
- **Observances:** Hari Ibu (9 Mei), Hari Guru (16 Mei) and Hari Bapa (20 Jun) are included under `Sambutan`. They are observances, not public holidays.
- **Payment dates:** 12 `Bayaran Gaji Penjawat Awam` and 12 `Bayaran Pencen Bulanan Pesara` dates from the SPANM circular are included under `Pembayaran`.
- **Not events:** printed Hijri dates, decorative illustrations (e.g. Women's Day), and the reference notes are not included as events.

## National and state holiday list used

- **Shared public holidays (both groups):** 1 Jan (Tahun Baharu), 6 Jan (Israk & Mikraj), 22 Jan (Thaipusam), 6–7 Feb (Tahun Baru Cina), 24 Feb (Nuzul Al-Quran), 10–11 Mac (Hari Raya Aidilfitri), 1 Mei (Hari Pekerja), 18 Mei (Hari Raya Aidiladha), 20 Mei (Wesak Day), 6 Jun (Awal Muharam), 7 Jun (Hari Keputeraan YDP Agong), 15 Ogos (Maulidur Rasul), 31 Ogos (Hari Kebangsaan), 16 Sep (Hari Malaysia), 28 Okt (Deepavali), 25 Dis (Hari Krismas), 26 Dis (Israk & Mikraj).
- **Kumpulan A state holidays:** 4 Mac (Ulang Tahun Pertabalan Sultan Terengganu), 26 Apr (Hari Keputeraan Sultan Terengganu), 20 Jun (Hari Keputeraan Sultan Kedah), 29–30 Sep (Hari Keputeraan Sultan Kelantan).
- **Kumpulan B state holidays:** 14 Jan (Negeri Sembilan), 1 Feb (Hari Wilayah Persekutuan), 23 Mac (Johor), 30 Mac (Sabah), 17 Mei (Perlis), 22 Mei (Hari Hol Negeri Pahang), 30–31 Mei (Pesta Keamatan), 1–2 Jun (Hari Gawai), 7 Jul (Hari Warisan Dunia Georgetown, Pulau Pinang), 10 Jul (Pulau Pinang), 11 Jul (Hari Hol Almarhum Sultan Iskandar, Johor), 22 Jul (Hari Sarawak), 30 Jul (Pahang), 24 Ogos (Melaka), 9 Okt (Sarawak), 5 Nov (Perak), 11 Dis (Selangor).

## Verification

- `tools/build.py --check` confirms the committed `.ics` files match a fresh deterministic build from `data/events-2027.json`.
- `tools/validate.py` checks CRLF line endings, 75-octet folding, required properties, UID uniqueness, group isolation, category values, date bounds and exact data-to-calendar equality; it also parses with `icalendar` when that package is available.
- The generated files were cross-checked against the 12 monthly PDF pages during extraction.

## Discrepancies

The official KPM circular and the school's own notices take precedence over these files. Corrections with a cited source are welcome via an issue.

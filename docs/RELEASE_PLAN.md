# v0.9 Release Plan

_Historical: this plan documents the v0.9 preview release. For the stable release, see [docs/releases/v1.0.md](releases/v1.0.md) and [CHANGELOG.md](../CHANGELOG.md)._

**Release:** `v0.9` — first public preview of Kalendar Akademik 2027 (Kumpulan A & B)
**Planned date:** 2026-12-22
**Status:** published 2026-12-22 — repository and GitHub Release are live at <https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v0.9> (CI and Release workflows passed).

## 1. Release scope

- Repository: `tedbundyjr/kalendar-akademik-2027` (public) — <https://github.com/tedbundyjr/kalendar-akademik-2027>
- Version/tag: `v0.9` (pre-1.0; annotated tag `v0.9` created at the release commit)
- Release type: standard GitHub Release (not a draft, not a pre-release)
- Release notes: [docs/releases/v0.9.md](releases/v0.9.md)
- Assets attached to the GitHub Release:
  - `calendars/Kalendar-Akademik-2027-Kumpulan-A.ics` — 57 events, 17,487 bytes
  - `calendars/Kalendar-Akademik-2027-Kumpulan-B.ics` — 71 events, 21,618 bytes

SHA-256 (also recorded in the release notes):

```text
9732a1b9a49be38b7b69fca17c3692598da6c83e9f6ac7b272ce0e730484acf6  Kalendar-Akademik-2027-Kumpulan-A.ics
1d40717756bd3ca9b342cc4b078d0402784358e814e94db0cf04f54211b998a5  Kalendar-Akademik-2027-Kumpulan-B.ics
```

All changes for v0.9 are in [CHANGELOG.md](../CHANGELOG.md).

## 2. Readiness checklist

### Done locally (verified 2026-12-22)

- [x] Calendar data extracted from all 12 monthly pages and sidebars of the source PDF; spot-checked against high-resolution renders
- [x] Group split applied: Kumpulan A = Kedah / Kelantan / Terengganu; Kumpulan B = remaining 10 states + 3 Federal Territories
- [x] Event data stored in `data/events-2027.json` (83 unique source events)
- [x] Deterministic build: `python3 tools/build.py --check` passes for both files
- [x] Validator passes: `python3 tools/validate.py` — RFC 5545 structure (CRLF, 75-octet folding, all-day dates), required properties, unique UIDs, group isolation, category set, date bounds, exact data equality
- [x] Real-parser check passes: `uv run --with icalendar python3 tools/validate.py`
- [x] README, CHANGELOG, LICENSE (MIT), `docs/SOURCE.md`, release notes, release plan
- [x] CI workflow (`.github/workflows/ci.yml`) and tag-triggered release workflow (`.github/workflows/release.yml`)
- [x] Local `main` authored on release commit with annotated tag `v0.9`
- [x] Remote URL configured: `https://github.com/tedbundyjr/kalendar-akademik-2027.git`

### Publishing (completed 2026-12-22)

- [x] GitHub authentication confirmed via `GITHUB_PERSONAL_ACCESS_TOKEN`
- [x] Public repository created with description, topics, Issues enabled, Wiki disabled
- [x] `main` pushed; `CI` workflow passed
- [x] `v0.9` tag pushed; `Release` workflow passed
- [x] Release `v0.9` published with both `.ics` assets and release notes; marked Latest
- [x] Downloaded release assets re-hashed — SHA-256 matches §1
- [ ] Manual import smoke test in a real calendar client (see §4) — recommended follow-up

## 3. Publishing steps

### 3.1 Create the GitHub repository and push `main`

```bash
# Authenticate first if needed
gh auth login -h github.com

# Create an empty public repository, then push the existing local repo
gh repo create tedbundyjr/kalendar-akademik-2027 --public \
  --description "iCalendar (.ics) files for the Malaysian school academic calendar 2027 (KPM), split by Kumpulan A and Kumpulan B"

git push -u origin main
```

Alternative if the repository is created via the GitHub web UI or GitHub MCP first: keep the configured `origin` remote and run `git push -u origin main`.

Suggested repository settings:

| Setting | Value |
|---|---|
| Description | iCalendar (.ics) files for the Malaysian school academic calendar 2027 (KPM), split by Kumpulan A and Kumpulan B |
| Topics | `icalendar`, `calendar`, `malaysia`, `kpm`, `sekolah`, `2027`, `ics` |
| Default branch | `main` |
| Wiki | off |
| Issues | on |
| Discussions | optional |

### 3.2 Push the tag to publish

```bash
git push origin v0.9
```

Pushing the tag triggers `.github/workflows/release.yml`, which:

1. checks out the tag,
2. runs `python3 tools/build.py --check` and `python3 tools/validate.py` (with `icalendar` installed),
3. creates the GitHub Release `v0.9` with title `Kalendar Akademik 2027 — v0.9`, notes from `docs/releases/v0.9.md`, and attaches both `.ics` files.

Fallback manual publication (if Actions is unavailable):

```bash
gh release create v0.9 \
  --verify-tag \
  --title "Kalendar Akademik 2027 — v0.9" \
  --notes-file docs/releases/v0.9.md \
  calendars/Kalendar-Akademik-2027-Kumpulan-A.ics \
  calendars/Kalendar-Akademik-2027-Kumpulan-B.ics
```

## 4. Manual smoke test (before or immediately after publishing)

Import both files into a scratch calendar (macOS Calendar: `File → Import…`; iPhone: open from Files → Add All) and check:

- [ ] Calendar name parses as "Kalendar Akademik 2027 — Kumpulan A" / "… Kumpulan B"
- [ ] Kumpulan A: **Sesi Persekolahan 2027 Bermula** on 4 Jan 2027; **Cuti Penggal 1** 5–13 Mac; **Cuti Akhir** 3–31 Dis (29 days)
- [ ] Kumpulan B: **Cuti Penggal 1** 6–14 Mac; **Cuti Akhir** 4–31 Dis (28 days)
- [ ] Event totals in a calendar query/export: 57 (A) and 71 (B)
- [ ] Sample multi-day event displays first and last day correctly (DTEND is exclusive in the file)
- [ ] Categories (`Cuti Penggal`, `Cuti Umum`, etc.) map to category colours or filters
- [ ] Payment events appear monthly (e.g. 25 Jan, 21 Jan for pension)

## 5. Post-release verification

- [x] `CI` workflow passes on `main`
- [x] `Release` workflow passes for tag `v0.9`
- [x] Release page lists both `.ics` assets; re-downloaded and SHA-256 matches §1 above
- [x] Raw calendar URLs serve the committed files (CRLF preserved, 57 / 71 events):
  - `https://raw.githubusercontent.com/tedbundyjr/kalendar-akademik-2027/main/calendars/Kalendar-Akademik-2027-Kumpulan-A.ics`
  - `https://raw.githubusercontent.com/tedbundyjr/kalendar-akademik-2027/main/calendars/Kalendar-Akademik-2027-Kumpulan-B.ics`
- [x] Release is marked **Latest** on the GitHub Releases page
- [ ] Optional: open a "v0.9 feedback" issue/milestone to collect client-compatibility notes

## 6. Rollback

If a problem is found before or after publishing:

```bash
# Remove the GitHub Release (leave the tag if the commit is sound)
gh release delete v0.9 --yes

# If the tag itself must be withdrawn, delete remote + local tag and retag after fixing
git push origin --delete v0.9
git tag -d v0.9
```

To fix a content error: update `data/events-2027.json`, run `make build && make check` (or with `uv run --with icalendar python3 tools/validate.py`), commit the fix, delete and recreate the tag, then publish again with updated notes/checksums. Never rewrite published assets silently: if the release is already public, cut `v0.9.1` and note the correction in the changelog.

## 7. After v0.9 — path to v1.0

- Collect feedback from real clients (macOS Calendar, iOS, Google Calendar, Outlook) and from teachers/parents using each state.
- Consider optional per-state calendar files for Kumpulan B (state holidays only for one state) instead of the all-states combined file.
- Add a lightweight import test script if client-specific quirks appear.
- Re-verify official circular updates (KPM/SPANM) before v1.0; keep the ICS schema (`data/events-2027.json`) backward compatible.
- v1.0 criteria: validated in at least two calendar clients, no known date errors, release workflow proven, source notes current.

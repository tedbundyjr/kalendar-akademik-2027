# Add Kalendar Akademik 2027 to your calendar

Pick the calendar for your school's kumpulan, import it into a dedicated calendar so it stays easy to show, hide or remove.

| Your school | Download this file | Events |
|---|---|---:|
| **Kumpulan A** — Kedah, Kelantan, Terengganu | [Kalendar-Akademik-2027-Kumpulan-A.ics](../calendars/Kalendar-Akademik-2027-Kumpulan-A.ics) | 57 |
| **Kumpulan B** — all other states and W.P. | [Kalendar-Akademik-2027-Kumpulan-B.ics](../calendars/Kalendar-Akademik-2027-Kumpulan-B.ics) | 71 |

You can also download them from the [v1.0.1 release](https://github.com/tedbundyjr/kalendar-akademik-2027/releases/tag/v1.0.1).

> Kumpulan B contains state public holidays for every Kumpulan B state, labelled with the state in the event title (for example "(Johor)" or "(Selangor)"). Only the ones for your state apply; you can delete the rest after import if you prefer.

## macOS Calendar app

1. **Download the `.ics` file** to your Mac (click the file above, then the **Download raw file** button, or use the release page). It lands in `Downloads`.
2. **Create a dedicated calendar** (recommended):
   - Open **Calendar**.
   - `File → New Calendar → Local Calendar` (or iCloud Calendar) and name it e.g. `Kalendar Akademik 2027 — Kumpulan A`.
3. **Import the file** using either method:
   - **Finder**: double-click the `.ics` file. Calendar opens the import dialog; choose your new calendar in **Add to Calendar** and click **Import**. If Calendar is not the default handler, right-click the file → `Open With → Calendar`.
   - **Calendar app**: `File → Import…`, select the `.ics` file, choose the new calendar, then **Import**.
4. **Confirm**: the dialog reports 57 events for Kumpulan A or 71 for Kumpulan B. Click **OK**.
5. **Check 2027**: switch to Month view and go to January 2027 — you should see **Sesi Persekolahan 2027 Bermula — Kumpulan A** (or B) on **4 January 2027**. In March, Kumpulan A has Cuti Penggal 1 on 5–13 March and Kumpulan B on 6–14 March.
6. **Hide or show**: in the Calendar sidebar, tick/untick the calendar's checkbox. To remove everything later, right-click the calendar → **Delete** (this deletes the imported events only).

If the calendar is stored in iCloud, it syncs automatically to Calendar on your iPhone/iPad.

### iPhone / iPad (Apple Calendar)

1. Send or save the `.ics` to the **Files** app.
2. Tap the file → choose **Add All**.
3. If asked which calendar to use, pick a new or dedicated calendar. To make one first: Calendar app → `Calendars → Add Calendar` → name it, then repeat step 2.

## Google Calendar (web browser)

Import on a computer — the Google Calendar phone app cannot import `.ics` files.

1. **Create a dedicated calendar first** (recommended, because Google ignores the file's calendar name):
   - Open [calendar.google.com](https://calendar.google.com).
   - In the left sidebar click the **+** next to **Other calendars** → **Create new calendar**.
   - Name it e.g. `Kalendar Akademik 2027 — Kumpulan A`, set time zone to `Kuala Lumpur (GMT+08:00)`, click **Create calendar**.
2. **Open import settings**: click the gear icon ⚙ → **Settings** → **Import & export** in the left menu.
3. **Choose the file**: under **Import** click **Select file from your computer**, pick the downloaded `.ics` file, and set **Add to calendar** to the calendar you created in step 1.
4. Click **Import**. Google reports how many events were imported — 57 for Kumpulan A or 71 for Kumpulan B.
5. **Show it**: go back to the calendar view; the new calendar appears under **My calendars** in the left sidebar. Tick it, and set its colour with the three-dot menu next to it.
6. **Check 2027**: click **Today**, then search for `Sesi Persekolahan 2027 Bermula` or navigate to January 2027 — the session start appears on **4 January 2027**.

Notes for Google Calendar:

- Re-importing the same file into the same calendar adds duplicate events. To replace it, delete the dedicated calendar and import into a new one.
- Google Calendar does not preserve iCalendar `CATEGORIES` (the event category names); use the dedicated calendar colour instead.
- All events are all-day; no reminders are added. Set your own notification on the calendar if needed (`Settings → Notifications`).
- To remove later: Settings → **My calendars** → select the imported calendar → **Remove calendar** from the three-dot menu.

## Outlook (optional)

- **Outlook desktop (Windows/macOS)**: `File → Open & Export → Import an iCalendar (.ics)` (or drag the file into a calendar folder) and choose the destination calendar.
- **Outlook on the web**: `Add calendar → Import from file` (or `From file`).

## Troubleshooting

| Symptom | Fix |
|---|---|
| The `.ics` opens as plain text in a browser | You are viewing it online. Use the **Download raw file** button / release asset, then open the saved file with Calendar or import it in Google Calendar. |
| `No events` / wrong calendar after Google import | Check the **Add to calendar** destination in the Import dialog and make sure the calendar is ticked under **My calendars**. The events are in 2027. |
| Duplicate events in Google Calendar | The file was imported more than once into the same calendar. Remove the dedicated calendar (or the duplicates) and re-import once. |
| macOS says the calendar could not be imported | Make sure the file was saved completely and still ends in `.ics`; re-download from the release page and try `File → Import…`. |
| Wrong kumpulan | Use the other file: Kumpulan A is Kedah/Kelantan/Terengganu; Kumpulan B is everywhere else. |

All dates are all-day events in `Asia/Kuala_Lumpur`; no alarms are attached.

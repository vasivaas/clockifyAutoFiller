# clockifyautofiller

A command-line tool that fills a month of working hours into [Clockify](https://clockify.me):
one time entry per working day, skipping holidays and days that already have an entry.

## What it does

- Asks for the month, working days, holidays, a description and a timezone.
- Creates one entry per working day: start at **09:MM** local time (a random minute 00–59),
  duration **9 hours**.
- Takes the timezone from your Clockify profile by default, so daylight saving time is
  handled per day (e.g. `Europe/Kyiv` is UTC+3 in summer and UTC+2 in winter).
- **Never touches existing data**: a day that already has any entry (any project, including a
  running timer) is skipped, not updated.
- Retries failed requests safely, without creating duplicates (see [Retries](#retries)).

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- A Clockify API key (generate one in your Clockify profile settings)

## Installation

```bash
uv sync
```

## Usage

```bash
export CLOCKIFY_API_KEY=...   # optional: without it the key is asked for (hidden input)
uv run clockifyautofiller
```

Example session:

```text
ℹ Clockify Auto-Fill Utility
✓ Authenticated: Jane Doe (jane@example.com)
ℹ Clockify profile timezone: Europe/Kyiv

Available projects:
1. Alpha
2. Beta

Select project number: 1
✓ Selected project: Alpha
Period (e.g. 'jan', '5', 'jan 2024', '2024-05'; Enter for the current month): 2026-11
Working days (e.g. mon-fri): mon-fri
Holidays (comma-separated day numbers; Enter for none): 18
Work description [Project work]: Backend development
Timezone: name like Europe/Kyiv or whole-hour offset like +2 [Europe/Kyiv]:

Planned 20 entries:
  • 2026-11-02 (09:17 - 18:17 EET)
  • 2026-11-03 (09:42 - 18:42 EET)
  • 2026-11-04 (09:05 - 18:05 EET)
  • 2026-11-05 (09:51 - 18:51 EET)
  • 2026-11-06 (09:28 - 18:28 EET)
  ... and 15 more
Continue? (y/n): y
✓ 2026-11-02: created
✓ 2026-11-03: skipped
...
==================================================
✓ November 2026: 19 created, 1 skipped, 0 failed
```

An invalid answer repeats only that question. Ctrl+C stops the tool at once.

### Input formats

| Question | Accepted values |
|---|---|
| Period | `jan`, `5` (current year), `jan 2026`, `5 2026`, `2026-05`; Enter = current month. Years from 2000 up to next year. |
| Working days | A range of `mon tue wed thu fri sat sun`, e.g. `mon-fri`; ranges may wrap around the week, e.g. `sun-thu`. |
| Holidays | Day numbers of the chosen month, comma-separated, e.g. `1, 18`; Enter = none. |
| Description | Any text; Enter = `Project work`. |
| Timezone | Enter = the Clockify profile timezone; or an IANA name such as `Europe/Kyiv`; or a whole-hour offset from `-12` to `+14`. If the profile has no usable timezone, the default is `+2`. |

## Retries

- **Reading** (projects, existing entries) is retried up to 4 attempts on HTTP 429, 5xx and
  network errors, waiting 1, 2 and 4 seconds (or the server's `Retry-After`, up to 60 s).
- **Creating** an entry is retried by the HTTP client only on 429: after a 5xx, a timeout or a
  dropped connection the entry may already exist.
- Entries that failed are retried in up to **3 more rounds**, 5 seconds apart. Before every
  round the existing entries are read again, so an entry whose response was lost is found and
  not created twice.

## Clockify API endpoints

| Method | Endpoint | Used for |
|---|---|---|
| GET | `/user` | current user, default workspace, profile timezone |
| GET | `/workspaces/{workspaceId}/projects` | active projects to choose from |
| GET | `/workspaces/{workspaceId}/user/{userId}/time-entries` | existing entries of the month |
| POST | `/workspaces/{workspaceId}/time-entries` | creating entries (times sent in UTC) |

## Development

```bash
uv run pytest           # tests, incl. the HTTP client against a local fake Clockify server
uv run mypy             # strict type checking
uv run ruff check .     # linting
```

### Project layout

```text
src/clockifyautofiller/
├── main.py                  # entry point of the console script
├── service.py               # orchestration: questions → plan → sync → report
├── interfaces.py            # ABC contracts between the service and the adapters
├── models.py                # immutable dataclasses: TimeEntry, WorkSchedule, ...
├── core/
│   ├── constants.py         # defaults, input limits, API and retry settings
│   └── exceptions.py        # ClockifyException hierarchy
└── adapters/
    ├── clockify_client.py   # Clockify REST API over aiohttp
    ├── console_ui.py        # terminal prompts and output
    ├── schedule_parser.py   # period, working days, holidays, timezone
    ├── working_dates_calculator.py
    └── time_entry_generator.py
tests/
```

## License

MIT — see [LICENSE](LICENSE).

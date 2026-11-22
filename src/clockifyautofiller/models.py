"""Domain models."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone, tzinfo
from typing import Final, Literal

from .core.constants import DEFAULT_START_HOUR, DEFAULT_TIMEZONE_OFFSET, DEFAULT_WORK_HOURS

SyncAction = Literal["created", "skipped", "failed"]

# Used when neither the Clockify profile nor the user gives a timezone.
DEFAULT_TZ: Final = timezone(timedelta(hours=DEFAULT_TIMEZONE_OFFSET))


@dataclass(frozen=True, slots=True)
class TimeEntry:
    """A time entry. ``id`` is set only for entries that already exist in Clockify.

    ``date`` is the local working day for planned entries (a naive midnight). For entries
    read from Clockify it is just ``start_time`` in UTC, so get their local day with
    ``start_time.astimezone(tz).date()`` (as plan_sync does), never with ``date.date()``.
    """

    date: datetime
    start_time: datetime
    # None only for a timer that is still running in Clockify.
    end_time: datetime | None
    description: str
    project_id: str | None = None
    id: str | None = None


@dataclass(frozen=True, slots=True)
class Project:
    id: str
    name: str


@dataclass(frozen=True, slots=True)
class User:
    id: str
    name: str
    email: str
    workspace_id: str
    # IANA timezone id from the Clockify profile (settings.timeZone), e.g. "Europe/Kyiv".
    time_zone: str | None = None


@dataclass(frozen=True, slots=True)
class WorkSchedule:
    working_days: set[int]  # 0 = Monday, 6 = Sunday
    holidays: set[int]  # Day numbers of the month
    year: int
    month: int
    work_hours: int = DEFAULT_WORK_HOURS
    start_hour: int = DEFAULT_START_HOUR
    # Local timezone of the working day: an IANA zone (follows DST) or a fixed offset.
    tz: tzinfo = DEFAULT_TZ


@dataclass(frozen=True, slots=True)
class SyncOutcome:
    """Result of syncing one planned entry with Clockify."""

    entry: TimeEntry
    action: SyncAction
    error: str | None = None

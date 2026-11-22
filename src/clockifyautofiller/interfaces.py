"""Abstract interfaces: the contracts between service and adapters."""

from abc import ABC, abstractmethod
from datetime import datetime, tzinfo
from typing import Literal

from .models import Project, TimeEntry, User, WorkSchedule

MessageLevel = Literal["info", "success", "warning", "error"]


class IClockifyClient(ABC):
    @abstractmethod
    async def get_user(self) -> User:
        """Return the current user.

        Raises AuthenticationError if the API key is rejected, ApiError on other failures.
        """

    @abstractmethod
    async def get_projects(self, workspace_id: str) -> list[Project]:
        """Return all active (not archived) projects of the workspace."""

    @abstractmethod
    async def get_time_entries(
        self, workspace_id: str, user_id: str, start: datetime, end: datetime
    ) -> list[TimeEntry]:
        """Return all of the user's entries that start in [start, end].

        Running timers are included (``end_time`` is None): they occupy their day too.
        """

    @abstractmethod
    async def create_time_entry(self, workspace_id: str, entry: TimeEntry) -> None:
        """Create ``entry`` in Clockify; raises ApiError if that cannot be confirmed.

        After an ApiError the entry may still have been created (e.g. the response was
        lost), so callers must re-read existing entries before trying again, and
        implementations must not blindly repeat the request themselves.
        """

    @abstractmethod
    async def close(self) -> None: ...


class IWorkScheduleParser(ABC):
    @abstractmethod
    def parse_working_days(self, days_input: str) -> set[int]: ...

    @abstractmethod
    def parse_holidays(self, holidays_input: str) -> set[int]: ...

    @abstractmethod
    def parse_period(self, period_input: str) -> tuple[int, int]:
        """Return (year, month)."""

    @abstractmethod
    def parse_timezone(self, timezone_input: str) -> tzinfo:
        """Return an IANA zone ('Europe/Kyiv') or a fixed whole-hour offset ('+2')."""


class IWorkingDatesCalculator(ABC):
    @abstractmethod
    def calculate_working_dates(self, schedule: WorkSchedule) -> list[datetime]:
        """Return the working days of ``schedule.year``/``schedule.month``, in order."""


class ITimeEntryGenerator(ABC):
    @abstractmethod
    def generate_entries(
        self,
        dates: list[datetime],
        schedule: WorkSchedule,
        project_id: str,
        description: str,
    ) -> list[TimeEntry]: ...


class IUserInterface(ABC):
    @abstractmethod
    async def get_api_key(self) -> str: ...

    @abstractmethod
    async def select_project(self, projects: list[Project]) -> Project | None:
        """Let the user pick one project; return None if there is nothing to pick."""

    @abstractmethod
    async def ask(self, question: str, default: str = "") -> str:
        """Ask one free-text question and return the stripped answer.

        An empty answer returns ``default``; a non-empty default is shown to the user.
        """

    @abstractmethod
    async def confirm_action(self, message: str) -> bool: ...

    @abstractmethod
    async def show_message(self, message: str, level: MessageLevel = "info") -> None: ...

    @abstractmethod
    async def show_preview(self, entries: list[TimeEntry]) -> None: ...

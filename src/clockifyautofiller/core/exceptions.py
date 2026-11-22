"""Exception hierarchy"""


class ClockifyException(Exception):
    """Base exception."""


class ApiError(ClockifyException):
    """Raised when a Clockify request fails and retries did not recover it.

    ``status`` is the HTTP status code, or 0 when no HTTP response was received
    (connection error or timeout). ``detail`` is the response body or error text.
    """

    def __init__(self, status: int, detail: str) -> None:
        super().__init__(f"Clockify API error {status}: {detail}")
        self.status = status
        self.detail = detail


class AuthenticationError(ApiError):
    """Raised when Clockify rejects the API key (HTTP 401 or 403)."""


class InputError(ClockifyException):
    """Raised when a value entered by the user is not acceptable."""


class ParseError(InputError):
    """Raised when user input cannot be parsed."""


class ValidationError(InputError):
    """Raised when parsed input is outside the allowed values."""

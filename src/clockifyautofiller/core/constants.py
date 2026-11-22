"""Global constants"""

from typing import Final

# Schedule defaults
DEFAULT_WORK_HOURS: Final = 9
DEFAULT_START_HOUR: Final = 9
DEFAULT_TIMEZONE_OFFSET: Final = 2
DEFAULT_DESCRIPTION: Final = "Project work"

# Input limits
MIN_TIMEZONE_OFFSET: Final = -12
MAX_TIMEZONE_OFFSET: Final = 14
MIN_YEAR: Final = 2000
MAX_YEARS_AHEAD: Final = 1

# Clockify API
CLOCKIFY_API_BASE_URL: Final = "https://api.clockify.me/api/v1"
DEFAULT_MAX_CONCURRENT_REQUESTS: Final = 2
REQUEST_DELAY_SECONDS: Final = 0.5
REQUEST_TIMEOUT_SECONDS: Final = 30
PAGE_SIZE: Final = 500

# HTTP retries
MAX_HTTP_ATTEMPTS: Final = 4
HTTP_RETRY_BACKOFF_SECONDS: Final = 1.0
MAX_RETRY_AFTER_SECONDS: Final = 60.0
RETRYABLE_STATUSES: Final = frozenset({0, 429, 500, 502, 503, 504})
POST_RETRYABLE_STATUSES: Final = frozenset({429})

# Entry retries
MAX_ENTRY_RETRY_ROUNDS: Final = 3
ENTRY_RETRY_DELAY_SECONDS: Final = 5.0

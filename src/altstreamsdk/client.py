# Import modules
from types import TracebackType
from typing import Self

from altstreamsdk._internal.http import HTTPClient
from altstreamsdk.resources.channels import Channels


class AltStreamClient:
    """Asynchronous client for the AltStream API."""

    def __init__(self, timeout: float = 30.0) -> None:
        """Initialize the AltStream client.

        Args:
            timeout: HTTP request timeout in seconds.
        """
        self._http = HTTPClient(timeout=timeout)

        # Initialize API resources
        self.channels = Channels(self._http)

    # Close client
    async def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        await self._http.close()

    # Asynchronous context management
    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> None:
        await self.close()

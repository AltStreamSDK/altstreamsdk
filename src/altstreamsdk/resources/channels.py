# Import modules
from altstreamsdk._internal.http import HTTPClient
from altstreamsdk.models.channel import Channel


class Channels:
    """Provides access to AltStream channel endpoints."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    # Get channel information
    async def get(self, username: str) -> Channel:
        """Retrieve a channel and its current broadcast state.

        Args:
            username: The channel's username.

        Returns:
            The requested channel.

        Raises:
            httpx.HTTPStatusError: If the API request fails.
        """
        response = await self._http.get(f"v1/channels/{username}")
        return Channel.model_validate(response.json()["data"])

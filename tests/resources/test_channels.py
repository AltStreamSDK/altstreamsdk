# Import modules
from http import HTTPStatus

import httpx
import pytest

from altstreamsdk._internal.http import HTTPClient
from altstreamsdk.models import Channel
from altstreamsdk.resources import Channels


# Test channel retrieval
async def test_get_channel() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert str(request.url) == "https://altstream.online/api/v1/channels/cyan__wolf"

        return httpx.Response(
            HTTPStatus.OK,
            json={
                "data": {
                    "username": "cyan__wolf",
                    "displayName": "Cyan Wolf",
                    "avatarUrl": None,
                    "bio": "Welcome to my channel!",
                    "createdAt": "2026-01-15T08:30:00.000Z",
                    "allStreamsAdult": False,
                    "isAdult": False,
                    "stream": {
                        "isLive": True,
                        "title": "Playing Minecraft",
                        "viewers": 42,
                        "startedAt": "2026-12-06T12:00:00.000Z",
                        "isAdult": False,
                        "game": {"id": 123, "name": "Minecraft", "slug": "minecraft"},
                        "tags": ["Gaming"],
                    },
                }
            },
        )

    async with HTTPClient(transport=httpx.MockTransport(handler)) as http:
        channels = Channels(http)
        channel = await channels.get("cyan__wolf")

    assert isinstance(channel, Channel)
    assert channel.username == "cyan__wolf"
    assert channel.stream.is_live is True
    assert channel.stream.viewers == 42
    assert channel.stream.game is not None
    assert channel.stream.game.name == "Minecraft"


# Test nonexistent channel
async def test_channel_not_found() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(HTTPStatus.NOT_FOUND)

    async with HTTPClient(transport=httpx.MockTransport(handler)) as http:
        channels = Channels(http)

        with pytest.raises(httpx.HTTPStatusError) as error:
            await channels.get("nonexistent_channel")

    assert error.value.response.status_code == HTTPStatus.NOT_FOUND

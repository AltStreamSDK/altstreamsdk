# Import modules
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from altstreamsdk.models import Channel, Game, Stream


# Test channel validation
def test_channel() -> None:
    channel = Channel.model_validate(
        {
            "username": "cyan__wolf",
            "displayName": "Cyan Wolf",
            "avatarUrl": "https://example.com/avatar.png",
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
    )

    assert channel.username == "cyan__wolf"
    assert channel.display_name == "Cyan Wolf"
    assert channel.avatar_url == "https://example.com/avatar.png"
    assert channel.bio == "Welcome to my channel!"
    assert channel.created_at == datetime(2026, 1, 15, 8, 30, tzinfo=UTC)
    assert channel.all_streams_adult is False
    assert channel.is_adult is False
    assert isinstance(channel.stream, Stream)
    assert isinstance(channel.stream.game, Game)
    assert channel.stream.game.name == "Minecraft"


# Test optional fields
def test_optional_fields() -> None:
    channel = Channel.model_validate(
        {
            "username": "cyan__wolf",
            "displayName": "Cyan Wolf",
            "createdAt": "2026-01-15T08:30:00.000Z",
            "allStreamsAdult": False,
            "isAdult": False,
            "stream": {"isLive": False, "title": "", "viewers": 0, "isAdult": False, "tags": []},
        }
    )

    assert channel.avatar_url is None
    assert channel.bio is None
    assert channel.stream.is_live is False


# Test missing required fields
@pytest.mark.parametrize("field", ["username", "displayName", "createdAt", "allStreamsAdult", "isAdult", "stream"])
def test_missing_fields(field: str) -> None:
    data = {
        "username": "cyan__wolf",
        "displayName": "Cyan Wolf",
        "createdAt": "2026-01-15T08:30:00.000Z",
        "allStreamsAdult": False,
        "isAdult": False,
        "stream": {"isLive": False, "title": "", "viewers": 0, "isAdult": False, "tags": []},
    }

    del data[field]

    with pytest.raises(ValidationError):
        Channel.model_validate(data)

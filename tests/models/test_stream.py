# Import modules
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from altstreamsdk.models import Game, Stream


# Test live stream validation
def test_live_stream() -> None:
    stream = Stream.model_validate(
        {
            "isLive": True,
            "title": "Playing Minecraft",
            "viewers": 42,
            "startedAt": "2026-12-06T12:00:00.000Z",
            "isAdult": False,
            "game": {"id": 123, "name": "Minecraft", "slug": "minecraft"},
            "tags": ["Survival", "Gaming"],
        }
    )

    assert stream.is_live is True
    assert stream.title == "Playing Minecraft"
    assert stream.viewers == 42
    assert stream.started_at == datetime(2026, 12, 6, 12, 0, tzinfo=UTC)
    assert stream.is_adult is False
    assert isinstance(stream.game, Game)
    assert stream.game.name == "Minecraft"
    assert stream.tags == ["Survival", "Gaming"]


# Test offline stream validation
def test_offline_stream() -> None:
    stream = Stream.model_validate({"isLive": False, "title": "Playing Minecraft", "viewers": 0, "startedAt": None, "isAdult": False, "game": None, "tags": []})

    assert stream.is_live is False
    assert stream.viewers == 0
    assert stream.started_at is None
    assert stream.game is None
    assert stream.tags == []


# Test optional fields
def test_optional_fields() -> None:
    stream = Stream.model_validate({"isLive": False, "title": "", "viewers": 0, "isAdult": False, "tags": []})

    assert stream.started_at is None
    assert stream.game is None


# Test missing required fields
@pytest.mark.parametrize("field", ["isLive", "title", "viewers", "isAdult", "tags"])
def test_missing_fields(field: str) -> None:
    data = {"isLive": True, "title": "Playing Minecraft", "viewers": 42, "isAdult": False, "tags": ["Gaming"]}
    del data[field]

    with pytest.raises(ValidationError):
        Stream.model_validate(data)


# Test invalid timestamp
def test_invalid_timestamp() -> None:
    with pytest.raises(ValidationError):
        Stream.model_validate({"isLive": True, "title": "Playing Minecraft", "viewers": 42, "startedAt": "invalid", "isAdult": False, "tags": []})

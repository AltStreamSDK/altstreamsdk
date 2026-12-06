# Import modules
from datetime import UTC, datetime

import pytest
from pydantic import ValidationError

from altstreamsdk.models import Game, User


# Test user validation
def test_user() -> None:
    user = User.model_validate(
        {
            "id": "usr_123",
            "displayName": "Cyan Wolf",
            "channelName": "cyan__wolf",
            "emotePrefix": "Cyan",
            "pronouns": "he/they",
            "image": "https://example.com/avatar.png",
            "color": "#FF88FF",
            "createdAt": "2026-01-15T08:30:00.000Z",
            "currentGame": {"id": 123, "name": "Minecraft", "slug": "minecraft"},
        }
    )

    assert user.id == "usr_123"
    assert user.display_name == "Cyan Wolf"
    assert user.channel_name == "cyan__wolf"
    assert user.emote_prefix == "Cyan"
    assert user.pronouns == "he/they"
    assert user.image == "https://example.com/avatar.png"
    assert user.color == "#FF88FF"
    assert user.created_at == datetime(2026, 1, 15, 8, 30, tzinfo=UTC)
    assert isinstance(user.current_game, Game)
    assert user.current_game.name == "Minecraft"


# Test optional fields
def test_optional_fields() -> None:
    user = User.model_validate({"id": "usr_123", "displayName": "Cyan Wolf", "channelName": "cyan__wolf"})

    assert user.emote_prefix is None
    assert user.pronouns is None
    assert user.image is None
    assert user.color is None
    assert user.created_at is None
    assert user.current_game is None


# Test missing required fields
@pytest.mark.parametrize("field", ["id", "displayName", "channelName"])
def test_missing_fields(field: str) -> None:
    data = {"id": "usr_123", "displayName": "Cyan Wolf", "channelName": "cyan__wolf"}
    del data[field]

    with pytest.raises(ValidationError):
        User.model_validate(data)

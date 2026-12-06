# Import modules
import pytest
from pydantic import ValidationError

from altstreamsdk.models import Chatter, User


# Test chatter validation
def test_chatter() -> None:
    chatter = Chatter.model_validate(
        {
            "id": "usr_123",
            "displayName": "Cyan Wolf",
            "channelName": "cyan__wolf",
            "channel": "example_channel",
            "roles": {"broadcaster": False, "moderator": True, "channelSubscriber": True, "altstreamSubscriber": False, "follower": True, "isBot": False},
            "badges": ["moderator", "channelSubscriber"],
        }
    )

    assert isinstance(chatter, User)
    assert chatter.id == "usr_123"
    assert chatter.display_name == "Cyan Wolf"
    assert chatter.channel_name == "cyan__wolf"
    assert chatter.channel == "example_channel"
    assert chatter.is_mod is True
    assert chatter.is_broadcaster is False
    assert chatter.follows is True
    assert chatter.subscribed is True
    assert chatter.supports_altstream is False
    assert chatter.is_bot is False
    assert chatter.badges == ["moderator", "channelSubscriber"]


# Test optional fields
def test_optional_fields() -> None:
    chatter = Chatter.model_validate(
        {
            "id": "usr_123",
            "displayName": "Cyan Wolf",
            "channelName": "cyan__wolf",
            "channel": "example_channel",
            "roles": {"broadcaster": False, "moderator": False, "channelSubscriber": False, "altstreamSubscriber": False, "follower": False},
            "badges": [],
        }
    )

    assert chatter.is_bot is None
    assert chatter.created_at is None
    assert chatter.current_game is None
    assert chatter.badges == []


# Test channel-specific roles
def test_channel_context() -> None:
    data = {"id": "usr_123", "displayName": "Cyan Wolf", "channelName": "cyan__wolf", "badges": []}

    first = Chatter.model_validate({**data, "channel": "channel_one", "roles": {"broadcaster": False, "moderator": True, "channelSubscriber": True, "altstreamSubscriber": False, "follower": True}})

    second = Chatter.model_validate(
        {**data, "channel": "channel_two", "roles": {"broadcaster": False, "moderator": False, "channelSubscriber": False, "altstreamSubscriber": False, "follower": False}}
    )

    assert first.id == second.id
    assert first.channel != second.channel
    assert first.is_mod is True
    assert second.is_mod is False
    assert first.follows is True
    assert second.follows is False
    assert first.subscribed is True
    assert second.subscribed is False


# Test missing required fields
@pytest.mark.parametrize("field", ["id", "displayName", "channelName", "channel", "roles", "badges"])
def test_missing_fields(field: str) -> None:
    data = {
        "id": "usr_123",
        "displayName": "Cyan Wolf",
        "channelName": "cyan__wolf",
        "channel": "example_channel",
        "roles": {"broadcaster": False, "moderator": False, "channelSubscriber": False, "altstreamSubscriber": False, "follower": False},
        "badges": [],
    }

    del data[field]

    with pytest.raises(ValidationError):
        Chatter.model_validate(data)


# Test missing required roles
@pytest.mark.parametrize("role", ["broadcaster", "moderator", "channelSubscriber", "altstreamSubscriber", "follower"])
def test_missing_roles(role: str) -> None:
    roles = {"broadcaster": False, "moderator": False, "channelSubscriber": False, "altstreamSubscriber": False, "follower": False}
    del roles[role]

    with pytest.raises(ValidationError):
        Chatter.model_validate({"id": "usr_123", "displayName": "Cyan Wolf", "channelName": "cyan__wolf", "channel": "example_channel", "roles": roles, "badges": []})

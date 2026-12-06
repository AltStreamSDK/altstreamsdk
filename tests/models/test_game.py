# Import modules
import pytest
from pydantic import ValidationError

from altstreamsdk.models import Game


# Test game validation
def test_game() -> None:
    game = Game.model_validate(
        {
            "id": 123,
            "name": "Minecraft",
            "slug": "minecraft",
            "coverUrl": "https://example.com/minecraft.jpg",
            "adultDisclosed": False,
            "hasSteamAdultDisclosure": False,
            "hasSteamDisclosure": False,
            "aiDisclosed": True,
        }
    )

    assert game.id == 123
    assert game.name == "Minecraft"
    assert game.slug == "minecraft"
    assert game.cover_url == "https://example.com/minecraft.jpg"
    assert game.adult_disclosed is False
    assert game.has_steam_adult_disclosure is False
    assert game.has_steam_disclosure is False
    assert game.ai_disclosed is True


# Test identifier aliases
@pytest.mark.parametrize("identifier", ["id", "igdbId"])
def test_game_identifier(identifier: str) -> None:
    game = Game.model_validate({identifier: 123, "name": "Minecraft", "slug": "minecraft"})

    assert game.id == 123


# Test built-in categories
def test_builtin_category() -> None:
    game = Game.model_validate({"igdbId": -1, "name": "Just Chatting", "slug": "just-chatting", "coverUrl": None, "summary": None})

    assert game.id == -1
    assert game.cover_url is None
    assert game.summary is None


# Test optional fields
def test_optional_fields() -> None:
    game = Game(id=123, name="Minecraft", slug="minecraft")

    assert game.cover_url is None
    assert game.summary is None
    assert game.adult_disclosed is None
    assert game.has_steam_adult_disclosure is None
    assert game.has_steam_disclosure is None
    assert game.ai_disclosed is None


# Test missing required fields
@pytest.mark.parametrize("field", ["id", "name", "slug"])
def test_missing_fields(field: str) -> None:
    data = {"id": 123, "name": "Minecraft", "slug": "minecraft"}
    del data[field]

    with pytest.raises(ValidationError):
        Game.model_validate(data)

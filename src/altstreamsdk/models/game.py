# Import modules
from pydantic import AliasChoices, Field

from altstreamsdk.models.base import AltStreamModel


class Game(AltStreamModel):
    """Represents an AltStream game or streaming category.

    Attributes:
        id: Game or built-in category identifier.
        name: Game or category name.
        slug: URL-friendly identifier.
        cover_url: URL of the cover image.
        summary: Game description.
        adult_disclosed: Adult content disclosure flag.
        has_steam_adult_disclosure: Steam adult disclosure flag.
        has_steam_disclosure: Steam disclosure flag.
        ai_disclosed: AI content disclosure flag.
    """

    id: int = Field(validation_alias=AliasChoices("id", "igdbId"))
    name: str
    slug: str
    cover_url: str | None = None
    summary: str | None = None
    adult_disclosed: bool | None = None
    has_steam_adult_disclosure: bool | None = None
    has_steam_disclosure: bool | None = None
    ai_disclosed: bool | None = None

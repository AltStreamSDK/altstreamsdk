# Import modules
from datetime import datetime

from altstreamsdk.models.base import AltStreamModel
from altstreamsdk.models.game import Game


class User(AltStreamModel):
    """Represents an AltStream user account."""

    id: str
    display_name: str
    channel_name: str
    emote_prefix: str | None = None
    pronouns: str | None = None
    image: str | None = None
    color: str | None = None
    created_at: datetime | None = None
    current_game: Game | None = None

# Import modules
from datetime import datetime

from altstreamsdk.models.base import AltStreamModel
from altstreamsdk.models.game import Game


class Stream(AltStreamModel):
    """Represents an AltStream channel's broadcast state.

    Attributes:
        is_live: Whether the channel is currently live.
        title: Current stream title.
        viewers: Current viewer count.
        started_at: Timestamp when the stream started.
        is_adult: Whether the stream is marked as adult content.
        game: Current game or streaming category.
        tags: Tags associated with the stream.
    """

    is_live: bool
    title: str
    viewers: int
    started_at: datetime | None = None
    is_adult: bool
    game: Game | None = None
    tags: list[str]

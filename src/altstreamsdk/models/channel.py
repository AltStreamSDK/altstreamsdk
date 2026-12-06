# Import modules
from datetime import datetime

from altstreamsdk.models.base import AltStreamModel
from altstreamsdk.models.stream import Stream


class Channel(AltStreamModel):
    """Represents an AltStream channel.

    Attributes:
        username: Unique channel username.
        display_name: Broadcaster's display name.
        avatar_url: URL of the broadcaster's avatar.
        bio: Broadcaster's profile biography.
        created_at: Timestamp when the account was created.
        all_streams_adult: Whether all broadcasts are marked as adult content.
        is_adult: Whether the channel is currently marked as adult content.
        stream: Current broadcast state.
    """

    username: str
    display_name: str
    avatar_url: str | None = None
    bio: str | None = None
    created_at: datetime
    all_streams_adult: bool
    is_adult: bool
    stream: Stream

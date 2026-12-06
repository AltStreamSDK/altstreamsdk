# Import modules
from pydantic import AliasPath, Field

from altstreamsdk.models.user import User


class Chatter(User):
    """Represents an AltStream user within a specific channel.

    Attributes:
        channel: Channel to which the user's roles relate.
        is_mod: Whether the user moderates the channel.
        is_broadcaster: Whether the user owns the channel.
        follows: Whether the user follows the channel.
        subscribed: Whether the user subscribes to the channel.
        supports_altstream: Whether the user supports the platform.
        is_bot: Whether the user is identified as a bot.
        badges: Badges associated with the user.
    """

    channel: str
    is_mod: bool = Field(validation_alias=AliasPath("roles", "moderator"))
    is_broadcaster: bool = Field(validation_alias=AliasPath("roles", "broadcaster"))
    follows: bool = Field(validation_alias=AliasPath("roles", "follower"))
    subscribed: bool = Field(validation_alias=AliasPath("roles", "channelSubscriber"))
    supports_altstream: bool = Field(validation_alias=AliasPath("roles", "altstreamSubscriber"))
    is_bot: bool | None = Field(default=None, validation_alias=AliasPath("roles", "isBot"))
    badges: list[str]

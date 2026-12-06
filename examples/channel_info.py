# Import modules
import asyncio

from altstreamsdk import AltStreamClient


async def main() -> None:
    async with AltStreamClient() as client:
        channel = await client.channels.get("cyan__wolf")

        print(f"Username: {channel.username}")
        print(f"Display name: {channel.display_name}")
        print(f"Biography: {channel.bio}")
        print(f"Live: {channel.stream.is_live}")
        print(f"Title: {channel.stream.title}")
        print(f"Viewers: {channel.stream.viewers}")

        if channel.stream.game is not None:
            print(f"Game: {channel.stream.game.name}")


if __name__ == "__main__":
    asyncio.run(main())

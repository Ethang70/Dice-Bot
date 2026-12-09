import discord
import os
import logging

from discord.ext import commands
from pathlib import Path
from config import settings

VERSION = "2.0"
COGS_PATH = Path(__file__).resolve().parent / "cogs"

token = settings.discord_token
botColour = settings.embed_colour

log = logging.getLogger(__name__)

class DiceBot(commands.Bot):
    def __init__(self) -> None:
      intents = discord.Intents.all()

      activity = discord.Activity(
        type=discord.ActivityType.watching,
        name=f"/rtd | v{VERSION}"
        )

      super().__init__(
            command_prefix=commands.when_mentioned,
            help_command=None,
            intents=intents,
            activity=activity,
        )

    async def setup_hook(self) -> None:
      log.info("Loading extensions...")
      for path in sorted(COGS_PATH.iterdir()):
          if path.name.startswith("_"):
              continue

          # Loads both single-file cogs (rtd.py) and package cogs (music/__init__.py)
          if path.is_file() and path.suffix == ".py":
              cog = f"cogs.{path.stem}"
          elif path.is_dir() and (path / "__init__.py").exists():
              cog = f"cogs.{path.name}"
          else:
              continue

          await self.load_extension(cog)
          log.info(f"Loaded {cog}")

    async def on_ready(self) -> None:
      log.info(f"We have logged in as {client.user} || Bot running VERSION {VERSION}")


client = DiceBot()
      
@client.command()
@commands.is_owner()
async def sync(ctx: commands.Context, scope: str = "global") -> None:
    """Ping the bot with '@BotName sync' when command signatures change."""
    synced = await ctx.bot.tree.sync()
    await ctx.reply(f"Synced {len(synced)} commands globally.")


client.run(token, root_logger=True)
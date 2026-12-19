import logging

from discord.ext import commands

from . import checks

log = logging.getLogger(__name__)


class Music(commands.Cog):
  def __init__(self, bot: commands.Bot) -> None:
    self.bot = bot

  @commands.Cog.listener()
  async def on_message(self, message):
    if not checks.ensure_music_channel(message):
      return

    log.info(
      f"({message.content}) Requested in channel #{getattr(message.channel, 'name', message.channel.id)} by {message.author.name}"
    )

from discord.ext import commands

from .music import Music


async def setup(bot: commands.Bot) -> None:
  await bot.add_cog(Music(bot))

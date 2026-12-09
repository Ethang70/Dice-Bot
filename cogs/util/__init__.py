from discord.ext import commands

from cogs.util.rtd import RollTheDice


async def setup(bot: commands.Bot) -> None:
  await bot.add_cog(RollTheDice(bot))

from discord.ext import commands

class Music(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
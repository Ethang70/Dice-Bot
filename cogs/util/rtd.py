import random

from discord import Interaction, app_commands
from discord.ext import commands


class RollTheDice(commands.Cog):
  def __init__(self, client):
    self.client = client

  @app_commands.command(
    name="rtd",
    description="Roll the dice!",
  )
  async def roll_the_dice(self, interaction: Interaction):
    """Rolls the dice."""
    result: int = random.randint(1, 6)
    await interaction.response.send_message(content=result)

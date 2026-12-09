import random

from discord import Embed, Interaction, app_commands
from discord.ext import commands

from config import settings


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
    await interaction.response.send_message(
      embed=Embed(
        title="Dice Roll Result",
        description=f"You rolled a **{result}**!",
        color=settings.embed_colour,
      )
    )

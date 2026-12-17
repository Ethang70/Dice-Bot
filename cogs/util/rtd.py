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
  @app_commands.describe(
    number_of_faces="Number of faces for the die roll. Defaults to 6."
  )
  async def roll_the_dice(self, interaction: Interaction, number_of_faces: int = 6):
    """Rolls a die.

    Parameters:
      interaction (Interaction): Discord interaction.
      number_of_faces (int): Number of faces for the die roll. Defaults to 6.
    """
    await interaction.response.send_message(
      embed=Embed(
        title="Rolling the dice...",
        color=settings.embed_colour,
      )
    )
    result: int = random.randint(1, number_of_faces)
    await interaction.edit_original_response(
      embed=Embed(
        title="Dice Roll Result",
        description=f"You rolled a **{result}**!",
        color=settings.embed_colour,
      )
    )

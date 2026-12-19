import logging

import discord

# TEMP
MUSIC_CHANNEL_ID = 0

log = logging.getLogger(__name__)


def ensure_music_channel(message: discord.Message) -> bool:
  return message.channel.id == MUSIC_CHANNEL_ID

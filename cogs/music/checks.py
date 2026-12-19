import logging

import discord

# TEMP
MUSIC_CHANNEL_ID = 0

log = logging.getLogger(__name__)


def ensure_music_channel(message: discord.Message):
  return int(message.channel.id) == int(MUSIC_CHANNEL_ID)

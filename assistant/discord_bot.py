"""
Discord bot bridge for LazyAssistant.

What it does:
- Loads secrets from .env (so you never paste tokens in terminal).
- Logs in as your Discord bot.
- Listens for messages in a specific channel (default: #lazyassistant).
- Sends the message text through assistant.commands.handle().
- Replies in Discord with the assistant response.
- Optionally speaks the response aloud (uses your current TTS backend).

Impact:
- Lets you text the assistant from your phone (Discord) safely and repeatedly.
- Reuses your existing command pipeline (voice + typed + Discord all share the same logic).
"""

from __future__ import annotations

import os

import discord
from dotenv import load_dotenv

from assistant import commands, tts


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}")
    return value


class LazyAssistantDiscordClient(discord.Client):
    def __init__(self, channel_name: str, speak_responses: bool) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
        self._channel_name = channel_name.lower().lstrip("#")
        self._speak = speak_responses

    async def on_ready(self) -> None:
        print(f"[Discord] Logged in as {self.user}")

    async def on_message(self, message: discord.Message) -> None:
        if message.author == self.user:
            return
        if not isinstance(message.channel, discord.TextChannel):
            return
        if message.channel.name.lower() != self._channel_name:
            return

        text = (message.content or "").strip()
        if not text:
            return

        result = commands.handle(text)
        await message.channel.send(result.response)

        if self._speak:
            try:
                tts.speak(result.response)
            except Exception as e:
                await message.channel.send(f"(TTS error: {e})")


def run() -> None:
    load_dotenv()  # loads .env in project root into environment variables

    token = _required_env("LAZYASSISTANT_DISCORD_TOKEN")
    channel = os.getenv("LAZYASSISTANT_DISCORD_CHANNEL", "lazyassistant")
    speak = os.getenv("LAZYASSISTANT_DISCORD_SPEAK", "1").strip().lower() not in {"0", "false", "no"}

    client = LazyAssistantDiscordClient(channel_name=channel, speak_responses=speak)
    client.run(token)


if __name__ == "__main__":
    run()

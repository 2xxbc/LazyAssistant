"""
Command handling module.

Why this matters:
- Adds easy expansion points for future features.
- Lets you switch voice + STT language at runtime (useful for different speakers).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from assistant import config


@dataclass(frozen=True)
class CommandResult:
    response: str
    should_exit: bool = False


_EDGE_VOICES = {
    "jenny": "en-US-JennyNeural",
    "aria": "en-US-AriaNeural",
    "guy": "en-US-GuyNeural",
}


def _help_text() -> str:
    return (
        "Commands: hello, time, exit, help, "
        "voice jenny|aria|guy, "
        "language en-US|en-GB|en-AU (etc)."
    )


def handle(text: str) -> CommandResult:
    cleaned = (text or "").strip()
    lowered = cleaned.lower()

    if lowered in {"help", "commands"}:
        return CommandResult(_help_text())

    if lowered == "hello":
        return CommandResult("Hello! How can I help?")

    if lowered == "time":
        now = datetime.now()
        return CommandResult(f"The time is {now.strftime('%I:%M %p').lstrip('0')}.")

    if lowered == "exit":
        return CommandResult("Goodbye!", should_exit=True)

    # voice <name>
    if lowered.startswith("voice "):
        name = lowered.split(" ", 1)[1].strip()
        if name in _EDGE_VOICES:
            config.TTS_BACKEND = "edge"
            config.TTS_EDGE_VOICE = _EDGE_VOICES[name]
            return CommandResult(f"Voice set to {name}.")
        return CommandResult("Try: voice jenny, voice aria, or voice guy.")

    # language <code>
    if lowered.startswith("language "):
        lang = cleaned.split(" ", 1)[1].strip()
        if lang:
            config.STT_LANGUAGE = lang
            return CommandResult(f"Speech language set to {lang}.")
        return CommandResult("Example: language en-US")

    if cleaned == "":
        return CommandResult("I didn't catch that.")

    return CommandResult("I heard you")

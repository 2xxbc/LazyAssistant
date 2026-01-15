"""
Central configuration for the assistant.

Mode switching:
- LAZYASSISTANT_MODE=dev  -> typed input
- LAZYASSISTANT_MODE=pi   -> microphone input
Defaults to "dev" if not set.

TTS switching:
- LAZYASSISTANT_TTS=edge | pyttsx3

STT tuning:
- LAZYASSISTANT_STT_LANGUAGE (ex: en-US, en-GB, en-AU)
"""

from __future__ import annotations

import os


MODE: str = os.getenv("LAZYASSISTANT_MODE", "dev").strip().lower()

# Input mode
DEV_TEXT_INPUT: bool = MODE != "pi"

# Speech-to-text settings
STT_LANGUAGE: str = os.getenv("LAZYASSISTANT_STT_LANGUAGE", "en-US").strip()
STT_TIMEOUT_SEC: float = float(os.getenv("LAZYASSISTANT_STT_TIMEOUT_SEC", "5.0"))
STT_PHRASE_TIME_LIMIT_SEC: float = float(os.getenv("LAZYASSISTANT_STT_PHRASE_TIME_LIMIT_SEC", "8.0"))


# -----------------------
# TTS backend selection
# -----------------------
TTS_BACKEND: str = os.getenv("LAZYASSISTANT_TTS", "edge").strip().lower()

# Edge Neural TTS settings (Windows dev)
TTS_EDGE_VOICE: str = os.getenv("LAZYASSISTANT_EDGE_VOICE", "en-US-JennyNeural")
TTS_EDGE_RATE: str = os.getenv("LAZYASSISTANT_EDGE_RATE", "-10%")
TTS_EDGE_VOLUME: str = os.getenv("LAZYASSISTANT_EDGE_VOLUME", "+0%")
TTS_EDGE_PITCH: str = os.getenv("LAZYASSISTANT_EDGE_PITCH", "+0Hz")

# pyttsx3 fallback settings (Pi later / optional Windows fallback)
TTS_RATE_WPM: int = int(os.getenv("LAZYASSISTANT_PYTTSX3_RATE", "150"))
TTS_VOLUME: float = float(os.getenv("LAZYASSISTANT_PYTTSX3_VOLUME", "1.0"))
TTS_VOICE_ID: str | None = os.getenv(
    "LAZYASSISTANT_PYTTSX3_VOICE_ID",
    r"HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0",
)

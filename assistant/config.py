"""
Central configuration for LazyAssistant.

Why this matters:
- Keeps all run switches in one place (Windows vs Pi, TTS backend, STT tuning, mic meter).
- Prevents duplicated settings from breaking imports or causing confusion later.
"""

from __future__ import annotations

import os


# -----------------------
# Mode switching
# -----------------------
# LAZYASSISTANT_MODE=dev  -> typed input
# LAZYASSISTANT_MODE=pi   -> microphone input (also works on Windows if PyAudio is installed)
MODE: str = os.getenv("LAZYASSISTANT_MODE", "dev").strip().lower()
DEV_TEXT_INPUT: bool = MODE != "pi"


# -----------------------
# Speech-to-text (STT)
# -----------------------
STT_LANGUAGE: str = os.getenv("LAZYASSISTANT_STT_LANGUAGE", "en-US").strip()
STT_TIMEOUT_SEC: float = float(os.getenv("LAZYASSISTANT_STT_TIMEOUT_SEC", "5.0"))
STT_PHRASE_TIME_LIMIT_SEC: float = float(os.getenv("LAZYASSISTANT_STT_PHRASE_TIME_LIMIT_SEC", "8.0"))


# -----------------------
# TTS backend selection
# -----------------------
# LAZYASSISTANT_TTS=edge     -> Edge Neural (Windows/Pi, requires internet)
# LAZYASSISTANT_TTS=pyttsx3  -> Offline (Pi), more robotic
TTS_BACKEND: str = os.getenv("LAZYASSISTANT_TTS", "edge").strip().lower()

# Edge Neural TTS settings
TTS_EDGE_VOICE: str = os.getenv("LAZYASSISTANT_EDGE_VOICE", "en-US-JennyNeural")
TTS_EDGE_RATE: str = os.getenv("LAZYASSISTANT_EDGE_RATE", "-10%")
TTS_EDGE_VOLUME: str = os.getenv("LAZYASSISTANT_EDGE_VOLUME", "+0%")
TTS_EDGE_PITCH: str = os.getenv("LAZYASSISTANT_EDGE_PITCH", "+0Hz")

# pyttsx3 settings (fallback)
TTS_RATE_WPM: int = int(os.getenv("LAZYASSISTANT_PYTTSX3_RATE", "150"))
TTS_VOLUME: float = float(os.getenv("LAZYASSISTANT_PYTTSX3_VOLUME", "1.0"))
TTS_VOICE_ID: str | None = os.getenv("LAZYASSISTANT_PYTTSX3_VOICE_ID")


# -----------------------
# Mic meter (UI volume bar)
# -----------------------
# Optional: set a specific mic device index if needed.
# Example: setx LAZYASSISTANT_MIC_DEVICE_INDEX 1
_mic_idx = os.getenv("LAZYASSISTANT_MIC_DEVICE_INDEX")
MIC_DEVICE_INDEX: int | None = int(_mic_idx) if _mic_idx else None

# Gain multiplier for the volume bar (useful if your mic is quiet).
MIC_METER_GAIN: float = float(os.getenv("LAZYASSISTANT_MIC_METER_GAIN", "2.5"))


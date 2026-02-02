"""
Text-to-Speech (TTS) module.

Why this matters (Pi):
- Creating/destroying pyttsx3 engines repeatedly can trigger espeak callback/weakref errors.
- Keeping one engine alive makes TTS much more stable.
"""

from __future__ import annotations

import shutil
import subprocess

from assistant import config

_engine = None


def _get_pyttsx3_engine():
    global _engine
    if _engine is None:
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("rate", config.TTS_RATE_WPM)
        engine.setProperty("volume", config.TTS_VOLUME)

        voice_id = getattr(config, "TTS_VOICE_ID", None)
        if voice_id:
            try:
                engine.setProperty("voice", voice_id)
            except Exception:
                pass

        _engine = engine
    return _engine


def _speak_pyttsx3(text: str) -> None:
    engine = _get_pyttsx3_engine()
    engine.say(text)
    engine.runAndWait()


def _speak_edge(text: str) -> None:
    exe = shutil.which("edge-playback") or shutil.which("edge-playback.exe")
    if not exe:
        raise FileNotFoundError("edge-playback not found")
    args = [
        exe,
        "--text",
        text,
        "--voice",
        config.TTS_EDGE_VOICE,
        f"--rate={config.TTS_EDGE_RATE}",
        f"--volume={config.TTS_EDGE_VOLUME}",
        f"--pitch={config.TTS_EDGE_PITCH}",
    ]
    subprocess.run(args, check=True)


def speak(text: str) -> None:
    backend = (config.TTS_BACKEND or "").lower().strip()
    if backend == "edge":
        try:
            _speak_edge(text)
            return
        except Exception:
            _speak_pyttsx3(text)
            return
    _speak_pyttsx3(text)

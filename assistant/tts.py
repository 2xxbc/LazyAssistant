"""
Text-to-Speech (TTS) module.

- "edge" backend: uses the `edge-playback` CLI (Windows dev; requires internet).
- "pyttsx3" backend: offline fallback (we'll use this on Raspberry Pi).

Why this matters:
- Avoids fragile audio playback code on Windows.
- Keeps a clean single API: `tts.speak("...")`.
"""

from __future__ import annotations

import shutil
import subprocess

from assistant import config


def _speak_edge(text: str) -> None:
    exe = shutil.which("edge-playback") or shutil.which("edge-playback.exe")
    if not exe:
        raise FileNotFoundError("edge-playback not found. Is edge-tts installed in this venv?")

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


def _speak_pyttsx3(text: str) -> None:
    import pyttsx3

    engine = pyttsx3.init()
    engine.setProperty("rate", config.TTS_RATE_WPM)
    engine.setProperty("volume", config.TTS_VOLUME)
    if config.TTS_VOICE_ID:
        try:
            engine.setProperty("voice", config.TTS_VOICE_ID)
        except Exception:
            pass
    engine.say(text)
    engine.runAndWait()


def speak(text: str) -> None:
    backend = (config.TTS_BACKEND or "").lower().strip()

    if backend == "edge":
        try:
            print("[TTS] edge-playback (neural)")
            _speak_edge(text)
            return
        except Exception as e:
            print(f"[TTS] edge failed, falling back to pyttsx3: {e!r}")
            _speak_pyttsx3(text)
            return

    print("[TTS] pyttsx3")
    _speak_pyttsx3(text)

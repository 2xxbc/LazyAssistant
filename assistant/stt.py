"""
Speech-to-Text (STT) module.

Why this matters:
- On Windows dev mode, we use typed input (fast iteration, no mic setup).
- On Raspberry Pi mode, we use a USB mic + SpeechRecognition (recognize_google).
- main.py does not care *how* input is captured; it just calls `listen()`.
"""

from __future__ import annotations

from datetime import datetime

import speech_recognition as sr

from assistant import config


def _listen_from_text() -> str:
    """
    Dev mode input: use the keyboard instead of a microphone.
    """
    return input("You> ").strip()


def _listen_from_microphone() -> str:
    """
    Raspberry Pi mode input: use microphone + Google speech recognition.
    """
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(
            source,
            timeout=config.STT_TIMEOUT_SEC,
            phrase_time_limit=config.STT_PHRASE_TIME_LIMIT_SEC,
        )

    try:
        text = recognizer.recognize_google(audio, language=config.STT_LANGUAGE)
        return text.strip()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""


def listen() -> str:
    """
    Get user input as text (typed in dev mode, spoken in Pi mode).
    """
    if config.DEV_TEXT_INPUT:
        return _listen_from_text()
    return _listen_from_microphone()

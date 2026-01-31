"""
Speech-to-Text (STT) module.

What this does:
- Keeps one SpeechRecognition Recognizer + Microphone alive (no re-init every loop).
- Calibrates ambient noise once, then listens repeatedly (much faster).
- Uses shorter pause/non-speaking thresholds so it stops listening sooner.
"""

from __future__ import annotations

import speech_recognition as sr

from assistant import config


_recognizer = sr.Recognizer()
_microphone: sr.Microphone | None = None
_calibrated = False


def _ensure_audio_ready() -> None:
    global _microphone, _calibrated

    if _microphone is None:
        _microphone = sr.Microphone()

    if not _calibrated:
        # Tune end-of-speech detection to reduce waiting after you stop talking.
        _recognizer.dynamic_energy_threshold = True
        _recognizer.pause_threshold = 0.6
        _recognizer.non_speaking_duration = 0.3

        with _microphone as source:
            _recognizer.adjust_for_ambient_noise(source, duration=0.25)

        # Network read timeout for recognize_google() (prevents long hangs).
        try:
            _recognizer.operation_timeout = 5
        except Exception:
            pass

        _calibrated = True


def _listen_from_text() -> str:
    return input("You> ").strip()


def _listen_from_microphone() -> str:
    _ensure_audio_ready()
    assert _microphone is not None

    with _microphone as source:
        try:
            audio = _recognizer.listen(
                source,
                timeout=config.STT_TIMEOUT_SEC,
                phrase_time_limit=config.STT_PHRASE_TIME_LIMIT_SEC,
            )
        except sr.WaitTimeoutError:
            return ""

    try:
        text = _recognizer.recognize_google(audio, language=config.STT_LANGUAGE)
        return text.strip()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""


def listen() -> str:
    if config.DEV_TEXT_INPUT:
        return _listen_from_text()
    return _listen_from_microphone()


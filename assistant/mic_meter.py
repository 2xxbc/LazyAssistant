"""
Mic volume meter for the UI volume bar.

What it does:
- Opens a low-latency mic stream (PyAudio).
- Computes a normalized RMS level (0..1).
- Updates assistant.ui.set_volume(level) only while UI state == 'listening'.

Why it matters:
- Makes your assistant feel alive: users see the volume bar react to speech.
"""

from __future__ import annotations

import math
import sys
import threading
import time
from array import array

import pyaudio

from assistant import config, ui


def _rms_norm_int16(pcm_bytes: bytes) -> float:
    """Return RMS normalized to 0..1 for 16-bit PCM audio."""
    if not pcm_bytes:
        return 0.0

    samples = array("h")
    samples.frombytes(pcm_bytes)

    # Safety: if endianness ever differs, fix it.
    if sys.byteorder != "little":
        samples.byteswap()

    n = len(samples)
    if n == 0:
        return 0.0

    mean_sq = sum(s * s for s in samples) / n
    rms = math.sqrt(mean_sq)

    # 16-bit signed max magnitude is 32768.
    return max(0.0, min(1.0, rms / 32768.0))


def run(stop_event: threading.Event) -> None:
    """
    Start mic level metering until stop_event is set.

    Updates the UI volume bar ONLY when UI state is 'listening'.
    """
    pa = pyaudio.PyAudio()
    stream = None

    rate = 16000
    chunk = 1024

    try:
        stream = pa.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=rate,
            input=True,
            frames_per_buffer=chunk,
            input_device_index=config.MIC_DEVICE_INDEX,
        )

        level = 0.0
        smoothing = 0.85  # higher = smoother bar

        while not stop_event.is_set():
            if ui.get_state().state != "listening":
                ui.set_volume(0.0)
                time.sleep(0.05)
                continue

            data = stream.read(chunk, exception_on_overflow=False)
            raw = _rms_norm_int16(data)

            # Gain lets you scale the bar for quieter mics.
            raw = max(0.0, min(1.0, raw * config.MIC_METER_GAIN))

            level = smoothing * level + (1.0 - smoothing) * raw
            ui.set_volume(level)

    finally:
        try:
            if stream is not None:
                stream.stop_stream()
                stream.close()
        except Exception:
            pass
        try:
            pa.terminate()
        except Exception:
            pass

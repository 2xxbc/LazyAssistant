"""
Main entrypoint for the assistant.

Loop:
  listening -> thinking -> speaking

Impact:
- UI face updates automatically.
- Mouth animates during speaking.
- Volume bar will react to mic input while listening (via mic_meter thread).
"""

from __future__ import annotations

import threading

from assistant import commands, config, stt, tts, ui


def _run_ui() -> None:
    ui.run_ui()


def run() -> None:
    threading.Thread(target=_run_ui, daemon=True).start()

    stop_meter = threading.Event()
    meter_thread: threading.Thread | None = None

    # Start mic meter only when we are using microphone input.
    if not config.DEV_TEXT_INPUT:
        from assistant.mic_meter import run as run_meter

        meter_thread = threading.Thread(target=run_meter, args=(stop_meter,), daemon=True)
        meter_thread.start()

    try:
        ui.set_state("speaking")
        tts.speak("Assistant ready.")
        ui.set_state("idle")

        while True:
            ui.set_state("listening")
            text = stt.listen()

            ui.set_state("thinking")
            result = commands.handle(text)
            print(f"You said: {text!r} -> {result.response}")

            ui.set_state("speaking")
            tts.speak(result.response)
            ui.set_state("idle")

            if result.should_exit:
                break
    finally:
        stop_meter.set()
        if meter_thread is not None:
            meter_thread.join(timeout=0.5)


if __name__ == "__main__":
    run()

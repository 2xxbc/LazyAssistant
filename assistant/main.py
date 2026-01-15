"""
Main entrypoint for the assistant.

What this does:
- Repeats a simple loop: listen -> handle command -> speak -> exit if needed.
- Keeps responsibilities separated:
  - stt.listen(): turns mic/keyboard into text
  - commands.handle(): decides what to do
  - tts.speak(): outputs speech
This separation is what makes Windows dev mode and Pi mode share the same logic.
"""

from __future__ import annotations

from assistant import commands, stt, tts


def run() -> None:
    tts.speak("Assistant ready.")

    while True:
        text = stt.listen()
        result = commands.handle(text)

        # Also print to terminal so dev mode is easy to debug.
        print(f"You said: {text!r} -> {result.response}")

        tts.speak(result.response)

        if result.should_exit:
            break


if __name__ == "__main__":
    run()

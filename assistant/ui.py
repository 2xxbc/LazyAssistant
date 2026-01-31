"""
Pygame UI for LazyAssistant.

This file renders a simple face and reads a shared UI state so the assistant can
automatically show: idle / listening / thinking / speaking / privacy.

Run UI demo alone:
  python -m assistant.ui
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import threading
import time

import pygame

WINDOW_W, WINDOW_H = 640, 360
FPS = 60

VALID_STATES = {"idle", "listening", "thinking", "speaking", "privacy"}


@dataclass
class UiState:
    state: str = "idle"
    volume: float = 0.0  # 0..1 (we will connect real mic volume next)


_lock = threading.Lock()
_state = UiState()


def set_state(state: str) -> None:
    s = (state or "").strip().lower()
    if s not in VALID_STATES:
        s = "idle"
    with _lock:
        _state.state = s


def set_volume(volume: float) -> None:
    try:
        v = float(volume)
    except Exception:
        v = 0.0
    v = max(0.0, min(1.0, v))
    with _lock:
        _state.volume = v


def get_state() -> UiState:
    with _lock:
        return UiState(state=_state.state, volume=_state.volume)


def _draw_face(screen: pygame.Surface, state: str, t: float, volume: float) -> None:
    screen.fill((15, 15, 18))

    cx, cy = WINDOW_W // 2, WINDOW_H // 2 - 10
    face_r = 120

    pygame.draw.circle(screen, (235, 235, 240), (cx, cy), face_r)

    eye_y = cy - 35
    eye_dx = 45
    pygame.draw.circle(screen, (20, 20, 24), (cx - eye_dx, eye_y), 14)
    pygame.draw.circle(screen, (20, 20, 24), (cx + eye_dx, eye_y), 14)

    ring_color = {
        "idle": (120, 120, 130),
        "listening": (80, 180, 255),
        "thinking": (255, 200, 80),
        "speaking": (110, 240, 160),
        "privacy": (255, 90, 90),
    }.get(state, (120, 120, 130))
    pygame.draw.circle(screen, ring_color, (cx, cy), face_r + 10, 6)

    mouth_y = cy + 40
    mouth_w = 90
    if state == "speaking":
        openness = 10 + 10 * (0.5 + 0.5 * math.sin(t * 8.0))
        rect = pygame.Rect(cx - mouth_w // 2, mouth_y - openness // 2, mouth_w, int(openness))
        pygame.draw.ellipse(screen, (20, 20, 24), rect, 0)
    else:
        pygame.draw.line(screen, (20, 20, 24), (cx - mouth_w // 2, mouth_y), (cx + mouth_w // 2, mouth_y), 8)

    bar_w, bar_h = 420, 18
    bx, by = (WINDOW_W - bar_w) // 2, WINDOW_H - 55
    pygame.draw.rect(screen, (40, 40, 48), (bx, by, bar_w, bar_h), border_radius=10)
    fill_w = max(0, min(bar_w, int(bar_w * max(0.0, min(1.0, volume)))))
    pygame.draw.rect(screen, (110, 200, 255), (bx, by, fill_w, bar_h), border_radius=10)


def run_ui() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
    pygame.display.set_caption("LazyAssistant")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 24)

    start = time.time()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        t = time.time() - start
        s = get_state()
        _draw_face(screen, s.state, t, s.volume)

        label = font.render(f"state: {s.state}   (ESC to quit UI)", True, (230, 230, 240))
        screen.blit(label, (18, 18))

        if s.state == "privacy":
            p = font.render("PRIVACY MODE: NOT LISTENING", True, (255, 90, 90))
            screen.blit(p, (18, 42))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


def run_demo() -> None:
    # Backwards-compatible demo: just run the live UI (state will stay idle).
    run_ui()


if __name__ == "__main__":
    run_ui()


import time
from simulator import SecurityEvent


class StateEngine:
    """Tracks threat/paranoia score (0-100), alert state level, and cooldowns."""

    def __init__(self, cooldown_seconds: float = 2.0) -> None:
        self.score: int = 10
        self.cooldown_seconds: float = cooldown_seconds
        self._last_event_time: float = 0.0
        self.history: list[SecurityEvent] = []

    @property
    def state(self) -> str:
        if self.score <= 30:
            return "CALM"
        if self.score <= 70:
            return "ALERT"
        return "OVERPROTECTIVE"

    def process_event(self, event: SecurityEvent, bypass_cooldown: bool = False) -> dict:
        now = time.monotonic()
        on_cooldown = (now - self._last_event_time) < self.cooldown_seconds

        if not on_cooldown or bypass_cooldown:
            self.score = max(0, min(100, self.score + event.severity))
            self._last_event_time = now
            self.history.append(event)

        return {
            "score": self.score,
            "state": self.state,
            "event": event,
            "on_cooldown": on_cooldown and not bypass_cooldown,
        }

    def calm_down(self, amount: int = 20) -> dict:
        self.score = max(0, self.score - amount)
        return {"score": self.score, "state": self.state}

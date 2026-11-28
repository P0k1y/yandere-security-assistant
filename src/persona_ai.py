import os
from simulator import SecurityEvent

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class PersonaEngine:
    """Generates overprotective yandere-style security commentary with offline fallback."""

    def __init__(self) -> None:
        self.api_key = os.getenv("LLM_API_KEY", "").strip()

    def generate_response(self, state: str, score: int, event: SecurityEvent) -> str:
        # Offline / deterministic rule-based persona (safe default when no API key is set)
        if state == "CALM":
            return (
                f"Everything looks peaceful right now (Threat Score: {score}/100). "
                f"I'm keeping my eyes on your system so nobody gets near it~ "
                f"Tip: {event.mitigation}"
            )

        if state == "ALERT":
            return (
                f"Hold on... who is {event.source_ip}?! ({event.description}) "
                f"I don't like strangers poking around your ports. "
                f"Action: {event.mitigation}"
            )

        return (
            f"UNACCEPTABLE! Someone is trying to touch what's mine! "
            f"[{event.event_type} from {event.source_ip} | Score: {score}/100] "
            f"Lock it down immediately: {event.mitigation}"
        )

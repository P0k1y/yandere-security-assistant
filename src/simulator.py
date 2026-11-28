from dataclasses import dataclass
from datetime import datetime
import random
from typing import List


@dataclass
class SecurityEvent:
    event_type: str
    severity: int
    source_ip: str
    description: str
    mitigation: str
    timestamp: str = ""

    def __post_init__(self) -> None:
        if not self.timestamp:
            self.timestamp = datetime.now().strftime("%H:%M:%S")


SAMPLE_EVENTS: List[dict] = [
    {
        "event_type": "NORMAL_HEARTBEAT",
        "severity": -10,
        "source_ip": "127.0.0.1",
        "description": "Routine system health check passed. No anomalies found.",
        "mitigation": "No action required. Keep your system updated.",
    },
    {
        "event_type": "FAILED_SSH_LOGIN",
        "severity": 25,
        "source_ip": "192.168.1.45",
        "description": "Multiple failed SSH login attempts detected for user 'admin'.",
        "mitigation": "Disable root SSH login, use SSH keys, or enable fail2ban.",
    },
    {
        "event_type": "PORT_SCAN",
        "severity": 30,
        "source_ip": "10.0.0.99",
        "description": "Sequential TCP port scan detected across ports 22, 80, 443, and 8080.",
        "mitigation": "Check firewall rules (ufw/iptables) and close unused ports.",
    },
    {
        "event_type": "CONFIG_HASH_MISMATCH",
        "severity": 40,
        "source_ip": "localhost",
        "description": "Integrity alert: unexpected modification in critical config file.",
        "mitigation": "Inspect recent file changes and restore from a verified backup.",
    },
]


class SecuritySimulator:
    """Generates safe, synthetic security events for testing and demonstration."""

    def get_random_event(self) -> SecurityEvent:
        template = random.choice(SAMPLE_EVENTS)
        return SecurityEvent(**template)

    def get_event_by_type(self, event_type: str) -> SecurityEvent:
        for template in SAMPLE_EVENTS:
            if template["event_type"] == event_type:
                return SecurityEvent(**template)
        raise ValueError(f"Unknown event type: {event_type}")

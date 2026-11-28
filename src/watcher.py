import re
from pathlib import Path
from typing import List
from simulator import SecurityEvent


class LogWatcher:
    """Parses sample authentication and firewall log lines into SecurityEvent objects."""

    FAILED_SSH_PATTERN = re.compile(r"Failed password for .* from ([\d.]+)")
    PORT_SCAN_PATTERN = re.compile(r"Port scan detected .* from ([\d.]+)")
    INTEGRITY_PATTERN = re.compile(r"hash mismatch detected")

    def parse_log_file(self, log_path: str | Path) -> List[SecurityEvent]:
        path = Path(log_path)
        if not path.exists():
            return []

        events: List[SecurityEvent] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            event = self.parse_line(line)
            if event:
                events.append(event)
        return events

    def parse_line(self, line: str) -> SecurityEvent | None:
        if match := self.FAILED_SSH_PATTERN.search(line):
            ip = match.group(1)
            return SecurityEvent(
                event_type="FAILED_SSH_LOGIN",
                severity=25,
                source_ip=ip,
                description=f"Failed SSH login attempt detected from {ip}.",
                mitigation="Enforce SSH key authentication and rate-limit login attempts.",
            )
        if match := self.PORT_SCAN_PATTERN.search(line):
            ip = match.group(1)
            return SecurityEvent(
                event_type="PORT_SCAN",
                severity=30,
                source_ip=ip,
                description=f"Port scan activity detected from {ip}.",
                mitigation="Review active firewall rules and block suspicious external IPs.",
            )
        if self.INTEGRITY_PATTERN.search(line):
            return SecurityEvent(
                event_type="CONFIG_HASH_MISMATCH",
                severity=40,
                source_ip="localhost",
                description="Configuration file integrity mismatch detected.",
                mitigation="Audit file permissions and verify configuration checksums.",
            )
        return None

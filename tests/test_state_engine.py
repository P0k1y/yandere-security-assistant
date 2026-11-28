import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from simulator import SecurityEvent
from state_engine import StateEngine


class TestStateEngine(unittest.TestCase):
    def test_initial_state_is_calm(self) -> None:
        engine = StateEngine()
        self.assertEqual(engine.state, "CALM")
        self.assertEqual(engine.score, 10)

    def test_escalates_to_alert_and_overprotective(self) -> None:
        engine = StateEngine(cooldown_seconds=0)
        high_event = SecurityEvent(
            event_type="CONFIG_HASH_MISMATCH",
            severity=40,
            source_ip="localhost",
            description="Test mismatch",
            mitigation="Check config",
        )
        engine.process_event(high_event)
        self.assertEqual(engine.state, "ALERT")

        engine.process_event(high_event)
        self.assertEqual(engine.state, "OVERPROTECTIVE")


if __name__ == "__main__":
    unittest.main()

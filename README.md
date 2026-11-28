# 🛡️ Yandere Security Assistant

> **An interactive Python security monitoring assistant featuring simulated security event logs, dynamic threat scoring, and a protective character persona.**

---

## 📌 Problem & Background

Conventional system logs and security alerts are often dry, monotonous lines of text that are easy to overlook. At the same time, building a security monitoring tool requires an **ethical and privacy-respecting approach**—focusing on system security indicators (such as repeated failed logins or port scanning) rather than spying on personal user activity.

## 💡 Solution

**Yandere Security Assistant** bridges cybersecurity fundamentals with engaging, persona-driven feedback through a modular architecture:

1. **Event Watcher & Simulator (`watcher.py` / `simulator.py`):** Reads or simulates security events (such as brute-force login attempts, configuration file changes, and port scans).
2. **Alert State Engine (`state_engine.py`):** Dynamically calculates a threat score (`0–100`) with cooldown handling and maps character states across three levels:
   - 🟢 **Calm (`0–30`):** System operating normally with no active threats.
   - 🟡 **Alert (`31–70`):** Suspicious activity or anomalous access attempts detected.
   - 🔴 **Overprotective (`71–100`):** Repeated threats detected; the character delivers firm warnings alongside defensive recommendations.
3. **Persona AI Engine (`persona_ai.py`):** Generates responses in an overprotective yandere security-assistant style, backed by a rule-based fallback so it still works offline or without an API key.
4. **Desktop UI (`ui.py`):** Displays character expressions, the threat score meter, event summaries, and actionable mitigation steps.

---

## 🎯 Outcome & Preview

*(Add an application screenshot or terminal preview here once the MVP runs)*

```text
[STATUS: OVERPROTECTIVE | ALERT SCORE: 82/100]
Event Detected : Repeated SSH failed login attempts (5x from 192.168.1.45)
Assistant      : "Someone tried to break into your system without permission again... Don't worry, I've already flagged their IP. Block the source or enable fail2ban right now!"

<div align="center">

# 🛡️ Yandere Security Assistant

**An interactive Python security monitoring simulator with dynamic threat scoring, log parsing, and a protective character persona.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![UI](https://img.shields.io/badge/UI-Tkinter%20%2B%20Pillow-4B8BBE?style=flat-square)](https://docs.python.org/3/library/tkinter.html)
[![Tests](https://img.shields.io/badge/Tests-unittest-2E7D32?style=flat-square)](tests/test_state_engine.py)
[![Ethics](https://img.shields.io/badge/Design-Ethical%20%26%20Offline--Ready-c62828?style=flat-square)](#security--ethical-design)

[Problem & Solution](#problem--solution) • [Directory Guide & Workflow](#directory-guide--workflow) • [Architecture](#architecture) • [Troubleshooting](#troubleshooting) • [Getting Started](#getting-started)

</div>

---

## Problem & Solution

### 1. Problem: Dry Logs vs. Invasive Monitoring
* **Alert Fatigue from Plain Logs:** Standard authentication and firewall logs (e.g., `sshd` failed attempts or port scan entries) are dense lines of text that users easily ignore until an incident escalates.
* **Privacy & Ethics Boundaries:** Many desktop monitoring concepts cross ethical lines by capturing keystrokes, screens, or personal user behavior instead of focusing on defensive system indicators.
* **Fragile API-Only Assistants:** Security tools that rely strictly on external cloud LLM APIs break when offline or when no API key is configured.

### 2. Solution: Modular, Ethical, Persona-Driven Defense
* **Actionable Character Feedback (`state_engine.py` + `persona_ai.py`):** Converts security events into a dynamic `0–100` threat score with three clear escalation states (`CALM`, `ALERT`, `OVERPROTECTIVE`) paired with concrete defensive recommendations (e.g., enabling `fail2ban`, enforcing SSH keys, or auditing firewall rules).
* **Safe Simulation & Log Fixtures (`simulator.py` + `watcher.py`):** Evaluates detection logic against synthetic events and `data/sample_auth.log` without touching personal files or performing invasive tracking.
* **Offline-First Resilience:** Uses deterministic rule-based persona responses by default so the assistant works out-of-the-box without external network dependencies.

---

## Directory Guide & Workflow

Each directory in this repository isolates a specific responsibility so you can extend assets, logs, core logic, or UI independently without breaking other parts of the project:

```text
yandere-security-assistant/
├── .env.example              # Safe template for optional environment variables
├── .gitignore                # Blocks .env, venv/, __pycache__, and runtime logs from Git
├── README.md                 # Project case study, directory guide, and usage docs
├── requirements.txt          # Minimal Python dependencies (python-dotenv, Pillow)
├── assets/
│   └── sprites/              # Character expression PNGs (calm.png, alert.png, overprotective.png)
├── data/
│   └── sample_auth.log       # Sample authentication, firewall, and file-integrity log lines
├── src/
│   ├── main.py               # Entry point that initializes the Tkinter root window
│   ├── simulator.py          # Synthetic security event definitions and random event generator
│   ├── watcher.py            # Regex-based log parser converting log lines into SecurityEvent objects
│   ├── state_engine.py       # Threat score (0-100), state thresholds, cooldowns, and recovery logic
│   ├── persona_ai.py         # Character dialogue generator with offline rule-based fallback
│   └── ui.py                 # Desktop GUI layout, controls, progress bar, and view refresh logic
└── tests/
    └── test_state_engine.py  # Automated unit tests for scoring and state escalation  
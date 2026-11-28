import tkinter as tk
from tkinter import ttk
from pathlib import Path

from simulator import SecuritySimulator
from state_engine import StateEngine
from persona_ai import PersonaEngine
from watcher import LogWatcher


STATE_COLORS = {
    "CALM": "#2e7d32",
    "ALERT": "#ed6c02",
    "OVERPROTECTIVE": "#c62828",
}

STATE_EMOTICONS = {
    "CALM": "( ^_^ )",
    "ALERT": "( O_O; )",
    "OVERPROTECTIVE": "( >_< )🔪🛡️",
}


class SecurityAssistantApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Yandere Security Assistant - MVP")
        self.root.geometry("640x480")
        self.root.resizable(False, False)

        self.simulator = SecuritySimulator()
        self.engine = StateEngine(cooldown_seconds=0.5)
        self.persona = PersonaEngine()
        self.watcher = LogWatcher()

        self._build_ui()

    def _build_ui(self) -> None:
        main_frame = ttk.Frame(self.root, padding=16)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Header & Character Card
        self.status_label = tk.Label(
            main_frame,
            text="STATE: CALM | SCORE: 10/100",
            font=("Segoe UI", 12, "bold"),
            fg="white",
            bg=STATE_COLORS["CALM"],
            pady=8,
        )
        self.status_label.pack(fill=tk.X)

        self.avatar_label = tk.Label(
            main_frame,
            text=STATE_EMOTICONS["CALM"],
            font=("Consolas", 28, "bold"),
            pady=16,
        )
        self.avatar_label.pack()

        self.score_bar = ttk.Progressbar(main_frame, maximum=100, value=10)
        self.score_bar.pack(fill=tk.X, pady=(0, 12))

        # Dialogue Box
        dialogue_frame = ttk.LabelFrame(main_frame, text="Assistant Dialogue", padding=10)
        dialogue_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 12))

        self.dialogue_text = tk.Text(
            dialogue_frame, height=6, wrap=tk.WORD, font=("Segoe UI", 10), state=tk.DISABLED
        )
        self.dialogue_text.pack(fill=tk.BOTH, expand=True)
        self._set_dialogue("System initialized. Watching over your workstation~")

        # Control Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X)

        ttk.Button(
            btn_frame,
            text="Simulate Random Event",
            command=self.trigger_random_event,
        ).pack(side=tk.LEFT, padx=(0, 6))

        ttk.Button(
            btn_frame,
            text="Replay Sample Log",
            command=self.replay_sample_log,
        ).pack(side=tk.LEFT, padx=(0, 6))

        ttk.Button(
            btn_frame,
            text="Reassure / Calm Down",
            command=self.calm_assistant,
        ).pack(side=tk.RIGHT)

    def _set_dialogue(self, message: str) -> None:
        self.dialogue_text.config(state=tk.NORMAL)
        self.dialogue_text.delete("1.0", tk.END)
        self.dialogue_text.insert(tk.END, message)
        self.dialogue_text.config(state=tk.DISABLED)

    def _refresh_view(self, state: str, score: int, dialogue: str) -> None:
        self.status_label.config(
            text=f"STATE: {state} | SCORE: {score}/100",
            bg=STATE_COLORS.get(state, "#333333"),
        )
        self.avatar_label.config(text=STATE_EMOTICONS.get(state, "( ^_^ )"))
        self.score_bar["value"] = score
        self._set_dialogue(dialogue)

    def trigger_random_event(self) -> None:
        event = self.simulator.get_random_event()
        result = self.engine.process_event(event, bypass_cooldown=True)
        reply = self.persona.generate_response(result["state"], result["score"], event)
        self._refresh_view(result["state"], result["score"], f"[{event.timestamp}] {reply}")

    def replay_sample_log(self) -> None:
        log_path = Path(__file__).resolve().parent.parent / "data" / "sample_auth.log"
        events = self.watcher.parse_log_file(log_path)
        if not events:
            self._set_dialogue("No sample log events found in data/sample_auth.log.")
            return
        last_result = None
        last_event = events[-1]
        for ev in events:
            last_result = self.engine.process_event(ev, bypass_cooldown=True)
        if last_result:
            reply = self.persona.generate_response(
                last_result["state"], last_result["score"], last_event
            )
            self._refresh_view(
                last_result["state"],
                last_result["score"],
                f"Parsed {len(events)} events from sample_auth.log.\n\n{reply}",
            )

    def calm_assistant(self) -> None:
        result = self.engine.calm_down(25)
        self._refresh_view(
            result["state"],
            result["score"],
            "Hmph... okay, I verified the firewall rules. I'll calm down a little.",
        )
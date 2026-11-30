import os
import tkinter as tk
from state_engine import StateEngine
from watcher import LogWatcher
from persona_ai import PersonaEngine
from ui import YanderePopupUI


class SecurityDaemon:
    def __init__(self, log_path: str = "data/sample_auth.log", interval_ms: int = 3000):
        self.log_path = log_path
        self.interval_ms = interval_ms
        self.last_position = 0

        # Inisialisasi komponen inti
        self.engine = StateEngine()
        self.watcher = LogWatcher()
        self.persona = PersonaEngine()

        # Inisialisasi UI dalam mode tersembunyi
        self.root = tk.Tk()
        self.ui = YanderePopupUI(self.root, self.engine, self.persona)

        # Mulai dari posisi akhir file log agar log lama tidak memicu spam saat startup
        if os.path.exists(self.log_path):
            self.last_position = os.path.getsize(self.log_path)

    def poll_logs(self):
        """Cek baris baru di file log secara berkala tanpa membebani CPU/RAM."""
        if os.path.exists(self.log_path):
            current_size = os.path.getsize(self.log_path)

            # Jika file log ter-reset / terpotong, mulai dari awal
            if current_size < self.last_position:
                self.last_position = 0

            if current_size > self.last_position:
                with open(self.log_path, "r", encoding="utf-8", errors="ignore") as f:
                    f.seek(self.last_position)
                    new_lines = f.readlines()
                    self.last_position = f.tell()

                for line in new_lines:
                    event = self.watcher.parse_line(line)
                    if event:
                        self.engine.process_event(event)

                        # Munculkan karakter HANYA jika status ALERT atau OVERPROTECTIVE
                        if self.engine.state in ("ALERT", "OVERPROTECTIVE"):
                            reply = self.persona.generate_response(self.engine.state, self.engine.score, event)
                            self.ui.show_alert(event, reply)

        # Jadwalkan pengecekan berikutnya (non-blocking & hemat RAM)
        self.root.after(self.interval_ms, self.poll_logs)

    def run(self):
        print("[Daemon] Yandere Security Assistant berjalan di latar belakang...")
        print(f"[Daemon] Memantau: {self.log_path} (interval {self.interval_ms / 1000} detik)")
        self.poll_logs()
        self.root.mainloop()


if __name__ == "__main__":
    daemon = SecurityDaemon()
    daemon.run()

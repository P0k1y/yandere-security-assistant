import tkinter as tk
from tkinter import ttk
from datetime import datetime


class YanderePopupUI:
    def __init__(self, root: tk.Tk, state_engine, persona_ai):
        self.root = root
        self.engine = state_engine
        self.persona = persona_ai

        self.root.title("Yandere Security Assistant")
        self.root.geometry("420x250")
        self.root.resizable(False, False)
        self.root.attributes("-topmost", True)  # Selalu muncul di atas jendela lain

        # Posisikan di pojok kanan bawah layar
        self._position_bottom_right()

        # Jika user klik tombol X pada jendela, sembunyikan saja (jangan matikan daemon)
        self.root.protocol("WM_DELETE_WINDOW", self.hide_popup)

        self._build_widgets()

        # Mulai dalam kondisi tersembunyi di background
        self.hide_popup()

    def _position_bottom_right(self):
        self.root.update_idletasks()
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = screen_w - 440
        y = screen_h - 310
        self.root.geometry(f"420x250+{x}+{y}")

    def _build_widgets(self):
        # Banner status atas
        self.banner = tk.Label(
            self.root,
            text="STATE: CALM | SCORE: 0/100",
            font=("Sans", 10, "bold"),
            fg="white",
            bg="#2e7d32",
            pady=6,
        )
        self.banner.pack(fill="x")

        # Ekspresi karakter
        self.face_label = tk.Label(
            self.root,
            text="(  ^_^  )",
            font=("Monospace", 20, "bold"),
            pady=6,
        )
        self.face_label.pack()

        # Progress bar ancaman
        self.progress = ttk.Progressbar(
            self.root, orient="horizontal", length=380, mode="determinate", maximum=100
        )
        self.progress.pack(pady=4)

        # Kotak dialog peringatan
        self.dialogue_text = tk.Text(
            self.root, height=4, width=48, wrap="word", font=("Sans", 9), state="disabled"
        )
        self.dialogue_text.pack(padx=12, pady=6)

        # Tombol aksi
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill="x", padx=12, pady=4)

        tk.Button(
            btn_frame,
            text="Reassure / Calm Down",
            command=self.on_reassure,
            bg="#e0e0e0",
        ).pack(side="left")

        tk.Button(
            btn_frame,
            text="Hide to Background",
            command=self.hide_popup,
        ).pack(side="right")

    def show_alert(self, event, message: str):
        """Perbarui tampilan pop-up dan munculkan ke layar."""
        state = self.engine.state
        score = self.engine.score

        colors = {
            "CALM": ("#2e7d32", "(  ^_^  )"),
            "ALERT": ("#ed6c02", "(  Ò_Ó  )"),
            "OVERPROTECTIVE": ("#c62828", "(  >_<  )🔪🛡️"),
        }
        bg_color, face = colors.get(state, ("#2e7d32", "(  ^_^  )"))

        self.banner.config(text=f"STATE: {state} | SCORE: {score}/100", bg=bg_color)
        self.face_label.config(text=face)
        self.progress["value"] = score

        timestamp = datetime.now().strftime("%H:%M:%S")
        full_msg = f"[{timestamp}] {message}"

        self.dialogue_text.config(state="normal")
        self.dialogue_text.delete("1.0", tk.END)
        self.dialogue_text.insert(tk.END, full_msg)
        self.dialogue_text.config(state="disabled")

        # Munculkan jendela jika sebelumnya tersembunyi
        if self.root.state() == "withdrawn":
            self._position_bottom_right()
            self.root.deiconify()
            self.root.lift()

    def hide_popup(self):
        """Sembunyikan jendela ke background tanpa menghentikan proses pemantauan."""
        self.root.withdraw()

    def on_reassure(self):
        """Turunkan skor ancaman saat user sudah mengecek keadaan, lalu sembunyikan."""
        self.engine.calm_down(25)
        if self.engine.state == "CALM":
            self.hide_popup()
        else:
            # Jika masih ALERT, perbarui skor di layar saja
            self.banner.config(text=f"STATE: {self.engine.state} | SCORE: {self.engine.score}/100")
            self.progress["value"] = self.engine.score

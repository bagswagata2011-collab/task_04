import tkinter as tk
from datetime import datetime

LOG_FILE = "session_activity.log"

class SessionLogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Session Activity Logger")
        self.root.geometry("450x300")

        self.active = False
        self.key_count = 0
        self.start_time = None

        self.create_ui()
        self.root.bind("<KeyPress>", self.track_key)

    def create_ui(self):
        tk.Label(
            self.root,
            text="Session Activity Logger",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        tk.Button(
            self.root,
            text="Start Session",
            width=20,
            command=self.start_session
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="End Session",
            width=20,
            command=self.end_session
        ).pack(pady=5)

        self.status = tk.Label(
            self.root,
            text="Status: Idle",
            fg="blue"
        )
        self.status.pack(pady=15)

        self.counter = tk.Label(
            self.root,
            text="Keys Pressed: 0",
            font=("Arial", 12)
        )
        self.counter.pack()

    def start_session(self):
        if not self.active:
            self.active = True
            self.key_count = 0
            self.start_time = datetime.now()

            with open(LOG_FILE, "a") as file:
                file.write(f"\n=== SESSION START: {self.start_time} ===\n")

            self.status.config(text="Status: Session Active", fg="green")

    def end_session(self):
        if self.active:
            end_time = datetime.now()
            duration = (end_time - self.start_time).seconds

            with open(LOG_FILE, "a") as file:
                file.write(f"Total Keys: {self.key_count}\n")
                file.write(f"Duration: {duration} seconds\n")
                file.write(f"=== SESSION END: {end_time} ===\n")

            self.status.config(text="Status: Session Ended", fg="red")
            self.active = False

    def track_key(self, event):
        if self.active:
            self.key_count += 1
            self.counter.config(text=f"Keys Pressed: {self.key_count}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SessionLogger(root)
    root.mainloop()
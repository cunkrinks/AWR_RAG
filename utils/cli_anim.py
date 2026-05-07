# utils/cli_anim.py
# AWR‑RAG v2 — CLI Animation Module
# ---------------------------------
# Spinner animasi + ikon status untuk CLI modern.
# Mode animasi: ON (default)

import sys
import time
import itertools
import threading


class Spinner:
    def __init__(self, text: str):
        self.text = text
        self.spinner = itertools.cycle(["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"])
        self.running = False
        self.thread = None

    def _spin(self):
        while self.running:
            sys.stdout.write(f"\r{next(self.spinner)} {self.text}")
            sys.stdout.flush()
            time.sleep(0.08)

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._spin)
        self.thread.start()

    def done(self, final_text=None):
        self.running = False
        if self.thread:
            self.thread.join()
        msg = final_text if final_text else self.text
        sys.stdout.write(f"\r✔ {msg}\n")
        sys.stdout.flush()

    def fail(self, final_text=None):
        self.running = False
        if self.thread:
            self.thread.join()
        msg = final_text if final_text else self.text
        sys.stdout.write(f"\r✖ {msg}\n")
        sys.stdout.flush()


def info(msg: str):
    sys.stdout.write(f"ℹ {msg}\n")
    sys.stdout.flush()


def warn(msg: str):
    sys.stdout.write(f"⚠ {msg}\n")
    sys.stdout.flush()
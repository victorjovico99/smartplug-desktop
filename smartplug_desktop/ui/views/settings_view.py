from tkinter import ttk


class SettingsView(ttk.Frame):
    """Placeholder settings tab."""

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent, padding=16)
        ttk.Label(self, text="Settings", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(self, text="App and backend configuration options will live here.").pack(anchor="w", pady=(8, 0))


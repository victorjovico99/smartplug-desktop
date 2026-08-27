from tkinter import ttk


class DevicesView(ttk.Frame):
    """Placeholder devices tab."""

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent, padding=16)
        ttk.Label(self, text="Devices", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(self, text="Connected smartplug devices will be listed here.").pack(anchor="w", pady=(8, 0))


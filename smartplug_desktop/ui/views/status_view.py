from tkinter import ttk


class StatusView(ttk.Frame):
    """Placeholder status tab."""

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent, padding=16)
        ttk.Label(self, text="Status", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(self, text="System and plug status will appear here.").pack(anchor="w", pady=(8, 0))


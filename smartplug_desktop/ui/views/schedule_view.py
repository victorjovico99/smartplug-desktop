from tkinter import ttk


class ScheduleView(ttk.Frame):
    """Placeholder schedule tab."""

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent, padding=16)
        ttk.Label(self, text="Schedule", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(self, text="Automation schedules and timers will be managed here.").pack(anchor="w", pady=(8, 0))


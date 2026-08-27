from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from smartplug_desktop.services.dashboard_repository import DashboardRepository
from smartplug_desktop.services.models import DashboardState


class MainWindow:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Smartplug Dashboard")
        self.root.geometry("1280x800")
        self.root.configure(background="#111827")
        self.repository = DashboardRepository()
        self.state = self.repository.load()
        self._build_layout()

    def _build_layout(self) -> None:
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.container = ttk.Frame(self.root, padding=16)
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.columnconfigure(0, weight=1)
        self.container.rowconfigure(1, weight=1)

        header = ttk.Frame(self.container)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        ttk.Label(header, text="Smartplug Dashboard", font=("Segoe UI", 20, "bold")).pack(side="left")
        ttk.Label(header, text="Svep mellan sidorna", font=("Segoe UI", 10)).pack(side="right")

        self.pages = ttk.Notebook(self.container)
        self.pages.grid(row=1, column=0, sticky="nsew")

        self.pages.add(self._build_home_page(self.pages), text="Hem")
        self.pages.add(self._build_devices_page(self.pages), text="Enheter")
        self.pages.add(self._build_schedule_page(self.pages), text="Schema")
        self.pages.add(self._build_settings_page(self.pages), text="Inställningar")

    def _card(self, parent: ttk.Frame, title: str, value: str, detail: str = "") -> ttk.Frame:
        frame = ttk.Frame(parent, padding=12)
        ttk.Label(frame, text=title, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        ttk.Label(frame, text=value, font=("Segoe UI", 18)).pack(anchor="w", pady=(4, 0))
        if detail:
            ttk.Label(frame, text=detail, font=("Segoe UI", 9)).pack(anchor="w", pady=(2, 0))
        return frame

    def _build_home_page(self, parent: ttk.Notebook) -> ttk.Frame:
        frame = ttk.Frame(parent, padding=12)
        frame.columnconfigure((0, 1), weight=1)

        charging = self.state.charging
        temperature = self.state.temperature

        self._card(frame, "Status", charging.status.upper(), f"Effekt: {charging.current_power_w or 0} W").grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=(0, 8))
        self._card(frame, "SOC", f"{charging.soc or 0} %", f"Nästa start: {charging.next_start or '-'}").grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=(0, 8))
        self._card(frame, "Temperatur", f"{temperature.current if temperature and temperature.current is not None else '-'} °C", f"Mål: {temperature.target if temperature and temperature.target is not None else '-'} °C").grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        self._card(frame, "Laddschema", f"{len(self.state.schedule)} fönster", f"Stop: {charging.next_stop or '-'}").grid(row=1, column=1, sticky="nsew", padx=(8, 0))
        return frame

    def _build_devices_page(self, parent: ttk.Notebook) -> ttk.Frame:
        frame = ttk.Frame(parent, padding=12)
        columns = ("namn", "typ", "rum", "status", "läge")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=12)
        for col, text in zip(columns, ["Namn", "Typ", "Rum", "Online", "Läge"]):
            tree.heading(col, text=text)
            tree.column(col, width=160)
        for device in self.state.devices:
            tree.insert("", "end", values=(device.name, device.device_type, device.room or "-", "Ja" if device.online else "Nej", device.power_state))
        tree.pack(fill="both", expand=True)
        return frame

    def _build_schedule_page(self, parent: ttk.Notebook) -> ttk.Frame:
        frame = ttk.Frame(parent, padding=12)
        ttk.Label(frame, text="Nästa laddfönster", font=("Segoe UI", 14, "bold")).pack(anchor="w")
        for window in self.state.schedule:
            ttk.Label(frame, text=f"{window.start} - {window.end}  |  {window.price or 0:.2f} kr/kWh").pack(anchor="w", pady=2)
        ttk.Label(frame, text="Redigering kommer här.", font=("Segoe UI", 10)).pack(anchor="w", pady=(12, 0))
        return frame

    def _build_settings_page(self, parent: ttk.Notebook) -> ttk.Frame:
        frame = ttk.Frame(parent, padding=12)
        config = ttk.LabelFrame(frame, text="Laddning", padding=12)
        config.pack(fill="x", pady=(0, 12))
        ttk.Label(config, text=f"Börvärde: {0.30:.2f} kr/kWh").pack(anchor="w")
        ttk.Label(config, text=f"Minsta laddtid: {1} h").pack(anchor="w")
        ttk.Label(config, text=f"Max laddtid: {5} h").pack(anchor="w")
        ttk.Label(config, text=f"Planering: {14:02d}:{0:02d}").pack(anchor="w")

        integrations = ttk.LabelFrame(frame, text="Integrationer", padding=12)
        integrations.pack(fill="x")
        ttk.Label(integrations, text="Tado: avstängd / ingen konfiguration").pack(anchor="w")
        ttk.Label(integrations, text="Apple Calendar: avstängd / ingen konfiguration").pack(anchor="w")
        return frame

    def run(self) -> None:
        self.root.mainloop()


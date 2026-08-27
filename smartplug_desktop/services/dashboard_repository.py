from __future__ import annotations

from dataclasses import dataclass

from smartplug_desktop.services.models import CalendarEvent, ChargingStatus, ChargingWindow, DashboardState, Device, TemperatureReading


@dataclass
class DashboardRepository:
    def load(self) -> DashboardState:
        charging = ChargingStatus(
            status="ok",
            soc=62,
            next_start="07:00",
            next_stop="09:00",
            current_power_w=0,
            active_window=ChargingWindow(start="07:00", end="09:00", price=0.24),
        )
        devices = [
            Device(name="Taklampa", device_type="tuya", online=True, power_state="on", room="Vardagsrum"),
            Device(name="Golvlampa", device_type="tuya", online=False, power_state="off", room="Sovrum"),
            Device(name="Entrékamera", device_type="tapo", online=True, power_state="streaming", room="Hall"),
        ]
        temperature = TemperatureReading(current=21.5, target=22.0, updated_at="nu")
        events = [
            CalendarEvent(title="Skola", start="07:30", end="15:00"),
            CalendarEvent(title="Hem", start="17:00", end="23:00"),
        ]
        schedule = [
            ChargingWindow(start="07:00", end="08:00", price=0.22),
            ChargingWindow(start="12:00", end="13:00", price=0.18),
            ChargingWindow(start="19:00", end="20:00", price=0.29),
        ]
        return DashboardState(
            charging=charging,
            devices=devices,
            temperature=temperature,
            calendar_events=events,
            schedule=schedule,
        )


from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class ChargingWindow:
    start: str
    end: str
    price: float | None = None


@dataclass(frozen=True)
class ChargingStatus:
    status: str
    soc: int | None = None
    next_start: str | None = None
    next_stop: str | None = None
    current_power_w: int | None = None
    active_window: ChargingWindow | None = None


@dataclass(frozen=True)
class Device:
    name: str
    device_type: str
    online: bool
    power_state: str
    room: str | None = None


@dataclass(frozen=True)
class TemperatureReading:
    current: float | None
    target: float | None
    updated_at: str | None = None
    error: str | None = None


@dataclass(frozen=True)
class CalendarEvent:
    title: str
    start: str
    end: str


@dataclass(frozen=True)
class DashboardState:
    charging: ChargingStatus
    devices: list[Device] = field(default_factory=list)
    temperature: TemperatureReading | None = None
    calendar_events: list[CalendarEvent] = field(default_factory=list)
    schedule: list[ChargingWindow] = field(default_factory=list)
    error: str | None = None


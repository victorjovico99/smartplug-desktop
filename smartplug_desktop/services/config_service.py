from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    backend_base_url: str
    request_timeout_seconds: int
    target_price: float
    minimum_hours: int
    maximum_hours: int
    planning_hour: int
    planning_minute: int
    tado_base_url: str
    apple_calendar_url: str
    tado_enabled: bool
    apple_calendar_enabled: bool


DEFAULT_CONFIG = AppConfig(
    backend_base_url="http://127.0.0.1:5000",
    request_timeout_seconds=5,
    target_price=0.30,
    minimum_hours=1,
    maximum_hours=5,
    planning_hour=14,
    planning_minute=0,
    tado_base_url="",
    apple_calendar_url="",
    tado_enabled=False,
    apple_calendar_enabled=False,
)


def load_config(config_path: Path | None = None) -> AppConfig:
    if config_path is None:
        return DEFAULT_CONFIG

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)

    backend_base_url = str(payload.get("backend_base_url", "")).strip()
    if not backend_base_url:
        raise ValueError("Invalid config: 'backend_base_url' must be a non-empty string.")

    timeout_value = payload.get("request_timeout_seconds", DEFAULT_CONFIG.request_timeout_seconds)
    if not isinstance(timeout_value, int) or timeout_value <= 0:
        raise ValueError("Invalid config: 'request_timeout_seconds' must be a positive integer.")

    target_price = payload.get("target_price", DEFAULT_CONFIG.target_price)
    if not isinstance(target_price, (int, float)):
        raise ValueError("Invalid config: 'target_price' must be numeric.")

    minimum_hours = payload.get("minimum_hours", DEFAULT_CONFIG.minimum_hours)
    maximum_hours = payload.get("maximum_hours", DEFAULT_CONFIG.maximum_hours)
    planning_hour = payload.get("planning_hour", DEFAULT_CONFIG.planning_hour)
    planning_minute = payload.get("planning_minute", DEFAULT_CONFIG.planning_minute)
    if not all(isinstance(value, int) for value in [minimum_hours, maximum_hours, planning_hour, planning_minute]):
        raise ValueError("Invalid config: hour and minute fields must be integers.")

    tado_base_url = str(payload.get("tado_base_url", "")).strip()
    apple_calendar_url = str(payload.get("apple_calendar_url", "")).strip()
    tado_enabled = bool(payload.get("tado_enabled", False))
    apple_calendar_enabled = bool(payload.get("apple_calendar_enabled", False))

    return AppConfig(
        backend_base_url=backend_base_url,
        request_timeout_seconds=timeout_value,
        target_price=float(target_price),
        minimum_hours=minimum_hours,
        maximum_hours=maximum_hours,
        planning_hour=planning_hour,
        planning_minute=planning_minute,
        tado_base_url=tado_base_url,
        apple_calendar_url=apple_calendar_url,
        tado_enabled=tado_enabled,
        apple_calendar_enabled=apple_calendar_enabled,
    )

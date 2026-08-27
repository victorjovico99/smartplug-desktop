from __future__ import annotations

from dataclasses import dataclass

import requests

from smartplug_desktop.services.config_service import AppConfig


@dataclass
class BackendClient:
    config: AppConfig

    def healthcheck(self) -> dict:
        response = requests.get(
            f"{self.config.backend_base_url.rstrip('/')}/health",
            timeout=self.config.request_timeout_seconds,
        )
        response.raise_for_status()
        return response.json()


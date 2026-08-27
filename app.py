from __future__ import annotations

from pathlib import Path
import os

from smartplug_desktop.services.config_service import load_config
from smartplug_desktop.ui.headless import HeadlessDashboard
from smartplug_desktop.ui.main_window import MainWindow


def load_app_config() -> object:
    config_path = Path("config.json")
    if config_path.exists():
        return load_config(config_path)
    return load_config()


def main() -> None:
    load_app_config()
    if os.environ.get("DISPLAY", "") == "":
        app = HeadlessDashboard()
        app.run()
        return
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()

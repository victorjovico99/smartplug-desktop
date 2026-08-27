# Smartplug Desktop

Minimal Tkinter-based desktop dashboard for Smartplug, intended to mirror the Pi charging logic locally.

## Project structure

```text
smartplug_desktop/
  services/
    config_service.py
    models.py
    dashboard_repository.py
    backend_client.py
  ui/
    main_window.py
    views/
      status_view.py
      devices_view.py
      settings_view.py
      schedule_view.py
app.py
requirements.txt
```

## Requirements

- Python 3.10+
- Tkinter (usually included with standard Python installations)

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

## Optional config

If `config.json` exists in the project root, it is loaded at startup.

Example:

```json
{
  "backend_base_url": "http://127.0.0.1:5000",
  "request_timeout_seconds": 5,
  "target_price": 0.3,
  "minimum_hours": 1,
  "maximum_hours": 5,
  "planning_hour": 14,
  "planning_minute": 0,
  "tado_base_url": "",
  "apple_calendar_url": "",
  "tado_enabled": false,
  "apple_calendar_enabled": false
}
```

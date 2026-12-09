# AutoAccept.LoLClient

A lightweight Python desktop automation utility that detects the League of Legends match acceptance prompt through image matching and sends a mouse click when the reference image is found.

## Overview

AutoAccept.LoLClient uses screen image recognition to locate a user-provided screenshot of the **Accept** button. It runs two monitoring tasks concurrently:

- **Screen watcher:** searches for the reference image and clicks its center when detected.
- **Game process watcher:** monitors for `League of Legends.exe` and stops the automation when the in-game process appears.

The application demonstrates image-based UI detection, process monitoring, and multithreading.

## Features

- Image-based UI element detection with configurable confidence.
- Automated mouse interaction through PyAutoGUI.
- Concurrent screen and process monitoring.
- Graceful shutdown using a shared threading event.
- Console logging for runtime visibility.
- PyAutoGUI failsafe enabled.

## Requirements

- Windows
- Python 3.10 or later
- A visible desktop session
- A custom `accept.png` reference image

## Installation

1. Install Python from https://www.python.org/downloads/
2. Download or clone this repository.
3. Run `install_dependencies.bat`.

Alternatively:

```bash
py -m pip install -r requirements.txt
```

## Configuration

The application expects `accept.png` in the same directory as `main.py`.

1. When the match acceptance prompt is visible, capture only the **Accept** button area.
2. Save the screenshot as `accept.png`.
3. Place it beside `main.py`.

Image matching confidence is configured in `main.py`:

```python
IMAGE_CONFIDENCE = 0.70
```

A higher value requires a closer visual match. A lower value may increase false detections.

## Usage

Run:

```bash
py main.py
```

Or double-click `run.bat`.

Press `Ctrl+C` in the console to stop the application. Moving the mouse to a screen corner also triggers PyAutoGUI's failsafe.

## Project Structure

```text
AutoAccept.LoLClient/
├── main.py
├── requirements.txt
├── install_dependencies.bat
├── run.bat
├── accept.png              # User-provided reference image (not included)
├── README.md
└── .gitignore
```

## Technical Notes

- OpenCV enables the `confidence` parameter used by PyAutoGUI image matching.
- The process monitor checks for `League of Legends.exe`, expected to appear when the in-game client starts. Process names can vary by environment.
- Screen matching can be affected by display scaling, resolution, UI changes, and visual differences in the reference image.

## Disclaimer

This is an independent automation project and is not affiliated with, endorsed by, or sponsored by Riot Games. Automation may be subject to the game's terms, policies, and enforcement systems. Users are responsible for reviewing and complying with applicable rules.

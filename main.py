"""
AutoAccept.LoLClient
Screen-based match acceptance automation for League of Legends.

The application looks for a user-provided accept.png reference image.
When the game process starts, monitoring stops automatically.
"""

import logging
import threading
from pathlib import Path

import psutil
import pyautogui


APP_DIR = Path(__file__).resolve().parent
ACCEPT_IMAGE = APP_DIR / "accept.png"

IMAGE_CONFIDENCE = 0.70
SCAN_INTERVAL_SECONDS = 1.0
CLICK_COOLDOWN_SECONDS = 7.0
PROCESS_CHECK_INTERVAL_SECONDS = 1.0
GAME_PROCESS_NAME = "League of Legends.exe"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("AutoAccept.LoLClient")

# Move the mouse to a screen corner to trigger PyAutoGUI's emergency stop.
pyautogui.FAILSAFE = True


def is_game_running() -> bool:
    """Return True when the in-game League of Legends process is detected."""
    for process in psutil.process_iter(["name"]):
        try:
            process_name = process.info.get("name") or ""
            if process_name.casefold() == GAME_PROCESS_NAME.casefold():
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return False


def watch_for_accept(stop_event: threading.Event) -> None:
    """Find the reference image and click its center when it appears."""
    logger.info("Searching for the Accept button...")

    while not stop_event.is_set():
        try:
            button_location = pyautogui.locateOnScreen(
                str(ACCEPT_IMAGE),
                confidence=IMAGE_CONFIDENCE,
            )

            if button_location is not None:
                button_center = pyautogui.center(button_location)
                logger.info("Accept button detected. Clicking...")
                pyautogui.click(button_center)
                logger.info(
                    "Click sent. Waiting %.1f seconds before the next scan.",
                    CLICK_COOLDOWN_SECONDS,
                )
                stop_event.wait(CLICK_COOLDOWN_SECONDS)
            else:
                stop_event.wait(SCAN_INTERVAL_SECONDS)

        except Exception:
            logger.exception("An error occurred during screen detection.")
            stop_event.wait(SCAN_INTERVAL_SECONDS)


def watch_game_process(stop_event: threading.Event) -> None:
    """Stop the automation when the in-game process becomes available."""
    logger.info("Monitoring the League of Legends game process...")

    while not stop_event.is_set():
        if is_game_running():
            logger.info("%s detected. Stopping automation.", GAME_PROCESS_NAME)
            stop_event.set()
            return
        stop_event.wait(PROCESS_CHECK_INTERVAL_SECONDS)


def main() -> None:
    if not ACCEPT_IMAGE.is_file():
        logger.error(
            "Reference image not found: %s. "
            "Create accept.png and place it next to main.py.",
            ACCEPT_IMAGE.name,
        )
        raise SystemExit(1)

    logger.info("AutoAccept.LoLClient started.")
    logger.info("Press Ctrl+C to stop. PyAutoGUI failsafe is enabled.")

    stop_event = threading.Event()
    accept_thread = threading.Thread(
        target=watch_for_accept,
        args=(stop_event,),
        name="AcceptButtonWatcher",
    )
    process_thread = threading.Thread(
        target=watch_game_process,
        args=(stop_event,),
        name="GameProcessWatcher",
    )

    accept_thread.start()
    process_thread.start()

    try:
        while not stop_event.wait(0.25):
            pass
    except KeyboardInterrupt:
        logger.info("Shutdown requested by user.")
        stop_event.set()
    finally:
        stop_event.set()
        accept_thread.join()
        process_thread.join()
        logger.info("AutoAccept.LoLClient stopped.")


if __name__ == "__main__":
    main()

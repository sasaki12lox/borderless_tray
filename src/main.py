import pystray
from PIL import Image
import keyboard
import threading
from settings_manager import load_settings
import window_formatter as wf

settings = load_settings("./settings.ini")

def hotkey_handler():
    hwnd = wf.get_active_window()

    if wf.is_window_borderless(hwnd): wf.restore_window(hwnd)
    else: wf.set_window_borderless(hwnd)

    wf.resize_window(hwnd, settings["width"], settings["height"])

def set_keyboard_listener():
    if settings["hotkey"]:
        keyboard.add_hotkey(
            settings["hotkey"],
            hotkey_handler
        )
    keyboard.wait()

def run_tray():
    def on_quit(icon, item):
        icon.stop()
    
    image = Image.open("cat33.ico")

    menu = pystray.Menu(
        pystray.MenuItem("Выйти", on_quit)
    )

    icon = pystray.Icon("cat33", image, "cat33", menu)
    icon.run()

if __name__ == "__main__":
    threading.Thread(target = set_keyboard_listener, daemon = True).start()
    run_tray()
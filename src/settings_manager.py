import configparser

def load_settings(path: str) -> dict:
    config = configparser.ConfigParser()
    config.read(path, encoding="utf-8")

    result = {
        "hotkey": None,
        "width": None,
        "height": None
    }

    if config.has_section("hotkeys"):
        result["hotkey"] = config.get("hotkeys", "toggle", fallback=None)

    if config.has_section("window"):
        try:
            result["width"] = config.getint("window", "width", fallback=None)
            result["height"] = config.getint("window", "height", fallback=None)
        except ValueError:
            raise ValueError("Width/height должны быть числами")

    return result
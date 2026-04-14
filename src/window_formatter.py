import win32gui
import win32con
import ctypes
from ctypes import wintypes

user32 = ctypes.windll.user32

def get_active_window():
    return win32gui.GetForegroundWindow()

def resize_window(hwnd: int, width: int, height: int):
    win32gui.SetWindowPos(
        hwnd,
        None,
        0, 0,  # игнорируется из-за SWP_NOMOVE
        width,
        height,
        win32con.SWP_NOMOVE | win32con.SWP_NOZORDER
    )

def is_window_borderless(hwnd: int) -> bool:
    style = win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE)

    has_caption = style & win32con.WS_CAPTION
    has_frame = style & win32con.WS_THICKFRAME

    return not (has_caption or has_frame)

def set_window_borderless(hwnd: int) -> None:
    style = win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE)

    # убираем рамки
    new_style = style & ~win32con.WS_CAPTION & ~win32con.WS_THICKFRAME

    win32gui.SetWindowLong(hwnd, win32con.GWL_STYLE, new_style)

    win32gui.SetWindowPos(
        hwnd,
        None,
        0,0,
        1920,
        1080,
        win32con.SWP_NOMOVE | win32con.SWP_NOZORDER
    )

def restore_window(hwnd: int) -> None:
    style = win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE)

    style |= win32con.WS_CAPTION
    style |= win32con.WS_THICKFRAME

    win32gui.SetWindowLong(hwnd, win32con.GWL_STYLE, style)
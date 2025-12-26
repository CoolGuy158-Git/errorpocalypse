import ctypes
import threading
import keyboard
import time
import os

user32 = ctypes.windll.user32
stop_flag = False
max_boxes = 1000
spawned = 0
TARGET_TITLE = "Error"

WM_CLOSE = 0x0010

def enum_windows_proc(hwnd, lParam):
    class_name = ctypes.create_unicode_buffer(256)
    window_title = ctypes.create_unicode_buffer(256)

    user32.GetClassNameW(hwnd, class_name, 256)
    user32.GetWindowTextW(hwnd, window_title, 256)

    if class_name.value == "#32770" and TARGET_TITLE in window_title.value:
        user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)

    return True

def close_all_message_boxes():
    user32.EnumWindows(
        ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_int, ctypes.c_int)(enum_windows_proc),
        0
    )

def stop_listener():
    global stop_flag
    keyboard.wait("ctrl+shift+alt+k")
    stop_flag = True
    close_all_message_boxes()
    print("Reinstalling System67")
    time.sleep(1)
    print("12%")
    time.sleep(1)
    print("99%")
    time.sleep(1)
    print("100%")
    with open("system67.bin", "wb") as f:
        f.write(os.urandom(64))


threading.Thread(target=stop_listener).start()

def spawn_box():
    user32.MessageBoxW(
        0,
        "Super Bad Error\nSystem67 not found\nPress Ctrl+Shift+Alt+K to stop chaos",
        TARGET_TITLE,
        0x10 | 0x0
    )

while not stop_flag and spawned < max_boxes:
    threading.Thread(target=spawn_box).start()
    spawned += 1
    time.sleep(0.09)


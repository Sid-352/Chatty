import storage
import board
import digitalio

# The S3 Zero usually maps the Boot button to board.BUTTON or board.IO0
# We'll check for both to avoid the AttributeError
btn_pin = None
for name in ["BUTTON", "IO0", "BOOT"]:
    if hasattr(board, name):
        btn_pin = getattr(board, name)
        break

if btn_pin:
    button = digitalio.DigitalInOut(btn_pin)
    button.direction = digitalio.Direction.INPUT
    button.pull = digitalio.Pull.UP

    # If button is NOT pressed (High), hide the drive for stealth
    if button.value:
        storage.disable_usb_drive()
    else:
        # Button is held down: Development mode (Drive appears)
        print("Boot button detected: Drive enabled")
else:
    # If no button pin is found, default to stealth mode
    storage.disable_usb_drive()

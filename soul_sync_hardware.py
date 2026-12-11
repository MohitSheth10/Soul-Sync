# Soul Sync with the robot's LED hardware.
# Usage: python soul_sync_hardware.py            (uses SERIAL_PORT, default COM3)
#        SERIAL_PORT=/dev/ttyUSB0 python soul_sync_hardware.py
import os

import led
import soul_sync

soul_sync.led = led.SerialLED(os.environ.get("SERIAL_PORT", "COM3"))
soul_sync.main()

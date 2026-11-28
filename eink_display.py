from pathlib import Path
import sys

import lgpio
from gpiozero import Device
from gpiozero.pins.lgpio import LGPIOFactory, LGPIOPin
from gpiozero.pins.local import LocalPiFactory


class RP1PinFactory(LGPIOFactory):
    def __init__(self):
        # The installed GPIO Zero can ignore LGPIOFactory's chip argument.
        LocalPiFactory.__init__(self)
        self._handle = None
        self.pin_class = LGPIOPin

        for device in Path("/dev").glob("gpiochip[0-9]*"):
            chip = int(device.name.removeprefix("gpiochip"))
            try:
                handle = lgpio.gpiochip_open(chip)
            except lgpio.error:
                continue

            try:
                _, _, _, label = lgpio.gpio_get_chip_info(handle)
                if label == "pinctrl-rp1":
                    self._chip = chip
                    self._handle = handle
                    return
            finally:
                if self._handle is None:
                    lgpio.gpiochip_close(handle)

        raise RuntimeError(
            "Cannot open the Raspberry Pi 5 header GPIO controller (pinctrl-rp1). "
            "Run on the Pi with access to /dev/gpiochip*."
        )


def create_display():
    if Device.pin_factory is None:
        model = Path("/proc/device-tree/model")
        if model.is_file() and model.read_bytes().startswith(b"Raspberry Pi 5"):
            Device.pin_factory = RP1PinFactory()

    driver_dir = (
        Path(__file__).resolve().parent.parent
        / "e-Paper/RaspberryPi_JetsonNano/python/lib"
    )
    sys.path.append(str(driver_dir))
    from waveshare_epd import epd3in52

    return epd3in52.EPD()

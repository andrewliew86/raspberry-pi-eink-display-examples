# E-ink experiments

Python demos for a Waveshare 3.52-inch black-and-white e-Paper HAT (360 × 240) on a Raspberry Pi. The project includes a still-image demo, molecular animations, and a Melbourne weather and clock display.

## Display in action

| Melbourne weather and clock | DNA structure rendered in PyMOL |
| --- | --- |
| <img src="images/weather-display.jpg" alt="E-ink display showing Melbourne weather, date, time, wind, humidity and moon phase" width="320"> | <img src="images/dna-display.jpg" alt="E-ink display showing a DNA structure rendered in PyMOL" width="320"> |

## Raspberry Pi setup

1. With the Pi powered off, fit the HAT onto its 40-pin GPIO header. If you're using the cable, follow the wiring table in the [Waveshare manual](https://www.waveshare.com/wiki/3.52inch_e-Paper_HAT_Manual).
2. On Raspberry Pi OS, run `sudo raspi-config`, choose **Interface Options → SPI**, enable SPI, and reboot. SPI device `/dev/spidev0.0` should then be available.
3. From the `eink-experiments` directory, install the Python dependencies and unpack the Waveshare driver into the sibling `e-Paper` directory.

   ```bash
   sudo apt update
   sudo apt install python3-gpiozero python3-lgpio python3-spidev python3-pil python3-requests wget unzip
   wget https://files.waveshare.com/wiki/common/E-Paper_code.zip -O ../E-Paper_code.zip
   unzip ../E-Paper_code.zip -d ../e-Paper
   ```

   If the driver is already installed, check that `../e-Paper/RaspberryPi_JetsonNano/python/lib/waveshare_epd/epd3in52.py` exists. On a Pi 5, the project selects the RP1 GPIO controller automatically. Run the demos as a user with access to the GPIO and SPI devices.

## First display test

```bash
python3 pymol_molecule_eink_display.py
```

The demo shows a DNA image rendered in PyMOL for about 40 seconds, then clears the panel and puts it to sleep.

Run `python3 weather_plus_datetime_display.py` to fetch current Melbourne conditions from `wttr.in` over HTTPS and display them alongside the Pi's local date and time.

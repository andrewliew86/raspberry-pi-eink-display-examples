# Script fetches weather current information from wttr (free service), saves the data as a png file and displays it in the e-ink

import requests
from PIL import Image, ImageDraw, ImageFont
import time
from datetime import datetime

from eink_display import create_display

# Fetch weather (FIX encoding + simpler format)
def get_weather():
    url = "https://wttr.in/Melbourne?format=%l:+%t\n%C\nWind:%w\nHumidity:%h\nMoon:%m\n"
    response = requests.get(url)

    # Force proper UTF-8 decoding
    response.encoding = 'utf-8'
    text = response.text

    # Clean problematic unicode (optional but helps e-ink fonts)
    text = text.replace('°', '°')  # keep degree
    text = text.replace('☁️', 'Cloudy')
    text = text.replace('⛅', 'Partly cloudy')
    text = text.replace('☀️', 'Sunny')

    return text

# ---------- IMAGE RENDER ----------
def create_image(epd, weather_text):
    image = Image.new('1', (epd.height, epd.width), 255)
    draw = ImageDraw.Draw(image)

    # Fonts
    try:
        font_big = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32)
        font_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
    except:
        font_big = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # ---------- TIME ----------
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%a %d %b %Y")

    # ---------- LAYOUT ----------
    draw.text((10, 10), date_str, font=font_small, fill=0)
    draw.text((300, 10), time_str, font=font_small, fill=0)

    # Divider line
    draw.line((10, 45, 350, 45), fill=0)

    # ---------- WEATHER ----------
    lines = weather_text.split('\n')

    y = 70
    for i, line in enumerate(lines):
        # Big first line (location + temp)
        if i == 0:
            draw.text((10, y), line, font=font_big, fill=0)
            y += 50
        else:
            draw.text((10, y), line, font=font_small, fill=0)
            y += 30

    return image


# ---------- MAIN ----------
def main():
    epd = create_display()

    print("Initializing display...")
    epd.init()

    # REQUIRED working init sequence
    epd.display_NUM(epd.WHITE)
    epd.lut_GC()
    epd.refresh()
    time.sleep(1)

    print("Fetching weather...")
    weather = get_weather()
    print(weather)

    print("Rendering image...")
    image = create_image(epd, weather)

    image.save("debug.png")

    print("Displaying image...")

    epd.display(epd.getbuffer(image))
    epd.lut_GC()
    epd.refresh()
    
    
    time.sleep(40)
    print('Display cleared after 40 seconds')  # This is so we remove image and preserve e-ink display lifespan
    epd.init()
    epd.display_NUM(epd.WHITE)
    epd.Clear()
    epd.sleep()


if __name__ == "__main__":
    main()




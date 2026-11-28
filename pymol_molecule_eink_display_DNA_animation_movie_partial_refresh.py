"""
animate_eink_partial.py
Plays the prepared frames using PARTIAL refresh — no black/white flash between frames.

The trick:
  - First frame uses lut_GC (full refresh) to set a clean baseline
  - Subsequent frames use lut_DU (partial refresh) which only updates changed pixels
  - Every N frames, do one full refresh to clear accumulated ghosting

Usage on your Pi:
    python3 animate_eink_partial.py
"""
from PIL import Image
import time
import os
import glob

from eink_display import create_display

FRAMES_DIR = "molecules/dna_frames/frames"
FRAME_DELAY = 0.05            # very short — partial refresh itself takes ~300ms
LOOP_DURATION = 60            # total animation time in seconds
GHOST_CLEAR_INTERVAL = 36     # do a full refresh every N frames to remove ghosting
                              # (36 = once per full DNA rotation, feels natural)

def load_frame(epd, path):
    img = Image.open(path)
    img = img.resize((epd.height, epd.width))
    img = img.convert('L')
    img = img.point(lambda x: 0 if x < 128 else 255, '1')
    return img

def main():
    epd = create_display()
    print("Initializing display...")
    epd.init()
    epd.display_NUM(epd.WHITE)
    epd.lut_GC()
    epd.refresh()
    time.sleep(1)

    frame_paths = sorted(glob.glob(os.path.join(FRAMES_DIR, "*.png")))
    if not frame_paths:
        print(f"No frames found in {FRAMES_DIR}/")
        return

    print(f"Loading {len(frame_paths)} frames...")
    buffers = [epd.getbuffer(load_frame(epd, p)) for p in frame_paths]

    print("Animating with partial refresh (no flash)...")
    start = time.time()
    i = 0

    # First frame: full refresh to establish a clean baseline
    epd.display(buffers[0])
    epd.lut_GC()
    epd.refresh()

    try:
        while time.time() - start < LOOP_DURATION:
            i += 1
            buf = buffers[i % len(buffers)]
            epd.display(buf)

            # Every GHOST_CLEAR_INTERVAL frames, do a full refresh to clear ghosting
            if i % GHOST_CLEAR_INTERVAL == 0:
                epd.lut_GC()       # full refresh — will flash once
            else:
                epd.lut_DU()       # partial refresh — no flash

            epd.refresh()
            time.sleep(FRAME_DELAY)
    except KeyboardInterrupt:
        print("\nInterrupted")

    print("Clearing display...")
    epd.init()
    epd.display_NUM(epd.WHITE)
    epd.Clear()
    epd.sleep()

if __name__ == "__main__":
    main()
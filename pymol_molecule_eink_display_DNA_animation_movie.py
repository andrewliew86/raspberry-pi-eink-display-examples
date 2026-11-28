# THe script below animates a DNA molecule that rotates on its axis on an e-ink display
# Before running the script below for the first time, you will need to generate the individual frames of the DNA molecule rotating using a PyMOL script
# Go to '/home/andrew/Documents/eink-experiments/molecules/dna_frames/' in your teminal then type 'pymol -c animate_dna.pml'


from PIL import Image
import time
import os
import glob

from eink_display import create_display

FRAMES_DIR = "molecules/dna_frames/frames"
FRAME_DELAY = 0.1      # delay between frames; display refresh is the real bottleneck
LOOP_DURATION = 60     # seconds to animate before clearing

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

    frame_paths = sorted(glob.glob(os.path.join(FRAMES_DIR, "dna_*.png")))
    if not frame_paths:
        print(f"No frames found in {FRAMES_DIR}/")
        return

    # Pre-load every frame into a display buffer (so the animation loop is fast)
    print(f"Loading {len(frame_paths)} frames...")
    buffers = [epd.getbuffer(load_frame(epd, p)) for p in frame_paths]

    print("Animating...")
    start = time.time()
    i = 0
    try:
        while time.time() - start < LOOP_DURATION:
            epd.display(buffers[i % len(buffers)])
            epd.lut_GC()
            epd.refresh()
            time.sleep(FRAME_DELAY)
            i += 1
    except KeyboardInterrupt:
        print("\nInterrupted")

    print("Clearing display...")
    epd.init()
    epd.display_NUM(epd.WHITE)
    epd.Clear()
    epd.sleep()

if __name__ == "__main__":
    main()
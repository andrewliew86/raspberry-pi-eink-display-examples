# Script displays image of a protein or molecule (from pyMOL in png format) it in the e-ink
# See pyMOL here: https://www.youtube.com/watch?v=2UJ9_cADkek
# Install PyMOL (program for viewing proteins and oher molecules) on your raspberry pi and open the program
# Type the following without the '#' to save the gfp.png file. Note that 2B3P refers to superfolder GFP

#fetch 2B3P
#hide everything
#show cartoon
#color green

#bg_color white
#set ray_opaque_background, off

## Improve quality
#set ray_trace_mode, 1
#set antialias, 2

## Set image size to match your display (important)
#png gfp.png, width=360, height=240, dpi=300, ray=1


# The script above generates a .png file. Find the .png file that is generated and place it into the e-ink/molecules folder then go to the next sections
# Here is the bit for displaying the protein/molecules on e-ink

from PIL import Image
import time

from eink_display import create_display

def load_protein_image(epd, path="molecules/gfp.png"):
    img = Image.open(path)

    # Resize to display resolution
    img = img.resize((epd.height, epd.width))

    # Convert to grayscale then 1-bit
    img = img.convert('L')      # grayscale
    img = img.point(lambda x: 0 if x < 128 else 255, '1')  # threshold

    return img


# Change molecule path here (e.g. dna.png or gfp.png)
molecule_path = "molecules/dna.png"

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
    
    print("Loading molecule image...")
    image = load_protein_image(epd,molecule_path)
    print("Displaying protein...")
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





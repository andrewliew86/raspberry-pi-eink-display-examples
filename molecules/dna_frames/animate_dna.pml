# animate_dna.pml — corrected for proper white background + black molecule on e-ink
# Run with:    pymol -c animate_dna.pml

# ---- Load and style the molecule ----
fetch 1bna, async=0
hide everything
show cartoon

# Thicken the cartoon for legibility on B&W e-ink
set cartoon_tube_radius, 0.4
set cartoon_oval_length, 1.4
set cartoon_oval_width, 0.4
set cartoon_rect_length, 1.4
set cartoon_rect_width, 0.4

# CRITICAL: white background, black molecule, OPAQUE background (not transparent!)
bg_color white
color black
set ray_opaque_background, on

# Render quality
set ray_trace_mode, 1
set antialias, 2

# Frame the molecule
orient
zoom complete=1

# ---- Set up rotation animation ----
mset 1 x36
util.mroll 1, 36, 1

# ---- Render all frames ----
set ray_trace_frames, 1
set cache_frames, 0

import os
os.makedirs("frames", exist_ok=True)

mpng frames/dna_, width=360, height=240

quit

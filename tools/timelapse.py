#!/usr/bin/env python3
"""Assemble des aperçus en GIF : timelapse.py <dossier d'images f_NN_*.png> <sortie.gif> <légendes.txt>

Chaque ligne de légendes.txt est le texte affiché sur l'image de même rang.
Dépend de Pillow : uv run --with pillow python tools/timelapse.py ...
"""
import glob, sys
from PIL import Image, ImageDraw, ImageFont
frames_dir, out, captions = sys.argv[1], sys.argv[2], open(sys.argv[3]).read().splitlines()
try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
except OSError:
    font = ImageFont.load_default()
frames = []
for f, caption in zip(sorted(glob.glob(frames_dir + "/f_*.png")), captions):
    page = Image.open(f).convert("RGB").resize((480, 480), Image.LANCZOS)
    im = Image.new("RGB", (480, 528), (18, 18, 22))   # bandeau de légende sous la page
    im.paste(page, (0, 0))
    ImageDraw.Draw(im).text((240, 504), caption, fill=(235, 235, 240), font=font, anchor="mm")
    frames.append(im)
frames[0].save(out, save_all=True, append_images=frames[1:], duration=1600, loop=0)
print("gif ->", out, f"({len(frames)} images)")

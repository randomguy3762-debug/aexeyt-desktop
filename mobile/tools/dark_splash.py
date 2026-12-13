"""Replace Capacitor's default (white) launch images with a dark one carrying the AEXEYT icon.
usage: python dark_splash.py <android res dir> <icon.png>
Purely cosmetic: keeps every file name and size, never touches anything else."""
import sys, pathlib
from PIL import Image

res, icon = pathlib.Path(sys.argv[1]), Image.open(sys.argv[2]).convert('RGBA')
n = 0
for f in res.rglob('splash.png'):
    w, h = Image.open(f).size
    side = max(48, int(min(w, h) * 0.30))
    img = Image.new('RGB', (w, h), (11, 13, 18))
    art = icon.resize((side, side), Image.LANCZOS)
    img.paste(art, ((w - side) // 2, (h - side) // 2), art)
    img.save(f)
    n += 1
print(f'dark splash written to {n} file(s)')

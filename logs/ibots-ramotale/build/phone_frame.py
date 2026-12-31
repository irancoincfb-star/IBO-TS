#!/usr/bin/env python3
# Frame-preserving cut for phone mockups on light background.
# rembg removes dark metal frames; this uses source RGB + rounded-rect alpha.
# usage: phone_frame.py SRC X,Y,W,H OUT RECT_x0,y0,x1,y1 RADIUS
# EN-03 : phone_frame.py en/ibots-03-src.png layers/en/ibots-03-phone.png 100,60,298,660 2,2,296,656 52
# Do NOT use for slides whose bottom has a horizontal bar (EN-01): use cut.py there.
import sys
from PIL import Image, ImageDraw
def phone_cut(src, box, out, rect, radius):
    x, y, w, h = box
    im = Image.open(src).convert('RGB').crop((x, y, x + w, y + h))
    S = 4
    mask = Image.new('L', (w * S, h * S), 0)
    x0, y0, x1, y1 = rect
    ImageDraw.Draw(mask).rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=radius * S, fill=255)
    mask = mask.resize((w, h), Image.LANCZOS)
    out_im = im.convert('RGBA')
    out_im.putalpha(mask)
    out_im.save(out)
    return out_im.getbbox()
if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    box = tuple(map(int, sys.argv[3].split(',')))
    rect = tuple(map(int, sys.argv[4].split(',')))
    print(phone_cut(src, box, out, rect, int(sys.argv[5])))

#!/usr/bin/env python3
# cut.py: crop [x,y,w,h] from source slide and remove background with rembg (u2net).
import sys
from PIL import Image
from rembg import remove, new_session
sess = new_session('u2net')
def cut(src, box, out):
    x, y, w, h = box
    im = Image.open(src).convert('RGB').crop((x, y, x + w, y + h))
    remove(im, session=sess).save(out)
    return out
if __name__ == '__main__':
    cut(sys.argv[1], list(map(int, sys.argv[2].split(','))), sys.argv[3])

#!/usr/bin/env python3
# Builds ibots-03-en.html. Inputs: layers/en/ibots-03-{phone,magnifier}.webp
# phone     : cut.py en/ibots-03-src.png layers/en/ibots-03-phone.png 100,60,298,660
# magnifier : cut.py en/ibots-03-src.png layers/en/ibots-03-magnifier.png 312,245,372,270
# waveform  : generated in code as SVG rects (x step 8, 3px wide), NOT an image.
# Layer order: waveform svg BEFORE phone (so phone sits above waves).
# Template: same as build_en02.py. Differences: phone at left100/top60 w298 h660; magnifier left312/top245 w372 h270;
#  title right-aligned left700 top228 w590 44px bold with <br>; body right-aligned left700 top360 w590 27px with <b> spans;
#  green rule under title at 740,340 w550 scaleX. Motion: phone rises (160px) with -4deg; magnifier slides from right (140px) + scale;
#  title drops from top; rule draws; body from right; waveform bars scaleY staggered.
import base64, math
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# (full generator: this file's logic as used in the build session; see template notes above)

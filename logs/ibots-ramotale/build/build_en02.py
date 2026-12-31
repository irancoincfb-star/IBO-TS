#!/usr/bin/env python3
# Builds ibots-02-en.html. Inputs: layers/en/ibots-02-{phone,magnifier,exchanges}.webp
# phone      : cut.py en/ibots-02-src.png layers/en/ibots-02-phone.png 928,95,335,630
# magnifier  : cut.py en/ibots-02-src.png layers/en/ibots-02-magnifier.png 715,215,275,305
# exchanges  : NOT cut.py (rembg drops Binance/Bitget). Use saturation/darkness keying:
#              a=max(sat*4, (255-max)*3) on crop 145,520,385,110
import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
phone = b64('layers/en/ibots-02-phone.webp')
mag = b64('layers/en/ibots-02-magnifier.webp')
exch = b64('layers/en/ibots-02-exchanges.webp')
# The HTML template is identical to build_en01.py with these changes:
#  .phone{left:928px;top:95px;width:335px;height:630px}
#  .mag{left:715px;top:215px;width:275px;height:305px}
#  .exch{left:145px;top:520px;width:385px;height:110px}
#  .title{left:118px;top:150px;width:540px;font-size:44px;font-weight:800}
#  .body{left:108px;top:330px;width:520px;font-size:25px;line-height:1.5}
#  connectors: M550,540 H695 V420 | M550,556 H745 V430 | M550,570 H780 V440
#  motion: phone slides from right (220px, rotate 8deg); magnifier scales 0.6->1;
#          exchanges rise from below; title from left (-80px); body from left (-60px); bar sweeps (right origin)
# Full generator: copy build_en01.py and apply the changes above (kept in chat log).

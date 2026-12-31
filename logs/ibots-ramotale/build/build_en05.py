import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# EN-05 build. Layers (rembg via cut.py unless noted):
#   phone  : phone_frame.py en/ibots-05-src.png layers/en/ibots-05-phone.png 1050,78,232,600 2,2,230,596 50
#   donut  : cut.py en/ibots-05-src.png layers/en/ibots-05-donut.png 735,108,260,262
#   stats  : cut.py en/ibots-05-src.png layers/en/ibots-05-stats.png 768,412,226,226
# Title: two lines via <br>, right-aligned, left30 top206 w615 46px bold. Body: right-aligned left115 top376 w530 25px.
# Connectors SVG: M990,228 L1148,210 | M990,548 L1175,608 ; dots at (1148,210),(1175,608).
# Bottom bar top720 h6 gradient; pulse dot at left425 top725, moves translate 0..775px with scroll.
# Motion: phone slides from right; donut rotates -180 deg into place; stats slides from left; lines draw; title from left; body rises.

import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# EN-04 build. Inputs: layers/en/ibots-04-phone.webp (phone_frame.py en/ibots-04-src.png layers/en/ibots-04-phone.png 945,78,258,604 2,2,256,600 50)
# Card 'Precise Execution' is HTML (not an image): left770 top292 w262 h212, 19px, nowrap, white .95 bg, 2px green border.
# Title: right-aligned left105 top190 w540 44px bold. Body: right-aligned left105 top380 w540 26px.
# Connectors (SVG, draw on scroll): M996,330 C1040,330 1060,390 1148,390 | M996,400 L1148,390 | M996,470 C1040,470 1060,400 1148,390 ; dot 1148,390.
# Bar: left50 top708 w1275 h7 gradient scaleX from left.
# Template identical to build_en03.py structure. Full generator lives in the session; regenerate from this spec.

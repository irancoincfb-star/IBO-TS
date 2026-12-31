"""
IBOTS x Ramotale - unified scroll deck (FA 02..09 now; EN and FA-01 need the same spec format).

Collects the item/draw specs produced by build_fa.py (no per-slide HTML), then emits ONE
self-contained HTML where slides play back-to-back on one scroll track, like a video:
  - one shared stage (1376x768), one shared engine, one shared font, one progress bar;
  - each slide owns SEG viewport-heights of scroll (1 unit of progress);
  - inside a slide the in/out/draw motion runs with local progress;
  - between slides a shared crossfade window (XFADE) hands the stage over.
Usage (from logs/ibots-ramotale; needs fonts/Vazirmatn.woff2, famock/fa-N.png, build/build_fa.py,
build/deck_template.html):   python3 build/deck.py   ->  out_deck/ibots-fa-deck.html
"""
import base64, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import build_fa as B

captured = {}
def _capture(title, items, draws, font=None):
    captured["last"] = (title, items, draws)
    return ""
B.page = _capture

ORDER = [2,3,4,5,6,7,8,9]
SLIDES = []
for n in ORDER:
    getattr(B, f"fa{n:02d}")()
    title, items, draws = captured["last"]
    SLIDES.append({"n": n, "title": title, "items": items, "draws": draws})

font_b64 = base64.b64encode(open("fonts/Vazirmatn.woff2","rb").read()).decode()
SEG_VH = 260
tpl = open(os.path.join(os.path.dirname(__file__), "deck_template.html"), encoding="utf-8").read()
html = (tpl.replace("__FONT_B64__", font_b64)
           .replace("__SEG_VH__", str(SEG_VH))
           .replace("__SLIDES__", json.dumps(SLIDES, ensure_ascii=False)))
os.makedirs("out_deck", exist_ok=True)
out = "out_deck/ibots-fa-deck.html"
open(out, "w", encoding="utf-8").write(html)
print(out, round(os.path.getsize(out)/1024), "KB", "slides:", len(SLIDES))

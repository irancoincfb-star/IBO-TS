"""
IBOTS x Ramotale - FA slide builder (CORRECTED, 2026-12-31)

BUG FIXED: the FA mockup deck is NOT in the same content order as the EN deck.
marketing/store-screenshots/fa/IBO-TS_Algorithmic_Trading_Platform_-_Slide_N.png
corresponds to EN content as follows (verified by opening every FA mockup and
comparing to the EN titles):

  FA-01 -> EN-01 (Evolution of Computational Intelligence)      [was already correct]
  FA-02 -> EN-02 (Borderless Architecture)                      [content ok, logos were wrong]
  FA-03 -> EN-05 (Mathematics vs. Emotion)                      [was built with EN-03 content - WRONG]
  FA-04 -> EN-06 (Consistent Growth Path)                       [was built with EN-04 content - WRONG]
  FA-05 -> EN-04 (Execution in Less Than a Heartbeat)           [was built with EN-05 content - WRONG]
  FA-06 -> EN-08 (Transparent Proof: Returns in a Real Wallet)  [was built with EN-06 content - WRONG]
  FA-07 -> EN-09 (Algorithmic Discipline in Portfolio Div.)     [was built with EN-07 content - WRONG]
  FA-08 -> EN-07 (Conquering the Peaks of Market Volatility)    [was built with EN-08 content - WRONG]
  FA-09 -> EN-03 (Instant Scanning, Multidimensional Analysis)  [was built with EN-09 content - WRONG]

The previous build (whoever/whatever ran it) assumed FA-N always pairs with
EN-N and reused EN-N's title/body text under the FA-N filename. This produced
7 of 9 FA slides where the phone/chart image matches the real FA-N mockup but
the headline and body text next to it belong to a completely different slide.

ALSO FIXED:
- FA-02 exchange logos: the real FA mockup shows Nobitex / Wallex / Arzplus
  (Iranian exchanges). The previous build copied the EN crop verbatim, so it
  showed Binance / Bybit / Bitget instead. Now cut directly from the FA mockup.
- RTL numeral/unit ordering: amounts like "115,465,494 IRT" or "+41.77%" must
  keep their original left-to-right token order even inside RTL paragraphs.
  Previously the browser's bidi algorithm silently reordered them (e.g.
  "IRT 115,465,494", "41.77% +"). Fixed by wrapping every such figure in
  <span dir="ltr" style="unicode-bidi:isolate">...</span> (see LTR() helper).
- Vazirmatn variable font is now embedded as base64 @font-face (previously
  missing, so Persian text fell back to the OS default, e.g. Tahoma).

Source mockups: marketing/store-screenshots/fa/*.png (same files are mirrored
at logs/ibots-ramotale/assets/mockups/). Font: fonts/Vazirmatn.woff2, fetched
from https://github.com/rastikerdar/vazirmatn (webfonts/Vazirmatn[wght].woff2).

Usage: python3 build_fa.py [02 03 04 05 06 07 08 09]
Requires: build/engine.html (shared engine template, same as EN), rembg (u2net),
opencv-python, pillow. Run from logs/ibots-ramotale/ once mockups and
build/engine.html are present locally (fetch them from raw.githubusercontent.com
and `mkdir fonts && curl` the font as noted above).
"""
import base64, io, json, os, sys, numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
SESS = new_session("u2net")
RAW = "famock"   # directory holding fa-1.png .. fa-9.png (full-res FA mockups)
CACHE = {}
SRC = {}

def watermark_clean(path):
    im = np.array(Image.open(path).convert("RGB"))
    m = np.zeros(im.shape[:2], np.uint8); m[738:768, 1255:1376] = 255
    return Image.fromarray(cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))

def load(slide, path):
    SRC[slide] = watermark_clean(path)

def cut(slide, box):
    key = (slide, tuple(box))
    if key in CACHE: return CACHE[key]
    src = SRC[slide]
    x,y,w,h = box
    crop = src.crop((x,y,x+w,y+h)).convert("RGBA")
    out = remove(crop, session=SESS)
    buf = io.BytesIO(); out.save(buf, "WEBP", quality=90, method=6)
    uri = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    CACHE[key] = uri; return uri


# --- PHONE: no rembg (it erased the phone body). Crop the true rectangle and mask only the
# rounded corners with a geometric mask, so the bezel and body stay complete.
from PIL import ImageDraw
def cut_rect(slide, box, radius, flat_bottom=False):
    key=("rect",slide,tuple(box),radius,flat_bottom)
    if key in CACHE: return CACHE[key]
    x,y,w,h=box
    crop=SRC[slide].crop((x,y,x+w,y+h)).convert("RGBA")
    mask=Image.new("L",(w,h),0); d=ImageDraw.Draw(mask)
    d.rounded_rectangle([0,0,w-1,(h-1)+(radius*2 if flat_bottom else 0)], radius=radius, fill=255)
    crop.putalpha(mask)
    buf=io.BytesIO(); crop.save(buf,"WEBP",quality=95,method=6); 
    uri="data:image/webp;base64,"+base64.b64encode(buf.getvalue()).decode()
    CACHE[key]=uri; return uri

def PHONE(slide, name, box, ins, out=None, z=2):
    x,y,w,h=box
    if y+h > 706:               # stop above the slide's gradient bar so no bar pixels are cut in
        h = 706-y; box=[x,y,w,h]
    flat = True                 # bottom edge is the bar line: keep it straight
    return {"kind":"img","src":cut_rect(slide,box,radius=int(round(0.2*w)),flat_bottom=flat),
            "box":box,"in":ins,"out":out or {},"z":z,"name":name}

def IN(d, a, b, dist=160, r=0, s=1, o=0):
    v = {"a":a,"b":b,"r":r,"s":s,"o":o}
    v.update({"x":dist} if d=="r" else {"x":-dist} if d=="l" else {})
    v.update({"y":dist} if d=="b" else {"y":-dist} if d=="t" else {})
    return v
def OUT(d, c, dd, dist=160, r=0, s=1, o=0):
    v = {"c":c,"d":dd,"r":r,"s":s,"o":o}
    v.update({"x":dist} if d=="r" else {"x":-dist} if d=="l" else {})
    v.update({"y":dist} if d=="b" else {"y":-dist} if d=="t" else {})
    return v

GLASS = ("width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.96),"
         "rgba(236,241,249,.6) 60%,rgba(205,215,230,.38));box-shadow:inset 0 0 0 2px rgba(255,255,255,.75),"
         "0 22px 50px rgba(20,40,80,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;")

def LTR(s):
    # Keep digits/units/arrows in their source left-to-right order regardless
    # of the surrounding RTL paragraph direction. Without this, the browser's
    # bidi algorithm reorders "115,465,494 IRT" into "IRT 115,465,494", etc.
    return f'<span dir="ltr" style="unicode-bidi:isolate">{s}</span>'

def wave_svg(n, w, h, color):
    bars=[]; gap=w/n; bw=max(2.2,gap*0.45)
    for i in range(n):
        cy=h/2; x=i*gap+gap/2-bw/2
        bars.append(f'<rect x="{x:.1f}" y="{cy-h*0.42:.1f}" width="{bw:.1f}" height="{h*0.84:.1f}" rx="{bw/2:.1f}" fill="{color}" data-cy="{cy:.1f}"/>')
    return f'<svg data-wave viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="overflow:visible">' + "".join(bars) + '</svg>'

def T(html, x, y, w, size, align="right", cls="b", dir_="rtl", z=5, **kw):
    d = {"kind":"text","html":html,"box":[x,y,w],"size":size,"align":align,"cls":cls,"dir":dir_,"z":z}
    d.update(kw); return d

def IMG(slide, name, box, ins, out=None, z=2):
    return {"kind":"img","src":cut(slide,box),"box":box,"in":ins,"out":out or {},"z":z,"name":name}

def HTML(box, html, ins, out=None, z=3):
    return {"kind":"html","html":html,"box":box,"in":ins,"out":out or {},"z":z}

def P(d, color="#2e3b8f", w=2.2, a=0, b=.4):
    return {"d":d,"stroke":color,"w":w,"draw":[a,b]}

def gradient_bar(y, x0, w, c1="#2e3b8f", c2="#14a37f"):
    return HTML([x0,y,w,4], f'<div style="width:100%;height:100%;border-radius:4px;background:linear-gradient(90deg,transparent,{c1} 20%,{c2} 80%,transparent)"></div>',
                {"a":0,"b":.3,"s":.1,"o":0})

VAZIR_B64 = None
def _vazir():
    global VAZIR_B64
    if VAZIR_B64 is None:
        VAZIR_B64 = base64.b64encode(open("fonts/Vazirmatn.woff2","rb").read()).decode()
    return VAZIR_B64

def page(title, items, draws, font="'Vazirmatn', Tahoma, system-ui, sans-serif"):
    font_face = (f'<style>@font-face{{font-family:"Vazirmatn";src:url(data:font/woff2;base64,{_vazir()}) format("woff2");'
                 'font-weight:100 900;font-display:swap;}}</style>')
    tpl = open("build/engine.html", encoding="utf-8").read()
    tpl = tpl.replace("<html lang=\"en\" dir=\"ltr\">", "<html lang=\"fa\" dir=\"rtl\">")
    tpl = tpl.replace("<title>IBO-TS", font_face + "<title>IBO-TS")
    tpl = tpl.replace("__TITLE__", title).replace("__FONT__", font).replace("__HEIGHT__","320")
    tpl = tpl.replace("__ITEMS__", json.dumps(items, ensure_ascii=False)).replace("__DRAWS__", json.dumps(draws, ensure_ascii=False))
    tpl = tpl.replace("<div class=\"hint\" id=\"hint\">scroll</div>", "<div class=\"hint\" id=\"hint\">اسکرول کنید</div>")
    return tpl

def fa02():
    load(2, f"{RAW}/fa-2.png")
    items = [
      PHONE(2, "phone",[920,92,345,643], IN("r",0,.36,dist=280,r=6), OUT("r",.86,1,dist=200)),
      IMG(2,"magnifier",[715,215,275,305], IN("t",.1,.46,dist=140,r=-90,s=.6,o=0)),
      IMG(2,"exchanges",[145,520,385,110], IN("b",.22,.52,dist=110,o=0)),  # Nobitex/Wallex/Arzplus, cut from FA source
      T("معماری بدون مرز: اتصال مستقیم به ۱۸ صرافی معتبر",118,146,540,38,"right","h",z=6, **{"in":IN("r",0,.3,dist=140,o=0)}),
      T("دارایی شما در کیف پول شخصی‌تان باقی می‌ماند. IBO-TS از طریق API ایمن، بازارها را در ۹ صرافی بین‌المللی و ۹ صرافی داخلی اسکن و معامله می‌کند.",108,330,500,24,"right","b",z=6, **{"in":IN("r",.16,.46,dist=90,o=0)}),
      gradient_bar(722,0,1376),
    ]
    draws = [P("M826,540 H681 V420",a=.4,b=.58), P("M826,556 H631 V430",a=.45,b=.63), P("M826,570 H596 V440",a=.5,b=.68)]
    return page("FA 02 — Borderless (fixed logos)", items, draws)

def fa03():
    load(3, f"{RAW}/fa-3.png")
    items = [
      T("ریاضیات در برابر هیجان: پیروزی مستمر",92,200,600,38,"right","h",z=6, **{"in":IN("r",0,.3,dist=140,o=0)}),
      T("الگوریتم‌های اختصاصی با پایش ۸۱۴ بازار به‌صورت بلادرنگ، تله‌های نقدینگی نهنگ‌ها را خنثی می‌کنند. نتیجه: نرخ بردِ تثبیت‌شده و شفاف، بدون متغیرهای پنهان.",115,345,500,24,"right","b",z=6, **{"in":IN("r",.2,.5,dist=110,o=0)}),
      PHONE(3, "phone",[1050,78,230,592], IN("b",.1,.5,dist=220,r=3), OUT("b",.88,1,dist=160)),
      IMG(3,"donut",[735,110,260,252], IN("l",.2,.55,dist=220,s=.8,o=0)),
      IMG(3,"stats",[770,415,222,220], IN("l",.32,.66,dist=220,o=0)),
      HTML([419,719,12,12], '<div style="width:100%;height:100%;border-radius:50%;background:#14a37f;box-shadow:0 0 0 6px rgba(20,163,127,.2)"></div>', {"a":.5,"b":.7,"s":0,"o":0}),
      gradient_bar(722,0,1376),
    ]
    draws = [P("M995,225 H1055",a=.4,b=.56), P("M992,550 L1180,610",a=.5,b=.68)]
    return page("FA 03 — Mathematics vs Emotion", items, draws)

def fa04():
    load(4, f"{RAW}/fa-4.png")
    tablet = ('<div style="width:100%;height:100%;border-radius:28px;background:linear-gradient(160deg,#2b2f38,#101217);box-shadow:0 30px 60px rgba(15,27,61,.25);position:relative">'
              '<div style="position:absolute;left:22px;top:22px;right:22px;bottom:22px;border-radius:10px;background:#fff;overflow:hidden">'
              '<div style="height:44px;background:#eef2f8;border-bottom:1px solid #e1e7f1;display:flex;align-items:center;padding-left:20px;font:700 15px Inter,system-ui,sans-serif;color:#1d2b4f;letter-spacing:.06em">CUMULATIVE GROWTH</div>'
              '<div style="position:absolute;left:0;right:0;top:44px;bottom:0;background:repeating-linear-gradient(to bottom,transparent 0 73px,#eef2f7 73px 74px)"></div>'
              '</div></div>')
    mag = ('<div style="width:100%;height:100%;position:relative">'
           '<div style="position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.7),rgba(230,236,245,.25) 70%);box-shadow:inset 0 0 0 3px rgba(255,255,255,.8),0 14px 36px rgba(20,40,80,.15);border:2px solid rgba(190,200,215,.7)"></div>'
           '<div style="position:absolute;left:184px;top:186px;width:150px;height:28px;border-radius:14px;background:linear-gradient(90deg,#cfd6e2,#f4f6fa);transform:rotate(45deg);transform-origin:0 50%;box-shadow:0 6px 14px rgba(20,40,80,.15)"></div>'
           '</div>')
    items = [
      T("مسیر پیوسته رشد با سخت‌گیرانه‌ترین کنترل ریسک",90,58,1196,34,"center","h",z=6, **{"in":IN("t",0,.3,dist=60,o=0)}),
      T(f"سودآوری تجمعی با مدیریت بهینه افت سرمایه. سیستم در هر پوزیشن تنها {LTR('۱٪')} از موجودی را درگیر می‌کند تا ریسک بازار به حداقل برسد و مهار شود.",235,122,905,22,"center","b",z=6, **{"in":IN("t",.1,.4,dist=40,o=0)}),
      HTML([275,238,825,367], tablet, IN("b",0,.32,dist=120,o=0), z=2),
      HTML([330,354,1046,1], '<div style="width:100%;height:100%;border-top:1.5px dotted #9aa6b8"></div>', {"a":.3,"b":.5,"o":0,"s":1}, z=3),
      HTML([862,262,210,210], mag, IN("r",.4,.7,dist=200,s=.6,o=0), z=7),
      T(LTR("+11.0%"),926,298,120,22,"center","b",z=7, dir_="ltr", **{"in":IN("t",.6,.8,dist=20,o=0)}),
      gradient_bar(708,0,1376,"#2e3b8f","#14a37f"),
    ]
    draws = [P("M350,552 C600,540 760,490 880,430 S960,370 985,355",color="#14a37f",w=3.2,a=.3,b=.7),
             P("M0,715 C400,715 700,690 1376,612",color="#14a37f",w=2.4,a=.5,b=1)]
    return page("FA 04 — Consistent Growth", items, draws)

def fa05():
    load(5, f"{RAW}/fa-5.png")
    card = (f'<div style="width:100%;height:100%;border-radius:16px;background:linear-gradient(160deg,#eafbf4,#f4fbf8);'
            'box-shadow:0 18px 40px rgba(20,100,80,.12);border:1px solid rgba(20,163,127,.25);'
            'display:flex;flex-direction:column;justify-content:center;padding:18px 20px;gap:6px;text-align:right">'
            '<div style="font:800 17px Vazirmatn,system-ui,sans-serif;color:#0f1b3d">اجرای دقیق</div>'
            f'<div style="font:600 14px Vazirmatn,system-ui,sans-serif;color:#33415f">تأخیر: {LTR("&lt;50ms")}</div>'
            '<div style="font:600 14px Vazirmatn,system-ui,sans-serif;color:#33415f">وضعیت: تأییدشده</div>'
            f'<div style="font:600 14px Vazirmatn,system-ui,sans-serif;color:#33415f">زمان: {LTR("15:50:30.125")}</div></div>')
    items = [
      T("اجرای بلادرنگ: شکار مومنتوم خالص",110,190,540,38,"right","h",z=6, **{"in":IN("r",0,.3,dist=140,o=0)}),
      T("ارسال و اجرای اتوماتیک سفارشات با تأخیری زیر ۵۰ میلی‌ثانیه. سیستم مسیریابی سفارشات، سفارش‌های تجمیعی را غربالگری کرده و تنها در نقاط تأییدشده وارد معامله می‌شود.",105,370,545,24,"right","b",z=6, **{"in":IN("r",.16,.46,dist=90,o=0)}),
      PHONE(5, "phone",[945,78,255,602], IN("r",.1,.5,dist=280,r=4), OUT("r",.86,1,dist=200)),
      HTML([778,298,224,182], card, IN("l",.3,.6,dist=160,s=.8,o=0), OUT("b",.88,1,dist=100)),
      gradient_bar(708,50,1275,"#14a37f","#2e3b8f"),
    ]
    draws = [P("M1002,390 H1148",a=.5,b=.7)]
    return page("FA 05 — Execution Heartbeat", items, draws)

def fa06():
    load(6, f"{RAW}/fa-6.png")
    ring = (f'<div style="{GLASS}">'
            '<svg width="320" height="320" viewBox="0 0 320 320" style="position:absolute;left:0;top:0"><circle cx="160" cy="160" r="142" fill="none" stroke="#14a37f" stroke-width="16"/></svg>'
            '<div style="position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
            '<div style="font:600 18px Vazirmatn,system-ui,sans-serif;color:#33415f">سود و زیان امروز</div>'
            f'<div style="font:800 26px Vazirmatn,system-ui,sans-serif;color:#14a37f;margin-top:6px;white-space:nowrap">{LTR("115,465,494 IRT")}</div>'
            f'<div style="font:700 22px Vazirmatn,system-ui,sans-serif;color:#14a37f;margin-top:4px">{LTR("▲41.77%")}</div></div></div>')
    items = [
      T("مستندات شفاف: بازدهی در کیف پول واقعی",765,68,550,38,"right","h",z=6, **{"in":IN("r",0,.3,dist=120,o=0)}),
      T("خروجی مستقیم معاملات الگوریتمی روی حسابی متصل در صرافی ارزپلاس؛ بدون دستکاری داده، بدون پرتفوی آزمایشی یا نمایشی.",815,204,500,22,"right","b",z=6, **{"in":IN("r",.16,.46,dist=90,o=0)}),
      PHONE(6, "phone",[105,40,315,685], IN("l",0,.36,dist=300,r=-3), OUT("l",.86,1,dist=200)),
      HTML([520,240,335,330], ring, IN("r",.25,.6,dist=180,s=.7,o=0)),
      HTML([410,668,966,50], wave_svg(120,966,50,"#2e3b8f"), {"a":.2,"b":.55,"o":0,"s":.8}),
      T("عملکرد گذشته تضمین‌کننده نتایج آینده نیست. بازدهی بر اساس شرایط بازار متغیر است.",728,628,584,13,"right","b",z=6, **{"in":IN("r",.5,.75,dist=40,o=0)}),
    ]
    draws = [P("M520,405 H420",a=.45,b=.6)]
    return page("FA 06 — Transparent Proof", items, draws)

def fa07():
    load(7, f"{RAW}/fa-7.png")
    bub = (f'<div style="{GLASS}border:0">'
           '<div style="font:600 19px Vazirmatn,system-ui,sans-serif;color:#33415f">سود و زیان امروز</div>'
           f'<div style="font:800 28px Vazirmatn,system-ui,sans-serif;color:#14a37f;margin-top:6px;white-space:nowrap">{LTR("62,564,054 IRT")}</div>'
           f'<div style="font:700 24px Vazirmatn,system-ui,sans-serif;color:#14a37f;margin-top:4px">{LTR("▲58.57%")}</div></div>')
    items = [
      PHONE(7, "phone",[195,95,250,575], IN("l",0,.36,dist=280,r=-4), OUT("l",.86,1,dist=200)),
      HTML([397,250,273,270], bub, IN("l",.2,.55,dist=160,s=.7,o=0)),
      HTML([662,379,12,12], '<div style="width:100%;height:100%;border-radius:50%;background:#14a37f"></div>', {"a":.5,"b":.65,"s":0,"o":0}),
      T("انضباط الگوریتمی در تنوع‌بخشی پرتفوی",700,214,578,34,"right","h",z=6, **{"in":IN("r",.3,.6,dist=120,o=0)}),
      T("بهره‌گیری از سود مرکب اتوماتیک. ربات‌ها به‌صورت خودکار دارایی‌های سودده را شناسایی کرده و ریسک و پرتفوها را مدیریت می‌کنند.",800,392,478,22,"right","b",z=6, **{"in":IN("r",.42,.7,dist=90,o=0)}),
      T("عملکرد گذشته تضمین‌کننده نتایج آینده نیست. سودها بر اساس شرایط بازار متغیر است.",755,708,523,13,"right","b",z=6, **{"in":IN("r",.55,.8,dist=30,o=0)}),
    ]
    draws = [P("M670,385 H715 V320 H755",a=.5,b=.7), P("M0,690 H1140 C1250,690 1260,612 1376,612",color="#14a37f",w=2.6,a=.4,b=.9)]
    return page("FA 07 — Algorithmic Discipline", items, draws)

def fa08():
    load(8, f"{RAW}/fa-8.png")
    glass = (f'<div style="{GLASS}">'
             f'<div style="font:800 54px Inter,system-ui,sans-serif;color:#0f7a5c;letter-spacing:-.01em">{LTR("193.02%")}</div>'
             f'<div style="font:800 38px Inter,system-ui,sans-serif;color:#14a37f;margin-top:8px">{LTR("856.09 USDT")}</div></div>')
    items = [
      PHONE(8, "phone",[200,75,320,650], IN("l",0,.36,dist=300,r=-6), OUT("l",.86,1,dist=200)),
      HTML([520,205,330,355], glass, IN("r",.2,.55,dist=200,s=.7,o=0)),
      HTML([0,716,1376,52], wave_svg(96,1376,52,"#14a37f"), {"a":.3,"b":.6,"o":0,"s":.7}),
      T("تسخیر قله‌های نوسان بازار",890,150,405,40,"right","h",z=6, **{"in":IN("r",.3,.6,dist=120,o=0)}),
      T("شکار لحظه‌ای نوسانات شدید بازار در بازارهای اسپات معادل تتر، با تکیه بر سرعت پردازش کلان‌داده و خروج به‌موقع پیش از افت قیمت.<br><br><span style=\"font-size:.82em\">عملکرد گذشته تضمین‌کننده نتایج آینده نیست. سودها بر اساس شرایط بازار متغیر است.</span>",858,332,437,22,"right","b",z=6, **{"in":IN("r",.42,.7,dist=90,o=0)}),
    ]
    draws = [P("M615,215 L395,300",a=.5,b=.7), P("M560,400 L330,320",a=.55,b=.75)]
    return page("FA 08 — Conquering the Peaks", items, draws)

def fa09():
    load(9, f"{RAW}/fa-9.png")
    items = [
      PHONE(9, "phone",[100,60,305,660], IN("l",0,.36,dist=280,r=-7), OUT("l",.86,1,dist=200)),
      IMG(9,"magnifier",[410,245,280,230], IN("r",.14,.5,dist=160,r=160,s=.6,o=0)),
      HTML([0,626,1376,80], wave_svg(88,1376,80,"#14a37f"), {"a":.25,"b":.6,"o":0,"s":.7}, z=1),
      T("اسکن بلادرنگ، تحلیل چندبُعدی",735,230,555,38,"right","h",z=6, **{"in":IN("r",.2,.5,dist=130,o=0)}),
      T("موتور محاسباتی IBO-TS با بررسی هم‌زمان صدها نمودار، <b>پراکندگی تغییرات بازار</b> را تحلیل کرده و تنها در نقاطی <b>با احتمال برد بالا</b> وارد معامله می‌شود.",750,362,540,24,"right","b",z=6, **{"in":IN("r",.32,.62,dist=100,o=0)}),
    ]
    return page("FA 09 — Instant Scanning", items, [])

if __name__ == "__main__":
    which = sys.argv[1:] or ["02","03","04","05","06","07","08","09"]
    fns = {"02":fa02,"03":fa03,"04":fa04,"05":fa05,"06":fa06,"07":fa07,"08":fa08,"09":fa09}
    os.makedirs("out_fa", exist_ok=True)
    for k in which:
        html = fns[k]()
        path = f"out_fa/ibots-fa-{k}.html"
        open(path,"w",encoding="utf-8").write(html)
        print(path, round(os.path.getsize(path)/1024), "KB")

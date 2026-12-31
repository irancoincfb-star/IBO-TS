# build/ — بازتولید اسلاید EN-01 (و الگو برای بقیه)

منبع حقیقت برای کد است. فایل‌های باینری (PNG/WEBP/HTML بزرگ) در ریپو نیستند؛ با این مراحل دوباره ساخته می‌شوند.

## پیش‌نیاز
- پایتون ۳ با `pip install --break-system-packages rembg onnxruntime opencv-python-headless pillow playwright`
- مدل U2-Net: `curl -sSL -o ~/.u2net/u2net.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx`
- منبع اسلاید از ریپو (عمومی): `https://raw.githubusercontent.com/irancoincfb-star/IBO-TS/main/marketing/store-screenshots/en/IBO-TS_Global_Slide_1.png`

## مراحل
1. دریافت: `curl -sS -o en/ibots-01-src.png <raw URL بالا>`
2. برش لایه‌ها با `cut.py` (`x,y,w,h` — نه x2,y2):
   - `python3 cut.py en/ibots-01-src.png layers/en/ibots-01-phone.png 190,75,495,690`
   - `python3 cut.py en/ibots-01-src.png layers/en/ibots-01-bubble18.png 556,152,205,200`
   - `python3 cut.py en/ibots-01-src.png layers/en/ibots-01-logo.png 1185,30,130,125`
3. تبدیل به WEBP (کیفیت ۹۰، alpha 95) در `layers/en/`.
4. `python3 build_en01.py` → `ibots-01-en.html`.
5. تست: Playwright روی `file://…` با ۵ موقعیت اسکرول؛ خطای JS=۰، درخواست خارجی=۰.

## خطاهای شناخته‌شده (تجربه‌شده)
- برش لوگو با `x2,y2` اشتباه بود؛ همیشه `x,y,w,h`.
- جعبه‌ی حباب ۱۸ اگر بزرگ باشد، متن عنوان را هم برمی‌دارد. جعبه‌ی `556,152,205,200` درست است.
- عنوان ۴۶px در عرض ۵۷۷ سه خط می‌شود و روی متن می‌افتد. برای EN-01: ۴۰px، عرض ۶۰۰، top=238، متن top=448.

## الگو برای EN-02..09
مختصات هر لایه در `HANDOFF.md` (بخش «مختصات اسلایدهای EN») است. متن را HTML بنویس (نه OCR). حرکت فقط `transform` و `opacity` و `stroke-dashoffset`.

# FA_FIX_STATUS — بازسازی و اصلاح FA (به‌روز: 2026-12-31 ~10:25 UTC)

## نتیجه
- `build/build_fa.py` (سورس، از قبل اصلاح‌شده) **اجرا شد** و ۸ اسلاید FA (02..09) ساخته شد.
- `build/engine.html` (قالب موتور، قبلاً در ریپو نبود) **اضافه شد** (کامیت `f52e7a8`).
- تست Playwright: خطای JS = ۰، درخواست خارجی = ۰ برای هر ۸ فایل.
- بررسی بصری: هر اسلاید با موکاپ اصلی مقایسه شد.
- خروجی‌ها در `/mnt/user-data/outputs/` (ibots-fa-02..09.html و engine.html) هستند. **آپلود دستی به `logs/ibots-ramotale/outputs/` لازم است**: https://github.com/irancoincfb-star/IBO-TS/upload/main/logs/ibots-ramotale/outputs
  (فایل‌های `outputs/ibots-fa-0N.html` در ریپو هنوز نسخه‌ی قدیمی و معیوب هستند تا آپلود جدید جایگزین شود.)

## باگ‌های لیست‌شده — وضعیت
| باگ | وضعیت |
|---|---|
| محتوای FA-03..09 با اسلاید متناظر EN اشتباه بود | اصلاح شده و تأیید بصری شد (هر ۷ اسلاید عنوان و متن درست دارند) |
| لوگوهای صرافی FA-02 (Binance/Bybit/Bitget) | اصلاح شده؛ اکنون Nobitex / Wallex / Arzplus نمایش داده می‌شود |
| ترتیب عدد/واحد در حباب‌های مالی | اصلاح شده؛ `115,465,494 IRT`، `▲41.77%`، `62,564,054 IRT`، `▲58.57%`، `856.09 USDT` درست‌اند |

## تغییری که در موتور اعمال شد (مهم)
- در `build_fa.py` تصاویر با `OUT(…, d=1)` در پایان اسکرول محو می‌شدند و نمای نهایی خالی بود (گوشی‌ها، کارت‌ها ناپدید می‌شدند).
- در `engine.html` انیمیشن خروج فقط وقتی اعمال می‌شود که `d < 1` باشد؛ نمای نهایی کامل است.

## باقی‌مانده (ناهماهنگی بصری، نه باگ محتوایی)
1. FA-04: داخل تبلت، نمودار رشد (منحنی و شبکه‌ی داخلی) در قالب CSS نیست؛ موکاپ اصلی نمودار واقعی دارد.
2. موج‌های پایین FA-06 و FA-08/09: در بازسازی به‌صورت میله‌های سبز یکنواخت هستند، نه شکل موج موکاپ.
3. اعداد و متن: بازبینی ادبی و املایی توسط مالک توصیه می‌شود.

## دستور بازسازی (برای تکرار)
```
cd logs/ibots-ramotale
mkdir -p fonts famock
curl -sSLg -o fonts/Vazirmatn.woff2 "https://github.com/rastikerdar/vazirmatn/raw/master/fonts/webfonts/Vazirmatn%5Bwght%5D.woff2"
# famock/fa-1..9.png: کپی از marketing/store-screenshots/fa/ با نام‌های fa-N.png
pip install --break-system-packages rembg onnxruntime opencv-python-headless pillow numpy playwright
mkdir -p ~/.u2net && curl -sSL -o ~/.u2net/u2net.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx
python3 build/build_fa.py 02 03 04 05 06 07 08 09    # خروجی: out_fa/ibots-fa-NN.html
```

## ابزار QA
- `qa.py` (Playwright، chromium): ۴ موقعیت اسکرول (۰، ۳۵٪، ۷۰٪، ۱۰۰٪)، شمارش خطای JS و درخواست خارجی.
- نیاز به `playwright install chromium`.

## گام بعد
1. آپلود دستی فایل‌های `ibots-fa-02..09.html` به `logs/ibots-ramotale/outputs/`.
2. EN-01 تا EN-09 در outputs: مطابق همین قالب `engine.html` بازسازی شوند تا یکنواخت باشند (در حال حاضر EN با موتور دیگری ساخته شده).
3. رفع بندهای باقی‌مانده (نمودار FA-04، موج‌ها).

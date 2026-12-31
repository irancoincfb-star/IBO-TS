# FA_FIX_STATUS — اصلاح باگ‌های FA (ثبت: 2026-12-31 UTC)

## ۱. آنچه در سورس (`build/build_fa.py`) اصلاح شده است — تأییدشده با خواندن کد
| باگ | وضعیت در سورس | محل در کد |
|---|---|---|
| نگاشت محتوای FA-03..09 به EN | اصلاح شده؛ هر تابع محتوای درست را دارد (FA-03=ریاضیات در برابر هیجان، FA-04=مسیر پیوسته رشد، FA-05=اجرای بلادرنگ، FA-06=مستندات شفاف، FA-07=انضباط الگوریتمی، FA-08=تسخیر قله‌ها، FA-09=اسکن بلادرنگ) | `fa03()`..`fa09()` |
| لوگوی صرافی‌های FA-02 (Binance/Bybit/Bitget اشتباه) | اصلاح شده؛ لوگوها از منبع فارسی برش داده می‌شوند، نه از EN | `fa02()`، `IMG(2,"exchanges",…)` |
| ترتیب عدد/واحد در حباب‌های مالی (IRT، %، USDT) | اصلاح شده با `LTR()` (`unicode-bidi:isolate`) | `LTR()` در fa04..fa08 |
| فونت Vazirmatn | اصلاح شده؛ به‌صورت base64 در `@font-face` جاسازی می‌شود | `page()` و `_vazir()` |

**نتیجه:** سورس درست است. خروجی‌های HTML در `logs/ibots-ramotale/outputs/ibots-fa-0N.html` از قبل از این اصلاح هستند و **هنوز با باگ‌ها هستند**. آن فایل‌ها باید با همین سورس دوباره ساخته شوند.

## ۲. آنچه برای بازسازی لازم است و الان در ریپو یا کانتینر نیست
1. `build/engine.html` — قالب موتور مشترک. در `build/` نیست (در ریپو وجود ندارد).
2. `fonts/Vazirmatn.woff2` — از `rastikerdar/vazirmatn` (`webfonts/Vazirmatn[wght].woff2`).
3. تصاویر کامل FA: `famock/fa-1.png` .. `fa-9.png`. اسکریپت این مسیر را انتظار دارد؛ در ریپو نام‌ها `IBO-TS_Algorithmic_Trading_Platform_-_Slide_N.png` و `…(2)_-_Slide_1.png` هستند. باید کپی/تغییر نام شوند.
4. `rembg` با مدل `u2net` (نیاز به اینترنت برای دانلود مدل). در کانتینر نصب نیست و شبکه ندارد.
5. `build/build_en09.py` که STATUS قبلی به آن ارجاع داده در ریپو نیست.

## ۳. دستور بازسازی (روی ماشینی که اینترنت و rembg دارد)
```
cd logs/ibots-ramotale
mkdir -p fonts famock
curl -L -o fonts/Vazirmatn.woff2 "https://github.com/rastikerdar/vazirmatn/raw/master/fonts/webfonts/Vazirmatn[wght].woff2"
# famock/fa-N.png از assets/mockups یا marketing/store-screenshots/fa کپی و نام‌گذاری شوند
pip install rembg opencv-python pillow numpy
python3 build/build_fa.py 02 03 04 05 06 07 08 09
# خروجی در out_fa/ibots-fa-NN.html
```
بعد فایل‌ها را در `logs/ibots-ramotale/outputs/` جایگزین کنید (آپلود: https://github.com/irancoincfb-star/IBO-TS/upload/main/logs/ibots-ramotale/outputs).

## ۴. تأیید بصری لازم است
- FA-02: لوگوهای Nobitex / Wallex / Arzplus را در خروجی نگاه کنید. مختصات `[145,520,385,110]` باید روی موکاپ فارسی تأیید شود.
- FA-03..09: عنوان و متن باید با تصویر گوشی/نمودار همان اسلاید بخواند.
- حباب‌های مالی: `115,465,494 IRT`، `▲41.77%`، `856.09 USDT` باید ترتیب درست داشته باشند.

## ۵. وضعیت این نشست
- بازسازی انجام نشد: ابزار (`rembg`، `engine.html`، فونت، PNGهای FA) در این کانتینر در دسترس نیست و شبکه‌ی bash بسته است.
- خروجی‌های قدیمی در `outputs/` دست‌نخورده ماندند و هنوز باگ دارند.

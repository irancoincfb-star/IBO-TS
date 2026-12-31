# SESSION_HANDOFF — IBOTS × Ramotale (ثبت: 2026-12-31 ~11:05 UTC)

> این فایل تحویل اصلی است. هر AI بعدی باید **اول این فایل** را بخواند، بعد `STATUS_LATEST.md`، `FA_FIX_STATUS.md`، `upload_v2/README.md`، و `progress.csv`. بدون سؤال پرسیدن از کاربر ادامه بده؛ اگر کاری فقط با دست کاربر ممکن است، دقیقاً لینک و یک قدم بگو و همان‌جا نگه دار.

## ۱. هدف نهایی
- یک سیستم اسکرول‌محور شبیه ویدیو (بدون 3D/WebGL، فقط transform/opacity/stroke-dashoffset) برای معرفی IBO-TS.
- دو نسخه: **EN** روی دامنه‌ی `.com` و **FA** روی دامنه‌ی `.ir`.
- مجموعه‌ی یکدست: اسلایدها به ترتیب مثل یک ویدیو پشت هم پخش شوند؛ گذار بین اسلایدها نرم باشد؛ موبایل‌ها کامل (بدون بریدگی لبه‌ها) نمایش داده شوند؛ زاویه و مکان موبایل بین اسلایدها هماهنگ شود.
- ریسپانسیو کامل: تبلت، موبایل، مانیتور، وایدسکرین.
- دیپلوی: Vercel (روی ریپو `irancoincfb-star/IBO-TS`، root = `logs/ibots-ramotale/upload_v2` یا `outputs/`)، بعد اتصال دامنه‌ها توسط کاربر.

## ۲. تصمیم‌های قطعی کاربر
1. بدون 3D/WebGL. قالب و قوانین در `MASTER_PROMPT.md` (نسخه ۲.۲) و `HANDOFF.md`.
2. متن‌ها HTML باشند، نه OCR؛ غلط‌های موکاپ اصلاح شوند.
3. ترتیب کار: **EN اول (۱ تا ۹)، سپس FA**. (در گفتگوی بعدی کاربر FA deck را خواست؛ FA را هم بدون مانع ادامه بده.)
4. خروجی‌ها: HTML تک‌فایلی؛ نام‌گذاری `ibots-fa-NN.html`، `ibots-fa-deck.html`، و برای EN `ibots-NN-en.html`.
5. کاربر بعد از هر دستور سؤال تکراری نمی‌خواهد؛ آنچه قابل انجام است خودت انجام بده، و فقط موارد دستی را با لینک بگو.
6. تمام پیشرفت‌ها و تصمیم‌ها باید در ریپو ثبت شوند (این فایل و `progress.csv`).

## ۳. درصد پیشرفت (تخمین صادقانه)
- کلی: **~45٪**
- FA: ۸ اسلاید (02..09) ساخته شده با موتور جدید و قالب یکسان؛ FA-01 هنوز در موتور جدید نیست (فقط HTML دستی قدیمی در `outputs/` بود و حذف شد).
- دک یکپارچه FA (`ibots-fa-deck.html`): ساخته شد، تست Playwright بدون خطای JS و درخواست خارجی.
- EN: ۹ فایل HTML در `outputs/` (روی موتور دستی قدیمی) هستند؛ یکپارچه نیستند.
- دیپلوی: ناتمام (اتصال Vercel↔GitHub).

## ۴. وضعیت فایل‌ها (ریپو)
- `logs/ibots-ramotale/upload_v2/` — ۱۱ فایل آپلود شده توسط کاربر، sha برابر با نسخه‌ی محلی (تأیید شد):
  - `build_fa.py` (sha `8ae946…`) → باید در `build/` باشد (فعلاً در `build/` نیست؛ نسخه‌ی قدیمی حذف شد)
  - `engine (1).html` (sha `14bcc0…`) = `build/engine.html` فعلی
  - `ibots-fa-02 (1).html` … `ibots-fa-09 (1).html` (با موبایل اصلاح‌شده)
  - `ibots-fa-deck.html` (sha `8c87c5…`)
  - نام‌های «(۱)» به‌دلیل تداخل است؛ تغییر نام فقط دستی در رابط گیت‌هاب.
- `logs/ibots-ramotale/build/`: `deck.py`، `deck_template.html`، `engine.html`، `cut.py`، `phone_frame.py`، `build_en01..05.py` (قدیمی)، `LAYERS_MANIFEST.csv`، `README.md`.
- `logs/ibots-ramotale/outputs/`: `engine.html` (جدید)، `ibots-01..09-en.html` (قدیمی، ناهمگون)، `ibots-fa-01.html` (قدیمی، حذف‌نشده). **FA-02..09 قدیمی حذف شدند** (کامیت‌های `42bd645` تا `2801c65`).
- `logs/ibots-ramotale/assets/mockups/`: ۱۹ فایل (۹ EN، ۹ FA، ۱ لوگو/بنر `Internet_…_11.jpeg`). تصاویر FA/EN در `marketing/store-screenshots/{fa,en}/` (1376×768).
- `logs/ibots-ramotale/CANVA_IDS.md`، `FA_FIX_STATUS.md`، `STATUS_LATEST.md`، `progress.csv`، `RUNBOOK.md`، `HANDOFF.md`، `MASTER_PROMPT.md`.

## ۵. کامیت‌های مهم (ترتیب زمانی)
- `f52e7a8` engine.html (قالب موتور؛ انیمیشن خروج فقط `d<1`)
- `0b812ac` / `52a44d5` FA_FIX_STATUS
- `3332b2a` deck_template.html، `7d48353` deck.py
- `42bd645`…`2801c65` حذف FA-02..09 قدیمی؛ `df76767` حذف build_fa.py قدیمی
- `b246141` / `702eeea` upload_v2/README.md (مانیفست و md5)

## ۶. موانع (و نوع رفع)
1. **Canva**: سهمیه‌ی حساب قبلی تمام شد؛ حساب جدید هم بعد از ۴ جداسازی به سهمیه رسید. Canva دیگر مسیر کار نیست (`CANVA_IDS.md`).
2. **Vercel↔GitHub**: ابزار Vercel نمی‌تواند فهرست نام‌های گیت‌هاب را بگیرد (403 `github_response_error`). پروژه روی `irancoincfb-star/IBO-TS` ساخته نشد. **رفع (کاربر):** اپ Vercel را برای حساب `irancoincfb-star` نصب/مجاز کند: https://github.com/apps/vercel و https://vercel.com/account/integrations. بعد از آن: `create_git_project` با `repo=irancoincfb-star/IBO-TS`، `rootDirectory=logs/ibots-ramotale/upload_v2`، `teamId=team_yypGDRlczOIWXVWwLT9mE9CA` (تیم IBO-TS).
3. **آپلود فایل‌های بزرگ HTML**: ابزار GitHub متنی است؛ فایل‌های >~50KB را نمی‌توان از طریق این ابزار پوش کرد. کاربر آپلود دستی می‌کند: https://github.com/irancoincfb-star/IBO-TS/upload/main/logs/ibots-ramotale/upload_v2
4. **Git push از کانتینر**: توکن ندارد. Bash به `github.com` و `raw.githubusercontent.com` دسترسی دارد (فقط خواندن).
5. **Rembg**: مدل `u2net` در `~/.u2net/u2net.onnx` نصب است (کانتینر با اینترنت). برای موبایل‌ها دیگر rembg استفاده نمی‌شود (برش مستطیلی + ماسک گوشه‌ها).
6. **ابزار RailCore**: مربوط به راه‌آهن هند؛ به این پروژه ربط ندارد، استفاده نشد.

## ۷. باگ‌ها و باقی‌مانده‌ها (وضعیت فعلی)
- FA-02..09: محتوا و لوگوها و ترتیب عدد/واحد اصلاح شده؛ موبایل کامل. هاله‌ی بسیار کم‌رنگ دور گوشه‌ها.
- FA-04: داخل تبلت نمودار رشد واقعی نیست (CSS ساده). نیاز به قاب/نمودار واقعی.
- موج‌های پایین FA-06/08/09: به‌صورت میله‌های یکنواخت؛ باید شکل موج موکاپ شود.
- یکدست‌سازی زاویه و مکان موبایل بین اسلایدها: **هنوز انجام نشده**. برنامه: موبایل با «نقطه‌ی لنگر» ثابت (مکان و اندازه‌ی یکسان)، متن‌ها بسته به سمت موبایل جابه‌جا؛ گذار: موبایل قبلی محو → موبایل بعدی پررنگ‌شدن از همان لنگر.
- ریسپانسیو: هنوز نساخته شده (فقط scale-to-fit در قالب). نیاز: نقاط شکست و چیدمان تبلت/موبایل/مانیتور/وایدسکرین.
- EN-01..09: روی موتور قدیمی؛ باید با `build_fa.py` مشابه (ساخت `build_en.py` با همان موتور و ITEMS/DRAWS) بازسازی شوند. مختصات EN در `HANDOFF.md`.
- FA-01: در `build_fa.py` تابع `fa01()` وجود ندارد؛ باید مشخصات آن ساخته شود.
- دک یکپارچه فقط FA 02..09 دارد.

## ۸. گام‌های بعدی (به ترتیب، بدون پرسش)
1. کاربر: اپ Vercel را روی حساب `irancoincfb-star` فعال کند (لینک بالا). **تا این کار نشده، دیپلوی ممکن نیست.**
2. کاربر: فایل‌های `upload_v2/*` را بررسی کند (md5 در `upload_v2/README.md`).
3. AI: اگر فایل‌ها هستند، `build_fa.py` را به `build/` منتقل/کامیت کند (اگر کوچک است) و `deck.py` را دوباره اجرا کند.
4. AI: موبایل لنگر ثابت در `build_fa.py` (FA-02..09) و گذار «محو→پررنگ از لنگر» در `deck_template.html`.
5. AI: موتور ریسپانسیو: نقاط شکست، حالت پرتره (موبایل) با cover یا crop هوشمند، حالت لندسکیپ، و fit برای مانیتور/وایدسکرین.
6. AI: `build_en.py` برای EN-01..09 با همان موتور؛ سپس `deck_en.py` برای دک EN.
7. AI: `fa01()` و دک کامل FA (01..09).
8. AI: Vercel: پس از فعال‌شدن اپ، ساخت پروژه‌ی `ibots-fa-deck` و `ibots-en-deck` (دو پروژه یا دو مسیر) با root مناسب؛ دامنه‌ها (`.com` و `.ir`) را کاربر در DNS وصل کند.
9. به‌روزرسانی `progress.csv` و این فایل بعد از هر مرحله.

## ۹. دستورهای بازسازی
```
cd logs/ibots-ramotale
mkdir -p fonts famock
curl -sSLg -o fonts/Vazirmatn.woff2 "https://github.com/rastikerdar/vazirmatn/raw/master/fonts/webfonts/Vazirmatn%5Bwght%5D.woff2"
cp ../../marketing/store-screenshots/fa/IBO-TS_Algorithmic_Trading_Platform_-_Slide_N.png famock/fa-N.png   # N=2..9
cp "../../marketing/store-screenshots/fa/IBO-TS_Algorithmic_Trading_Platform_(2)_-_Slide_1.png" famock/fa-1.png
pip install --break-system-packages rembg onnxruntime opencv-python-headless pillow numpy playwright
python3 -m playwright install chromium
python3 build/build_fa.py 02 03 04 05 06 07 08 09    # -> out_fa/
python3 build/deck.py                                 # -> out_deck/ibots-fa-deck.html
```
QA: Playwright روی `file://` با چند موقعیت اسکرول؛ خطای JS=۰ و درخواست خارجی=۰.

## ۱۰. اصول
- هیچ کار تکراری نکن؛ از آخرین نقطه ادامه بده.
- هر اقدام را قبل از پایان نوبت در همین فایل یا `progress.csv` ثبت کن.
- کاری که فقط کاربر می‌تواند انجام دهد، با یک لینک و یک قدم گفته شود؛ بقیه خودکار.

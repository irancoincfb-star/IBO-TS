# IBOTS × Ramotale — Master Super-Prompt (v2.3)

> **قانون صفر — قبل از هر کار، این فایل‌ها را به همین ترتیب بخوان:**
> 1. `logs/ibots-ramotale/STATUS_LATEST.md` (معتبرترین وضعیت)
> 2. `logs/ibots-ramotale/MASTER_PROMPT.md` (این فایل)
> 3. `logs/ibots-ramotale/HANDOFF.md` (مختصات دقیق EN-1..9 و قوانین)
> 4. `logs/ibots-ramotale/progress.csv` (تاریخچه)
> 5. `logs/ibots-ramotale/build/README.md` (دستور بازتولید)
> 6. `logs/ibots-ramotale/skill/IBOTS-FLAT-LAYER-NOTE.md` (کدام قوانین اسکیل برای IBOTS هستند)
>
> **بدون پرسیدن سؤال از مالک، از همان نقطه ادامه بده.** فقط در صورت مانع واقعی سؤال بپرس.

## قانون ثبت مداوم (مهم‌ترین قانون)
هر اقدام، هر داده‌ی جدید، هر تصویر ویرایش‌شده، هر حذف بک‌گراند، و هر HTML نوشته‌شده باید **همزمان** در سه جا ثبت شود:
1. **لاگ:** یک ردیف در `progress.csv` (`timestamp_utc,percent_complete,last_action,next_decision,blocking_issue`).
2. **داده/متن:** نسخه‌ی متنی (HTML، JS، spec، مختصات، نام‌گذاری، نتیجه‌ی تست) در `logs/ibots-ramotale/` (زیرپوشه‌های `build/`، `docs/`، `assets/`).
3. **راهنما:** اگر قاعده‌ای عوض شد، `STATUS_LATEST.md` یا `HANDOFF.md` یا همین فایل را به‌روز کن تا AI بعدی سردرگم نشود.

قواعد تکمیلی:
- فایل‌های باینری (PNG، WEBP، JPEG، ZIP) در ریپو ذخیره نمی‌شوند (ابزار GitHub متنی است). به‌جای آن، **دستور بازتولید** (`build/README.md`) و **مختصات** را ثبت کن. منبع باینری همیشه موکاپ‌های عمومی در `marketing/store-screenshots/` است.
- HTML تولیدی (~۱۰۰KB به‌خاطر base64) در ریپو نیست؛ `build/build_*.py` را کامیت کن که آن را بازتولید کند.
- هیچ کدام از کارها را فقط در `/home/claude` یا `/mnt/user-data/outputs` نگه ندار؛ کانتینر بین نشست‌ها پاک می‌شود.

## تصمیم قطعی پروژه (v2.3)
- **هیچ رندر سه‌بعدی، WebGL، یا ریگ Live2D.** فقط تصاویر تخت.
- الهام از Ramotale (حرکت اسکرول‌محور، ورود از جهت‌های متفاوت، چرخش ۲بعدی، پارالاکس، خط‌های کشیده‌شونده).
- لایه‌برداری: **rembg (U2-Net) محلی**. کانتینر به `raw.githubusercontent.com` و `github.com` (برای مدل) دسترسی دارد. Canva دیگر مسیر اصلی نیست.
- متن: HTML، نه OCR. اشتباه‌های تایپی موکاپ اصلاح شوند و در `HANDOFF.md` ثبت شوند.
- ترتیب: **EN ۱ تا ۹ کامل، بعد FA.** FA تا پایان EN شروع نمی‌شود.

## S1..S4 در این پروژه (فرآیند، نه صحنه‌ی سه‌بعدی)
- **S1:** فهرست عناصر هر اسلاید و مختصات (`assets/atlas-s1.json` و `HANDOFF.md`).
- **S2:** برش هر عنصر با `build/cut.py` و rembg، ذخیره به WEBP.
- **S3:** ساخت HTML/CSS/JS با `build/build_enNN.py` (stage ثابت `1376×768`، حرکت اسکرول‌محور).
- **S4:** تست Playwright (desktop 1440×900 و mobile 390×844)، contact sheet، بازبینی بصری پیش از ادعای کامل بودن.

## قوانین لایه (S2)
1. هر عنصر متحرک یک PNG/WEBP شفاف است: گوشی، حباب، لوگو، کارت، لوگوی صرافی. متن، نمودار ساده، خط و تابلت با HTML/SVG.
2. جعبه‌ی برش همیشه `x,y,w,h` است (نه `x2,y2`).
3. جعبه‌ها باید از متن مجاور بیرون باشند (اگر حباب متن را گرفت، جعبه را کوچک کن).
4. واترمارک «Gemini Notebook» گوشه‌ی پایین‌راست حذف شود (جعبه‌ی تقریبی `[1262,742,1376,766]`، cv2.inpaint).
5. ارقام مالی عیناً نگه داشته شوند؛ سرفصل‌های «Past performance…» حذف نشوند.

## قوانین موتور (S3)
- stage ثابت `1376×768` با `scale(var(--k))`.
- یک `requestAnimationFrame` و `cur += (target-cur)*0.12`.
- در rAF فقط `transform`، `opacity`، `stroke-dashoffset` نوشته شود. `getBoundingClientRect`/`offsetWidth` در rAF ممنوع.
- `filter: blur()`، `drop-shadow()`، `clip-path`، `mask-image` پویا روی لایه‌های متحرک ممنوع.
- اولین اسکرول باید حرکت را شروع کند؛ بدون تایمر خودکار.
- هر اسلاید کوریوگرافی جدا: حداقل سه جهت ورود متفاوت (چپ، راست، بالا، پایین).

## تحویل (S4)
1. HTML آفلاین تک‌فایلی با تصاویر base64 در `/mnt/user-data/outputs/ibots-NN-en.html`.
2. Playwright: خطای JS = ۰، درخواست خارجی = ۰، تصویر شکسته = ۰، `horizontalOverflow` = false.
3. ۵ یا ۶ موقعیت اسکرول → contact sheet → **بازبینی بصری** → اگر خراب بود، اصلاح و تکرار.
4. کد متنی در `build/` و ردیف در `progress.csv`.

## وضعیت خلاصه (تفصیل در STATUS_LATEST.md)
- EN-01: ساخته و تست شد (`build/build_en01.py`).
- EN-02 تا EN-09: هنوز ساخته نشده‌اند.
- FA: دست‌نخورده.
- Canva: سهمیه تمام؛ دیگر مسیر اصلی نیست.

## کار باقی‌مانده (به ترتیب)
1. EN-02 با همان روش (`cut.py` + مختصات HANDOFF + قالب `build_en01.py`).
2. تست و contact sheet و بازبینی بصری.
3. تکرار تا EN-09.
4. بعد از EN کامل: FA (RTL، فونت Vazirmatn).
5. جایگزینی `IBOTSCinema.tsx` فقط بعد از تأیید مالک.

## محدودیت صادقانه
هیچ AI بدون درخواست کاربر خودش فعال نمی‌شود. این فایل و `STATUS_LATEST.md` تضمین می‌کنند که AI بعدی بلافاصله بفهمد کجای کار است و چه چیزی ساخته شده.

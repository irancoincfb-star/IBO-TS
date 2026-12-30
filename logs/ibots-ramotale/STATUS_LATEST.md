# STATUS_LATEST — IBOTS × Ramotale (2026-12-30 ~18:58 UTC)

> این فایل وضعیت واقعی‌تر از بخش «وضعیت» داخل HANDOFF.md است. اگر تناقضی بود، این فایل را معتبر بدان. بعد از این، HANDOFF.md و progress.csv را هم بخوان.

## ۱. درصد پیشرفت: ۴۰٪

## ۲. آنچه روی ریپو هست (تأیید شده با خواندن مستقیم در این نشست)
- `logs/ibots-ramotale/HANDOFF.md` — قوانین و مختصات EN-1..EN-9 (بخش «وضعیت» آن قدیمی است)
- `logs/ibots-ramotale/MASTER_PROMPT.md` — نسخه ۲.۲، تصمیم قطعی «بدون 3D/WebGL»
- `logs/ibots-ramotale/progress.csv` — تاریخچه؛ آخرین ردیف‌ها: 18:45Z (۴۰٪) و 18:56Z (ثبت این نشست)
- `logs/ibots-ramotale/skill/SKILL.md` و `skill/ADAPTATION-IBOTS.md` — اسکیل Ramotale؛ قسمت‌های WebGL/3D کنار گذاشته شده‌اند (طبق ADAPTATION)
- `logs/ibots-ramotale/skill/references/` — **خالی** است (فایل‌ها در ریپو نیستند)
- `logs/ibots-ramotale/ramotale-main.zip` — باینری ۵۰KB، در این نشست باز نشد
- `logs/ibots-ramotale/assets/MANIFEST.md`, `DRIVE_LINKS.md`, `DRIVE_LINKS.txt`, `atlas-s1.json`
- `logs/ibots-ramotale/assets/mockups/` — **۳۱ فایل تصویری موجود است** (EN: `IBO-TS_Global_Slide_1..9.png`؛ FA: `IBO-TS_Algorithmic_Trading_Platform_-_Slide_2..12.png` و `(2)_-_Slide_1.png`؛ و ۱۰ فایل JPEG به نام `Internet_20261208_125544_{2..11}.jpeg`). کامیت مرجع: `de54d09`.
- `logs/ibots-ramotale/build/` — **وجود ندارد**. `engine.html` و `ibots-01-en.html` در ریپو نیستند.
- `marketing/store-screenshots/{en,fa,en-lowres-duplicate}/` — در main (از PR #5 که هنوز merge نشده، باید بررسی شود که اینجا هست یا نه)

## ۳. پوشه‌ی «mockups ENFA» (گفته‌ی مالک)
در main، در `logs/ibots-ramotale/`، در `assets/`، در `marketing/`، و در شاخه‌ی `feat/entry-mockups` پیدا نشد. ساختار مشابهی که در MANIFEST توصیف شده (`en/ibots-01..09.png`, `fa/ibots-01..09.png`) در ریپو وجود ندارد. احتمال زیاد روی سیستم مالک یا در کانتینر قبلی است و باید پوش شود. تا آن زمان، منبع معتبر همان ۳۱ فایل `assets/mockups/` است.

## ۴. موانع فعلی
- شبکه‌ی کانتینر غیرفعال است: دانلود Drive و اجرای rembg/Playwright ممکن نیست.
- GitHub web fetch به صفحات tree گیت‌هاب اجازه نمی‌دهد (ROBOTS)؛ باید از MCP GitHub استفاده شود.
- Canva: S2 فقط برای ibots-01 شروع شده و لایه‌ها هنوز بازبینی نشده.

## ۵. گام بعد (به ترتیب)
1. تأیید وجود/نبود پوشه‌ی ENFA با مالک (یا پوش آن به ریپو).
2. ساخت `logs/ibots-ramotale/build/` و کامیت `engine.html` و `ibots-01-en.html` (متن HTML، نه تصویر).
3. ساخت لایه‌های PNG شفاف برای EN-2..EN-9 از `assets/mockups/IBO-TS_Global_Slide_N.png` (نیاز به شبکه یا ابزار خارج از این کانتینر).
4. FA-01 با آینه‌سازی RTL.
5. تست Playwright (۶ موقعیت اسکرول، خطا=۰، درخواست خارجی=۰) و ثبت در progress.csv.

## ۶. اصلاحات این نشست
- ادعای قبلی «assets/mockups خالی است» **نادرست** بود؛ فایل‌ها موجودند.
- ادعای قبلی «build/ در ریپو» — درست است؛ build/ وجود ندارد.

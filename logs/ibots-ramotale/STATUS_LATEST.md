# STATUS_LATEST — IBOTS × Ramotale (v2.5، 2026-12-31 ~08:56 UTC)

> اول بخوان: `RUNBOOK.md` → این فایل → `progress.csv` → `build/build_en09.py` (الگوی کامل برای EN و FA).

## وضعیت واقعی (از ریپو و کانتینر)
- `outputs/` در ریپو: `ibots-01-en.html` تا `ibots-08-en.html` (آپلود شده توسط مالک).
- EN-09: در کانتینر ساخته و تست شد (`ibots-09-en.html`، 270 KB، PNG لایه‌ی گوشی، دایره‌ی سود HTML). **هنوز در ریپو نیست؛ مالک آپلود می‌کند.**
- EN-01 نسخه‌ی v2 (لوگوی چرخان + دو نبض): `ibots-01-en-v2.html` در کانتینر (نسخه‌ی ریپو دست‌نخورده).
- EN-06..08: در ریپو هستند ولی در این نشست بازبینی نشده‌اند.
- FA-01 تا FA-09: شروع شده (پس از EN-09، طبق دستور مالک با همان کدینگ EN).
- درصد پیشرفت: ۹۴٪ (EN کامل؛ FA در حال انجام).

## تصمیم‌های قطعی
1. بدون 3D/WebGL. حرکت فقط اسکرول‌محور با transform/opacity/stroke-dashoffset.
2. برش: `cut.py` (rembg u2net) برای لوگو/دایره‌ها؛ `phone_frame.py` (ماسک گرد) برای گوشی؛ گوشی به‌صورت PNG بدون فشرده‌سازی.
3. دایره‌ی سود در EN-09 دایره‌ی CSS است و عدد داخل آن HTML است.
4. متن: HTML، نه OCR؛ غلط‌های موکاپ اصلاح شوند.
5. ترتیب: EN ۱ تا ۹ کامل، سپس FA ۱ تا ۹ با همان کد و حرکت؛ فقط متن فارسی/RTL و فونت فرق دارد.
6. خروجی: HTML تک‌فایلی در `/mnt/user-data/outputs/` و هر فایل بلافاصله با present_files؛ مالک آپلود دستی به `logs/ibots-ramotale/outputs/` را انجام می‌دهد.
7. EN-01 نسخه‌ی v2 (لوگوی چرخان + نبض) را باید مالک تأیید کند و سپس جایگزین کند؛ تا آن زمان ریپو نسخه‌ی قبلی را دارد.

## گام بعد
- FA-01 تا FA-09 به ترتیب. برای هر اسلاید: مختصات از موکاپ FA (`assets/mockups/IBO-TS_Algorithmic_Trading_Platform_...png`) با بازبینی بصری، برش، ساخت HTML، تست Playwright، و ثبت در `progress.csv`.
- آپلود دستی توسط مالک: `https://github.com/irancoincfb-star/IBO-TS/upload/main/logs/ibots-ramotale/outputs`

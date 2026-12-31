# STATUS_LATEST — IBOTS × Ramotale (v2.4، 2026-12-31 ~08:40 UTC)

> اول بخوان: `RUNBOOK.md` (دستورالعمل و مبنای راه) → این فایل → `progress.csv` → `build/build_en02.py`.

## وضعیت واقعی (از ریپو)
- ریپو: `logs/ibots-ramotale/outputs/ibots-01-en.html` (99873 B) و `ibots-02-en.html` (94601 B) وجود دارند. (تایید شد.)
- EN-01: تمام.
- EN-02: تمام.
- EN-03 تا EN-09: شروع نشده.
- FA: شروع نشده (فقط بعد از EN کامل).
- درصد پیشرفت: ۷۰٪ (با دو اسلاید کامل از ۱۸).

## تصمیم‌های قطعی
1. بدون 3D/WebGL. حرکت فقط اسکرول‌محور و با transform/opacity/stroke-dashoffset.
2. برش با rembg (U2-Net) محلی؛ Canva دیگر مسیر نیست.
3. متن با HTML و بدون OCR. اشتباه‌های تایپی موک‌آپ در HTML اصلاح شوند.
4. ترتیب: EN ۱ تا ۹، بعد FA.
5. خروجی تحویلی: HTML تک‌فایلی در `outputs/` و سپس آپلود دستی به `logs/ibots-ramotale/outputs/`.

## فایل‌های مرجع (در ریپو)
- `RUNBOOK.md`، `MASTER_PROMPT.md` (v2.3)، `HANDOFF.md` (مختصات EN)، `progress.csv`، `assets/MANIFEST.md`
- `build/build_en01.py`، `build/build_en02.py`، `build/cut.py`، `build/README.md`، `build/LAYERS_MANIFEST.csv`
- `outputs/ibots-01-en.html`، `outputs/ibots-02-en.html`
- `skill/IBOTS-FLAT-LAYER-NOTE.md`

## گام بعد
- EN-03 با مختصات: phone `[100,60,305,660]`، magnifier-chart `[410,245,280,230]`، موج پایین `y≈30..700`. متن با HTML، اصلاح داریندگی («انتشار»، «تشخیص»).

# STATUS_LATEST — IBOTS × Ramotale (به‌روز: 2026-12-31 ~08:10 UTC)

> معتبرترین وضعیت. ترتیب خواندن: این فایل → `MASTER_PROMPT.md` → `HANDOFF.md` → `progress.csv` → `build/README.md` → `skill/IBOTS-FLAT-LAYER-NOTE.md`.

## ۱. درصد پیشرفت: ۶۲٪

## ۲. تصمیم‌های قطعی
1. تخت و بدون 3D/WebGL (HANDOFF، قانون ۱).
2. لایه‌ها با rembg محلی ساخته می‌شوند؛ Canva دیگر مسیر اصلی نیست (سهمیه‌ی حساب فعلی تمام شده).
3. ترتیب: EN ۱ تا ۹ کامل، بعد FA.
4. هر اقدام، داده، تصویر، HTML و اسکریپت: هم در `progress.csv` ثبت شود، هم متن/اسکریپت در ریپو کامیت شود.

## ۳. وضعیت EN
- EN-01: **ساخته شد و تست شد.** خروجی `/mnt/user-data/outputs/ibots-01-en.html`. بازتولید در `build/README.md`. لایه‌ها: phone `[190,75,495,690]`، bubble18 `[556,152,205,200]`، logo `[1185,30,130,125]`.
- EN-02 تا EN-09: هنوز ساخته نشده‌اند. مختصات هر کدام در `HANDOFF.md`.
- تکراری‌های Canva (طرح‌های `ibots-01..07-en-layers`) هنوز حذف نشده‌اند؛ دیگر مسیر اصلی نیستند.

## ۴. وضعیت FA
کاملاً دست‌نخورده. تا پایان EN شروع نشود.

## ۵. موانع
- Canva: سهمیه تمام شده (غیرفعال از نظر مسیر).
- binary (PNG/WEBP) در GitHub ذخیره نمی‌شود؛ بازتولید از روی سورس عمومی انجام می‌شود.
- لوگوی مستقل (آیکون) هنوز تأیید نشده؛ کاندید: `Internet_20261208_125544_11.jpeg`.

## ۶. گام بعد (به ترتیب)
1. EN-02 با `cut.py` و مختصات `HANDOFF.md`، سپس `build_en02.py` (الگو: build_en01.py).
2. تست Playwright + contact sheet بصری.
3. کامیت متن (`build/`) و ردیف `progress.csv`.
4. تکرار تا EN-09.
5. FA (RTL).

## ۷. فایل‌های مرجع
- `HANDOFF.md`: قوانین و مختصات EN
- `MASTER_PROMPT.md` (v2.3)
- `build/` (cut.py، build_en01.py، README.md)
- `skill/IBOTS-FLAT-LAYER-NOTE.md`
- `CANVA_IDS.md`، `progress.csv`، `assets/MANIFEST.md`

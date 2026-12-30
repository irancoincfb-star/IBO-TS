# تطبیق اسکیل Ramotale برای پروژه‌ی IBOTS

این فایل کنار `SKILL.md` اصلی (در زیپ `ramotale-main.zip`) است و آن را تغییر نمی‌دهد. هر بخشی از اسکیل که با این فایل تناقض دارد، این فایل بر آن مقدم است.

## قانون ثبت مداوم (از MASTER_PROMPT v2.2)
- در ابتدای هر کار: `HANDOFF.md` و `progress.csv` را بخوان.
- حین کار: تصمیم‌ها، مختصات، خطاها و داده‌های جدید را فوراً در `HANDOFF.md` بنویس.
- بعد از هر فایل: نسخه‌ی متنی آن (HTML/JS/spec) را در `logs/ibots-ramotale/build/` کامیت کن.
- پیش از پایان نشست: `HANDOFF.md` را به‌روز کن.

## بخش‌های اسکیل که برای این پروژه کنار گذاشته می‌شوند
- `references/webgl-character-rig.md` (ریگ WebGL)
- `references/webgl-360-surface.md` (سطح استوانه‌ای ۳۶۰)
- `references/scroll-patterns.md` بخش frame sequence و `share.mjs` (فیلم WebP)
- هر بخشی که `three.js` یا `WebGL2` لازم دارد
- `handoff-prompts.md` (تولید پرامپت برای Cursor/Lovable): کنار گذاشته، مگر مالک بخواهد.

## بخش‌هایی که حفظ می‌شوند
- قانون ۵، ۶ و ۷ (بدون reflow در rAF، فقط transform/opacity، Lenis واحد)
- `asset-pipeline.md` برای حذف تکراری‌ها و کراپ RGBA (اما بجای تولید صحنه‌ی مادر، از موک‌آپ‌های تخت شروع می‌شود)
- `engine-60fps.md` برای `measure()` و culling
- `verify-60fps.mjs` بدون بخش WebGL، با معیارهای: خطای JS، درخواست خارجی، تصویر شکسته، overflow افقی، و benchmark اسکرول

## مرجع پروژه
- مختصات و تصمیم‌ها: `logs/ibots-ramotale/HANDOFF.md`
- قانون اصلی: `logs/ibots-ramotale/MASTER_PROMPT.md`
- مسیر موک‌آپ‌ها: `logs/ibots-ramotale/assets/mockups/`

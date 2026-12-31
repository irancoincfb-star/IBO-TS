# upload_v2 — نسخه‌ی جدید FA (ثبت: 2026-12-31 UTC)

این پوشه برای آپلود نسخه‌های جدید است تا با نام‌های قدیمی تداخل نکنند. بعد از آپلود، فایل‌ها را به مقصد نهایی منتقل می‌کنیم.

## فهرست ۱۱ فایل و مقصد
| فایل | مقصد نهایی | حجم (بایت) | md5 |
|---|---|---|---|
| build_fa.py | logs/ibots-ramotale/build/ | 21456 | c911555189c97e0c6570aef64e54ee1d |
| engine.html | logs/ibots-ramotale/build/ (و outputs/ ، که هم‌اکنون همان نسخه است) | 5177 | fa93ef87e83f053a7ee2a935ef8360d1 |
| ibots-fa-02.html | logs/ibots-ramotale/outputs/ | 275482 | 9b7d72e1dbf7e4e3bd19d2838dab9309 |
| ibots-fa-03.html | logs/ibots-ramotale/outputs/ | 213048 | ea888c2d946de8c8ecbf268c432a10b9 |
| ibots-fa-04.html | logs/ibots-ramotale/outputs/ | 156760 | 330ef04dfda06712faef1bdf12f72cec |
| ibots-fa-05.html | logs/ibots-ramotale/outputs/ | 190396 | d074428036a747a0f4f35f0083e09493 |
| ibots-fa-06.html | logs/ibots-ramotale/outputs/ | 204480 | 1f27b4248e1b4e10323698d7ca8569f1 |
| ibots-fa-07.html | logs/ibots-ramotale/outputs/ | 185744 | 3c3667bdfe659b9ab64139a7841fd138 |
| ibots-fa-08.html | logs/ibots-ramotale/outputs/ | 196121 | f8f2f343df3bfaae530406138538168d |
| ibots-fa-09.html | logs/ibots-ramotale/outputs/ | 219058 | 68d42d9d57ffb51dcd05d4835a4a3a82 |
| ibots-fa-deck.html | logs/ibots-ramotale/outputs/ | 568175 | 19a614d6d64ad0ed635bd9ffb93c83c4 |

## وضعیت در ریپو (در لحظه‌ی ثبت)
- فایل‌های FA قبلی در `outputs/` حذف شدند (کامیت‌های 42bd645 تا 2801c65) و `build/build_fa.py` قبلی حذف شد (کامیت df76767).
- نسخه‌های جدید هنوز در ریپو نیستند؛ در جست‌وجو هیچ فایل با نام «(۱)» یا نسخه‌ی جدید پیدا نشد.
- `engine.html` در `outputs/` همان نسخه‌ی جدید است (sha برابر با `build/engine.html`).

## روش بررسی بعد از آپلود
md5 فایل‌های آپلودشده را با جدول بالا مقایسه کنید. اگر فایلی با پسوند «(1)» یا مشابه در ریپو دیده شد، بگویید تا مقصد را اصلاح کنم.

## یادداشت دیپلوی
Vercel را از روی ریپو با root روی `logs/ibots-ramotale/outputs` وصل می‌کنیم؛ بعد از آپلود کامل همه‌ی ۱۰ فایل HTML.

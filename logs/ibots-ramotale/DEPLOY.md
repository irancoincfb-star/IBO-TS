# DEPLOY — Vercel + Cloudflare DNS (به‌روز: 2026-12-31 ~11:25 UTC)

## پروژه
- نام: `ibots-fa-deck` — شناسه: `prj_GD2m9kbKKw7yYOFILCEBwkCqJguc`
- تیم: `irancoincfb-star's projects` (`team_ElFVY6Mns1Bc0GXWvoqvCl0p`)
- ریپو: `irancoincfb-star/IBO-TS` (شاخه‌ی production: `main`)
- Root Directory: `logs/ibots-ramotale/upload_v2`

## دامنه‌ها
- **زنده (FA deck):** https://deck.ibo-ts.ir/ibots-fa-deck.html — HTTP 200، دک فارسی (تأیید شد)
- DNS: در Cloudflare (زون `ibo-ts.ir`، id `a65a66fa…`) رکورد CNAME `deck` → `cname.vercel-dns.com` با پروکسی خاموش (id رکورد `93c717d3…`). Vercel: `misconfigured: false`.
- **نکته‌ی مهم:** ریشه‌ی `ibo-ts.ir` و `www` و `ibo-ts.com` (ریشه و `www`) به سایت زنده‌ی Cloudflare Pages (`ibo-ts.pages.dev`) و `api` به Railway وصل‌اند. **ریکورد ریشه/www را بدون تأیید عوض نکنید.**
- برای `.com` (EN): زیردامنه‌ی پیشنهادی `deck.ibo-ts.com` (هنوز ساخته نشده؛ بعد از ساخت دک EN).

## دیپلوی
- دیپلوی پیش‌نمایش: `dpl_FPSf2PrUZFFXBXvznib71xhXT9t1` (commit `4ea9b55`)
- آدرس پیش‌نمایش: https://ibots-fa-deck-fekxw835z-irancoincfb-star.vercel.app/ibots-fa-deck.html
- Inspector: https://vercel.com/irancoincfb-star/ibots-fa-deck/FPSf2PrUZFFXBXvznib71xhXT9t1

## یادداشت‌ها
- پروژه‌ی `ibo-ts` موجود در همین تیم به همین ریپو وصل است؛ دست نزدیم.
- نام‌های «(۱)» در `upload_v2` بدون تغییر دیپلوی شده‌اند.
- هر push روی `main` دیپلوی جدید می‌سازد.

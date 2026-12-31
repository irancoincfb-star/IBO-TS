# IBOTS — نوت تطبیق اسکیل Ramotale (تخت، بدون 3D)

اسکیل `skill/SKILL.md` برای Ramotale سه‌بعدی است. در این پروژه **فقط الهام** از آن گرفته می‌شود:

## آنچه از اسکیل حذف است (برای IBOTS ممنوع)
- WebGL، Three.js، Live2D، ریگ دِفورمبل، rotateX/rotateY، perspective
- S1..S4 به معنی صحنه‌ی مادر سه‌بعدی (در این پروژه S1..S4 = مراحل فرآیند؛ MASTER_PROMPT را ببین)
- ۳۶۰ درجه‌ی WebGL و شیت ۸ فریمی

## آنچه از اسکیل می‌ماند (با همین قواعد)
- قانون ۲: پس‌زمینه ثابت و کاملاً پوشانده؛ فقط عناصر متحرک جابه‌جا شوند (در قالب stage ثابت ۱۳۷۶×۷۶۸)
- قانون ۵: هیچ `getBoundingClientRect` یا `offsetWidth` داخل rAF؛ مختصات یک‌بار از spec خوانده شوند
- قانون ۶: بدون `filter: blur/drop-shadow/clip-path/mask-image` پویا روی لایه‌های متحرک
- قانون ۷: یک منبع اسکرول، یک rAF، هموارسازی `cur += (target-cur)*0.12`
- Phase 4 (تست): Playwright، brokenImages=0، externalRequests=0، horizontalOverflow=false؛ ۶ موقعیت اسکرول؛ بازبینی بصری پیش از ادعا

## تفاوت‌های IBOTS با Ramotale
- ورودی: موک‌آپ‌های تخت ۱۳۷۶×۷۶۸، نه صحنه‌ی مادر
- لایه: rembg (U2-Net) به‌جای Canva؛ متن همیشه HTML است، نه OCR
- اولویت: EN (۱..۹ به ترتیب)، بعد FA (RTL، فونت Vazirmatn)

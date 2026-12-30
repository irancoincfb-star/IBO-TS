# HANDOFF — IBOTS × Ramotale (flat-layer scroll motion, NO 3D)

> این فایل را اول بخوان. کانتینر فعلی بین نشست‌ها پاک می‌شود، پس هر چیز مهم باید اینجا باشد.
> هدف: اسلایدهای انگلیسی (EN) ۱..۹ به ترتیب، بعد فارسی (FA). حرکت کاملاً اسکرول‌محور با CSS/JS روی لایه‌های PNG شفاف (بک‌گراند حذف‌شده). بدون 3D و WebGL.

## منابع
- موک‌آپ‌های خام (در ریپو): `logs/ibots-ramotale/assets/mockups/`
  - EN: `IBO-TS_Global_Slide_1..9.png`  (1376×768)
  - FA: `IBO-TS_Algorithmic_Trading_Platform_(2)_-_Slide_1.png` و `IBO-TS_Algorithmic_Trading_Platform_-_Slide_2..9.png`
- دانلود در کانتینر: `curl` از `raw.githubusercontent.com` (در allowlist است)
- ابزار: `rembg` با مدل `~/.u2net/u2net.onnx` (دوباره دانلود: `https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx`)
- ابزار تست: Playwright (`chromium`) در پایتون
- اسکیل کامل: `logs/ibots-ramotale/ramotale-main.zip` (باینری، با curl قابل دانلود و unzip)

## قواعد ثابت (تصمیم مالک)
1. هیچ 3D/WebGL. حرکت = چرخش ۲بعدی، جابه‌جایی، مقیاس، پارالاکس، خط کشیده‌شونده، با اسکرول.
2. اولین اسکرول باید حرکت را شروع کند.
3. متن را به‌صورت HTML بنویس، نه OCR. متن‌های OCR خراب‌اند (مثل «Lagen | Bay Lh»).
4. واترمارک «Gemini Notebook» گوشه‌ی پایین‌راست را پاک کن (جعبه‌ی تقریبی `[1262,742,1376,766]` با cv2.inpaint).
5. هر اسلاید یکتا: کوریوگرافی متفاوت، جهت ورود متنوع (چپ/راست/بالا/پایین)، نه یک انیمیشن مشترک.
6. فقط `transform` و `opacity` در هر فریم؛ بدون blur/drop-shadow روی لایه‌های متحرک.
7. انتشار: EN و بعد FA. FA فعلاً نه.
8. در متن‌های مockup اشتباه تایپی وجود دارد (مثلاً «disribiption» و «charnges» در EN-3). در HTML اصلاح کن و در گزارش بنویس.
9. ارقام مالی روی مockup (مثل 193.02% و 115,465,494 IRT) را عیناً نگه دار و سرفصل‌های «Past performance…» را حذف نکن.

## روش لایه‌برداری
- تابع `cut(src, box)`: crop → `rembg.remove(session=u2net)` → RGBA → webp base64 در HTML.
- برای متن و نمودار ساده (خط، دایره‌ی متن، تابلت، ذره‌بین با متن) از HTML/SVG استفاده کن، نه تصویر.
- فقط گوشی‌ها، لوگوها، کارت‌های شیشه‌ای و لوگوهای صرافی تصویر cut شوند.

## موتور
قالب اصلی: `logs/ibots-ramotale/build/engine.html` (در ریپو). استاندارد:
- stage ثابت `1376×768` با `scale(var(--k))` تا viewport
- ITEMS: `{kind: img|text|html, box:[x,y,w,h], in:{x,y,r,s,o,a,b}, out:{x,y,r,s,o,c,d}, z}`
- DRAWS: مسیرهای SVG با `draw:[a,b]`
- waves: `[data-wave]` با `rect[data-cy]`
- `scroll` ارتفاع ۳۲۰vh؛ smoothing `cur += (target-cur)*0.12`

## مختصات اسلایدهای EN (از بازبینی بصری، پیکسل روی 1376×768)

### EN-1 (انجام شد، نسخه‌ی اول: `ibots-01-en.html`)
- phone cut `[190,75,495,690]`
- bubble18 cut `[555,150,760,350]`
- logo cut `[1185,30,1315,155]`
- connector SVG `M600,330 L368,428` + نقطه (368,428)
- title (راست، ۴۶px): «Evolution of Computational Intelligence in Financial Markets» در `[735,280,577]`
- body (راست، ۲۵px): «Proprietary algorithmic processing platform and smart trading bot. Engineered to replace emotion with precise mathematics in capital allocation.» در `[725,388,587]`

### EN-2 — «Borderless Architecture: Direct Connection to 18 Trusted Exchanges»
- phone cut `[920,92,345,643]`
- ذره‌بین با لوگوها cut `[715,215,275,305]`
- لوگوهای Binance/Bybit/Bitget cut `[145,520,385,110]`
- title (چپ، ۴۴px) `[118,150,540]`
- body (چپ، ۲۷px): «Your assets remain completely in your personal wallet. IBO-TS connects safely via API, scanning and trading across 9 international and 9 domestic exchanges.» `[108,335,495]`
- خطوط اتصال SVG: `M550,540 H695 V420` / `M550,556 H745 V430` / `M550,570 H780 V440`
- نوار پایین gradient در `y=725`

### EN-3 — «Instant Scanning, Multidimensional Analysis»
- phone cut `[100,60,305,660]`
- ذره‌بین نمودار cut `[410,245,280,230]`
- موج پایین: SVG bars `[data-wave]` در `y≈630..700`، تمام عرض
- title (راست، ۴۴px، bold) `[735,230,555]`
- body (راست، ۲۷px): «IBO-TS's computational engine simultaneously analyzes hundreds of charts, **evaluates the distribution of market changes**, and enters trades only at points **with a high probability of success**.» `[750,365,540]`

### EN-4 — «Execution in Less Than a Heartbeat: Pure Momentum Hunting»
- title (چپ، ۴۴px) `[110,195,540]`
- body (راست، ۲۶px): «Automatic order sending and execution with a latency under 50 milliseconds. The order routing system filters bulk orders and only enters the trade at approved points.» `[105,385,545]`
- phone cut `[945,78,255,602]`
- کارت «Precise Execution» cut `[778,298,224,182]`
- نوار پایین `y=712` از x=50 تا 1325

### EN-5 — «Mathematics vs. Emotion: Constant Victory»
- title (چپ، ۵۰px، bold) `[95,215,555]`
- body (راست، ۲۶px): «Proprietary algorithms with real-time monitoring of 814 markets, neutralization of whale liquidity traps. Result: Established and transparent win rate with no hidden variables.» `[115,365,535]`
- phone cut `[1050,78,230,592]`
- حباب دونات cut `[735,110,260,252]`
- حباب آمار cut `[770,415,222,220]` (شامل 66.7% و +11%)
- خطوط: `(995,225)->(1055,220)` و `(990,550)->(1180,610)`
- نقطه‌ی سبز روی نوار پایین در `(425,725)`

### EN-6 — «Consistent Growth Path with the Strictest Risk Control» (بدون گوشی)
- عنوان مرکزی یک خط `[180,70,1015]` ۴۴px
- زیرعنوان مرکزی دو خط `[235,130,905]` ۲۴px: «Cumulative profitability with optimal drawdown management. The system commits only 1% of balance per position so market risk is minimized and contained.»
- تابلت: HTML (بدنه‌ی سیاه گرد، صفحه‌ی سفید، عنوان «CUMULATIVE GROWTH») `[275,238,825,367]`
- نمودار: SVG path خط تیره با draw، ناحیه‌ی سبز کم‌رنگ، خط نقطه‌چین افقی در y=355، نقطه‌ی سبز در (983,355)، برچسب «+11.0%»
- ذره‌بین HTML: دایره `[862,262,210,210]`، دسته‌ی کوتاه
- منحنی پایین SVG: `M0,715 C400,715 700,690 1376,612` ترسیم با draw

### EN-7 — «Conquering the Peaks of Market Volatility» (گوشی + حباب شیشه‌ای HTML)
- phone cut `[200,75,320,650]`
- حباب شیشه‌ای HTML `[520,205,330,355]` با «193.02%» و «856.09 USDT» (سبز پررنگ)
- خطوط اتصال SVG از حباب به گوشی (تقریبی: `(615,215)->(395,300)` و `(560,400)->(330,320)`)
- title (راست، ۵۰px، bold، ۳ خط) `[890,135,405]`
- body (راست، ۲۴px) `[858,330,437]`: «Capture instant, high-volatility market movements in the Spot and USDT markets, relying on the speed of big data processing and timely exits before a price drop.» + «Past performance is not a guarantee of future results. Profits are variable based on market conditions.»
- نوار موج سبز پایین `y≥715` (SVG)

### EN-8 — «Transparent Proof: Returns in a Real Wallet»
- title (راست، ۴۶px، bold) `[765,70,550]`
- body (راست، ۲۴px) `[815,205,500]`: «Direct output of algorithmic trades on a live connected account on the Arzplus exchange. Without data manipulation, without mock/demo portfolios.»
- phone cut `[105,40,315,685]`
- حلقه‌ی سود HTML `[520,240,335,330]`: «Today's Profit and Loss 115,465,494 IRT ▲41.77%»
- خط `(420,405)->(520,405)`
- footnote (کوچک، ۱۴px) `[728,632,584]`: «Past performance does not guarantee future results. Returns vary based on market conditions.»
- موج SVG `[410,670..700]` تا انتهای عرض

### EN-9 — «Algorithmic Discipline in Portfolio Diversification»
- phone cut `[195,95,250,575]`
- حباب سبز HTML `[397,250,273,270]`: «Today's Profit & Loss 62,564,054 IRT ▲58.57%»
- خط براکتی `(670,385)->(715,320)->(755,320)` + نقطه (668,385)
- title (راست، ۴۴px، bold، ۲ خط) `[775,240,503]`
- body (راست، ۲۵px) `[800,365,478]`: «Capitalizing on automated compound interest. The bots automatically identify profitable assets and manage risks and portfolios.»
- footnote `[755,712,523]` ۱۴px: «Past performance is not a guarantee of future results. Profits are variable based on market conditions.»
- منحنی سبز پایین SVG از (0,690) تا (1140,690) و بالا به (1376,612)

## وضعیت
- EN-1: نسخه‌ی اول ساخته و تست شد (ناحیه‌ی تصویر و حرکت OK).
- EN-2..9: بازبینی بصری و مختصات بالا انجام شد؛ هنوز ساخته نشده‌اند.
- موتور عمومی `engine.html` نوشته شده ولی هنوز با هیچ اسلایدی تست نشده.
- FA: کاملاً دست‌نخورده.

## گام بعد
1. ساخت `build_en.py`: برای هر اسلاید، cut با rembg از جعبه‌های بالا؛ ساخت ITEMS؛ رندر `engine.html`.
2. تست Playwright: ۶ موقعیت اسکرول، خطا = ۰، درخواست خارجی = ۰، بررسی بصری contact sheet.
3. تحویل هر اسلاید در `/mnt/user-data/outputs/` و در ریپو (فقط متن HTML/spec).
4. بعد از هر اسلاید ردیف جدید به `progress.csv`.
5. سپس FA.

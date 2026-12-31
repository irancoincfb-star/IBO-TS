import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
phone = b64('layers/en/ibots-02-phone.webp')
mag = b64('layers/en/ibots-02-magnifier.webp')
exch = b64('layers/en/ibots-02-exchanges.webp')
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>IBO-TS — Slide 02 (EN)</title>
<style>
  html,body{{margin:0;padding:0;background:#f6f7fa;font-family:Inter,"Segoe UI",Arial,sans-serif;color:#0f1f2e}}
  .scroll{{height:320vh;position:relative}}
  .sticky{{position:sticky;top:0;height:100vh;overflow:hidden}}
  .stage{{position:absolute;left:50%;top:50%;width:1376px;height:768px;transform-origin:50% 50%;
    transform:translate(-50%,-50%) scale(var(--k,1));background:linear-gradient(135deg,#ffffff,#eef0f5)}}
  .abs{{position:absolute;will-change:transform,opacity}}
  .phone{{left:928px;top:95px;width:335px;height:630px}}
  .mag{{left:715px;top:215px;width:275px;height:305px}}
  .exch{{left:145px;top:520px;width:385px;height:110px}}
  .title{{left:118px;top:150px;width:540px;font-size:44px;line-height:1.15;font-weight:800;margin:0}}
  .body{{left:108px;top:330px;width:520px;font-size:25px;line-height:1.5;color:#33465a;margin:0}}
  svg{{position:absolute;left:0;top:0;width:1376px;height:768px;overflow:visible}}
  .conn{{fill:none;stroke:#2bb673;stroke-width:3;stroke-linecap:round}}
  .bar{{position:absolute;left:0;bottom:40px;width:1376px;height:5px;background:linear-gradient(90deg,#2bb673,#0d7a4b);transform-origin:100% 50%}}
</style></head>
<body>
<div class="scroll" id="scroll">
  <div class="sticky">
    <div class="stage" id="stage">
      <img class="abs phone" id="phone" alt="" src="data:image/webp;base64,{phone}">
      <img class="abs mag" id="mag" alt="" src="data:image/webp;base64,{mag}">
      <img class="abs exch" id="exch" alt="Binance Bybit Bitget" src="data:image/webp;base64,{exch}">
      <svg viewBox="0 0 1376 768" aria-hidden="true">
        <path class="conn cn" d="M550,540 H695 V420"/>
        <path class="conn cn" d="M550,556 H745 V430"/>
        <path class="conn cn" d="M550,570 H780 V440"/>
      </svg>
      <h1 class="abs title" id="title">Borderless Architecture: Direct Connection to 18 Trusted Exchanges</h1>
      <p class="abs body" id="body">Your assets remain completely in your personal wallet. IBO-TS connects safely via API, scanning and trading across 9 international and 9 domestic exchanges.</p>
      <div class="bar" id="bar"></div>
    </div>
  </div>
</div>
<script>
(function(){{
  const scroll=document.getElementById('scroll'), stage=document.getElementById('stage');
  const $=id=>document.getElementById(id);
  const phone=$('phone'), mag=$('mag'), exch=$('exch'), title=$('title'), body=$('body'), bar=$('bar');
  const paths=[...document.querySelectorAll('.cn')];
  paths.forEach(p=>{{const L=p.getTotalLength(); p.style.strokeDasharray=L; p.style.strokeDashoffset=L; p._L=L;}});
  let target=0, cur=0;
  const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
  const seg=(p,a,b)=>clamp((p-a)/(b-a));
  const ease=t=>1-Math.pow(1-t,3);
  function fit(){{ stage.style.setProperty('--k', Math.min(innerWidth/1376, innerHeight/768)); }}
  function progress(){{ const max=scroll.offsetHeight-innerHeight; return max>0 ? clamp(scrollY/max) : 0; }}
  function paint(p){{
    const a=ease(seg(p,0,0.35)); phone.style.opacity=a;
    phone.style.transform=`translate3d(${{(1-a)*220}}px,0,0) rotate(${{(1-a)*8}}deg)`;
    const m=ease(seg(p,0.1,0.45)); mag.style.opacity=m; mag.style.transform=`scale(${{0.6+0.4*m}})`;
    const e=ease(seg(p,0.2,0.5)); exch.style.opacity=e; exch.style.transform=`translate3d(0,${{(1-e)*60}}px,0)`;
    paths.forEach((pt,i)=>{{ const k=ease(seg(p,0.35+i*0.05,0.7+i*0.05)); pt.style.strokeDashoffset=pt._L*(1-k); }});
    const t=ease(seg(p,0.05,0.35)); title.style.opacity=t; title.style.transform=`translate3d(${{(1-t)*-80}}px,0,0)`;
    const d=ease(seg(p,0.4,0.7)); body.style.opacity=d; body.style.transform=`translate3d(${{(1-d)*-60}}px,0,0)`;
    bar.style.transform=`scaleX(${{ease(seg(p,0,0.5))}})`;
  }}
  function loop(){{ target=progress(); cur+=(target-cur)*0.12; if(Math.abs(target-cur)<0.0005) cur=target; paint(cur); requestAnimationFrame(loop); }}
  addEventListener('resize',fit); fit(); paint(0); requestAnimationFrame(loop);
}})();
</script>
</body></html>
'''
open('ibots-02-en.html','w',encoding='utf-8').write(html)
print('written', len(html))

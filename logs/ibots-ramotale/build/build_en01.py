#!/usr/bin/env python3
# Builds ibots-01-en.html (flat-layer, scroll-driven, no 3D).
# Inputs : layers/en/ibots-01-{phone,bubble18,logo}.webp  (made by cut.py, see README.md)
# Output : ibots-01-en.html (single offline file, images inlined as base64 WebP)
import base64

def b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()

phone = b64('layers/en/ibots-01-phone.webp')
bubble = b64('layers/en/ibots-01-bubble18.webp')
logo = b64('layers/en/ibots-01-logo.webp')

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>IBO-TS — Slide 01 (EN)</title>
<style>
  html,body{{margin:0;padding:0;background:#f6f7fa;font-family:Inter,"Segoe UI",Arial,sans-serif;color:#0f1f2e}}
  .scroll{{height:320vh;position:relative}}
  .sticky{{position:sticky;top:0;height:100vh;overflow:hidden}}
  .stage{{position:absolute;left:50%;top:50%;width:1376px;height:768px;transform-origin:50% 50%;
    transform:translate(-50%,-50%) scale(var(--k,1));background:linear-gradient(135deg,#ffffff,#eef0f5)}}
  .abs{{position:absolute;will-change:transform,opacity}}
  .phone{{left:190px;top:75px;width:495px;height:690px}}
  .bubble{{left:556px;top:152px;width:205px;height:200px}}
  .logo{{left:1185px;top:30px;width:130px;height:125px}}
  .title{{left:735px;top:238px;width:600px;font-size:40px;line-height:1.15;font-weight:800;margin:0}}
  .body{{left:735px;top:448px;width:587px;font-size:24px;line-height:1.5;color:#33465a;margin:0}}
  svg{{position:absolute;left:0;top:0;width:1376px;height:768px;overflow:visible}}
  .conn{{fill:none;stroke:#2bb673;stroke-width:3;stroke-linecap:round}}
  .dot{{fill:#2bb673}}
  .bar{{position:absolute;left:0;bottom:0;width:1376px;height:6px;background:linear-gradient(90deg,#2bb673,#0d7a4b);transform-origin:0 50%}}
</style></head>
<body>
<div class="scroll" id="scroll">
  <div class="sticky">
    <div class="stage" id="stage">
      <img class="abs phone" id="phone" alt="" src="data:image/webp;base64,{phone}">
      <img class="abs bubble" id="bubble" alt="" src="data:image/webp;base64,{bubble}">
      <img class="abs logo" id="logo" alt="IBO-TS" src="data:image/webp;base64,{logo}">
      <svg viewBox="0 0 1376 768" aria-hidden="true">
        <path id="conn" class="conn" d="M600,330 L368,428"/>
        <circle id="dot" class="dot" cx="368" cy="428" r="6"/>
      </svg>
      <h1 class="abs title" id="title">Evolution of Computational Intelligence in Financial Markets</h1>
      <p class="abs body" id="body">Proprietary algorithmic processing platform and smart trading bot. Engineered to replace emotion with precise mathematics in capital allocation.</p>
      <div class="bar" id="bar"></div>
    </div>
  </div>
</div>
<script>
(function(){{
  const scroll=document.getElementById('scroll');
  const stage=document.getElementById('stage');
  const $=id=>document.getElementById(id);
  const phone=$('phone'), bubble=$('bubble'), logo=$('logo'), title=$('title'), body=$('body'), bar=$('bar'), dot=$('dot');
  const conn=$('conn');
  let len=conn.getTotalLength(); conn.style.strokeDasharray=len; conn.style.strokeDashoffset=len;
  let target=0, cur=0;
  const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
  const seg=(p,a,b)=>clamp((p-a)/(b-a));
  const ease=t=>1-Math.pow(1-t,3);
  function fit(){{ stage.style.setProperty('--k', Math.min(innerWidth/1376, innerHeight/768)); }}
  function progress(){{ const max=scroll.offsetHeight-innerHeight; return max>0 ? clamp(scrollY/max) : 0; }}
  function paint(p){{
    const a=ease(seg(p,0,0.35)); phone.style.opacity=a;
    phone.style.transform=`translate3d(0,${{(1-a)*120}}px,0) rotate(${{(1-a)*-6}}deg)`;
    const b=ease(seg(p,0.15,0.5)); bubble.style.opacity=b; bubble.style.transform=`scale(${{0.4+0.6*b}})`;
    const l=ease(seg(p,0,0.25)); logo.style.opacity=l; logo.style.transform=`translate3d(0,${{(1-l)*-20}}px,0)`;
    const c=ease(seg(p,0.3,0.6)); conn.style.strokeDashoffset=len*(1-c); dot.style.opacity=c;
    const t=ease(seg(p,0.2,0.5)); title.style.opacity=t; title.style.transform=`translate3d(${{(1-t)*60}}px,0,0)`;
    const d=ease(seg(p,0.35,0.65)); body.style.opacity=d; body.style.transform=`translate3d(${{(1-d)*60}}px,0,0)`;
    bar.style.transform=`scaleX(${{ease(seg(p,0,0.5))}})`;
  }}
  function loop(){{ target=progress(); cur+=(target-cur)*0.12; if(Math.abs(target-cur)<0.0005) cur=target; paint(cur); requestAnimationFrame(loop); }}
  addEventListener('resize',fit); fit(); paint(0); requestAnimationFrame(loop);
}})();
</script>
</body></html>
'''

open('ibots-01-en.html', 'w', encoding='utf-8').write(html)
print('written', len(html))

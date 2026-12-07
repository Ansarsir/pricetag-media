import json
DUR=16.6; mouth=json.load(open("mouth.json"))
INK="#141A2A"; PAPER="#F6F1E7"; YEL="#FFC400"; RED="#D64545"; GRN="#2E9E6B"
BODY="M200,40 L340,150 L340,500 Q340,530 310,530 L90,530 Q60,530 60,500 L60,150 Z"
tag_front=f'''
<svg id="tagsvg" viewBox="-40 -120 480 680" width="500">
 <defs><clipPath id="bodyclip"><path d="{BODY}"/></clipPath></defs>
 <path id="string" d="M200,120 C200,40 150,-20 120,-60 C100,-90 140,-110 160,-80" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>
 <g id="front">
  <path d="{BODY}" fill="#FFF3C4"/>
  <g clip-path="url(#bodyclip)"><rect id="fill" x="40" y="530" width="320" height="520" fill="{YEL}"/></g>
  <path d="{BODY}" fill="none" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
  <circle cx="200" cy="120" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="9"/>
  <ellipse cx="128" cy="345" rx="20" ry="11" fill="{RED}" opacity=".28"/>
  <ellipse cx="272" cy="345" rx="20" ry="11" fill="{RED}" opacity=".28"/>
  <g id="eyes"><circle cx="150" cy="292" r="17" fill="{INK}"/><circle cx="250" cy="292" r="17" fill="{INK}"/>
   <circle cx="156" cy="286" r="5" fill="#fff"/><circle cx="256" cy="286" r="5" fill="#fff"/></g>
  <path id="browL" d="M128,250 Q150,244 172,250" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
  <path id="browR" d="M226,248 Q250,236 276,246" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
  <g id="mouthg" transform="translate(200,378)"><ellipse id="mouth" cx="0" cy="0" rx="30" ry="4" fill="{INK}"/></g>
  <path id="sweat" d="M300,230 Q312,252 300,262 Q288,252 300,230Z" fill="#7FC4F2" stroke="{INK}" stroke-width="4" opacity="0"/>
  <path id="arm" d="M340,380 Q390,370 420,330" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
 </g>
 <g id="back" style="visibility:hidden">
  <path d="{BODY}" fill="{YEL}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
  <circle cx="200" cy="120" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="9"/>
  <text x="200" y="340" text-anchor="middle" font-family="Anton" font-size="92" fill="#9E1F1F">$1,679</text>
  <text x="200" y="410" text-anchor="middle" font-family="Anon" font-weight="700" font-size="40" fill="{INK}">EXTRA</text>
 </g>
</svg>'''
html=f'''<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:Anton;src:url(assets/Anton-Regular.ttf)}}
@font-face{{font-family:Anon;src:url(assets/AnonymousPro-Regular.ttf)}}
@font-face{{font-family:Anon;font-weight:700;src:url(assets/AnonymousPro-Bold.ttf)}}
@font-face{{font-family:DMS;src:url("assets/DMSans[opsz,wght].ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:{PAPER};color:{INK};font-family:DMS,sans-serif}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:{PAPER}}}
.abs{{position:absolute}}
.grain{{position:absolute;inset:0;pointer-events:none;opacity:.10;mix-blend-mode:multiply}}
.corner{{position:absolute;left:56px;top:40px;font-family:Anton;font-size:34px;letter-spacing:3px;opacity:.55}}
.rcpt{{background:#FFFDF8;width:640px;padding:44px 48px 70px;box-shadow:10px 12px 0 rgba(20,26,42,.12);
  clip-path:polygon(0 0,100% 0,100% calc(100% - 22px),95% 100%,90% calc(100% - 22px),85% 100%,80% calc(100% - 22px),75% 100%,70% calc(100% - 22px),65% 100%,60% calc(100% - 22px),55% 100%,50% calc(100% - 22px),45% 100%,40% calc(100% - 22px),35% 100%,30% calc(100% - 22px),25% 100%,20% calc(100% - 22px),15% 100%,10% calc(100% - 22px),5% 100%,0 calc(100% - 22px))}}
.rh{{font-family:Anton;font-size:64px;letter-spacing:4px;text-align:center}}
.rs{{font-family:Anon;font-size:28px;text-align:center;opacity:.7;margin-top:4px}}
.rr{{font-family:Anon;font-weight:700;font-size:38px;display:flex;justify-content:space-between;margin-top:22px}}
.dash{{border-top:4px dashed {INK};margin-top:26px;opacity:.6}}
.big{{font-size:50px}}
.word{{display:inline-block;font-family:Anton;font-size:150px;line-height:1.02;letter-spacing:1px}}
.hl{{background:{YEL};padding:0 26px 0 46px;clip-path:polygon(34px 0,100% 0,100% 100%,34px 100%,0 50%)}}
.stamp{{font-family:Anton;font-size:96px;color:{RED};border:10px solid {RED};padding:0 26px;border-radius:12px;transform:rotate(-12deg);background:rgba(255,253,248,.6)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="b0"><feTurbulence type="fractalNoise" baseFrequency="0.025" numOctaves="1" seed="1"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
 <filter id="b1"><feTurbulence type="fractalNoise" baseFrequency="0.025" numOctaves="1" seed="7"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
 <filter id="b2"><feTurbulence type="fractalNoise" baseFrequency="0.025" numOctaves="1" seed="13"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
</defs></svg>
<div class="clip abs" id="bg" data-start="0" data-duration="{DUR}" style="inset:0">
 <svg class="grain" width="1920" height="1080"><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1920" height="1080" filter="url(#gr)"/></svg>
 <div class="corner">THE PRICE TAG</div>
</div>
<div class="clip abs" id="logo" data-start="0" data-duration="2.0" style="left:640px;top:0;width:640px;height:1080px">
 <div id="logoR" class="rcpt abs" style="left:0;top:220px"><div class="rh" style="font-size:78px;white-space:nowrap">THE PRICE TAG</div><div class="dash"></div><div class="rr"><span>RECEIPT</span><span>#0002</span></div></div>
</div>
<div class="clip abs" id="tagwrap" data-start="1.85" data-duration="{DUR-1.85}" style="left:220px;top:170px;width:500px">
 <div id="tagflip" style="transform-origin:50% 50%"><div id="tagboil">{tag_front}</div></div>
</div>
<div class="clip abs" id="t1" data-start="2.3" data-duration="1.75" style="left:820px;top:300px;width:1000px">
 <div><span class="word w">EVERYTHING</span></div><div><span class="word w">HAS A</span> <span class="word w hl">PRICE TAG.</span></div>
</div>
<div class="clip abs" id="t2" data-start="4.05" data-duration="1.85" style="left:820px;top:300px;width:1000px">
 <div><span class="word w2">TODAY WE FIND</span></div><div><span class="word w2" style="color:{RED}">THE REAL ONE.</span></div>
</div>
<div class="clip abs" id="rc" data-start="5.9" data-duration="8.3" style="left:1040px;top:120px;width:640px;height:900px">
 <div id="rcin" class="rcpt" style="position:relative;top:0">
  <div class="rh">THE PRICE TAG</div><div class="rs">CREDIT CARD · RECEIPT #0002</div>
  <div id="pr" style="overflow:hidden;height:0">
   <div class="rr"><span>BALANCE</span><span>$3,000.00</span></div>
   <div class="rr"><span>APR</span><span>22%</span></div>
   <div class="rr"><span>YOU PAY (MIN)</span><span>$90/mo</span></div>
   <div class="rr"><span>MONTHS</span><span>52</span></div>
   <div class="dash"></div>
   <div class="rr big"><span>INTEREST</span><span id="q">???</span><span id="ans" style="display:none;color:{RED}">$1,679</span></div>
   <div class="rr big"><span>TOTAL</span><span id="tot">$3,000</span></div>
  </div>
 </div>
 <div id="stamp" class="stamp abs" style="left:300px;top:700px;opacity:0;white-space:nowrap">REAL PRICE</div>
</div>
<div class="clip abs" id="end" data-start="14.25" data-duration="{DUR-14.25}" style="left:820px;top:330px;width:1050px">
 <div><span class="word e">CHECK THE</span></div><div><span class="word e hl">RECEIPT.</span></div>
 <div class="e" style="font-family:Anon;font-weight:700;font-size:36px;margin-top:22px;opacity:.75">Sources in the description</div>
</div>
<audio class="clip" id="aud" src="assets/mix.wav" data-start="0" data-duration="{DUR}"></audio>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
// logo receipt prints down in steps then tears up
tl.fromTo("#logoR",{{y:-920}},{{y:0,duration:1.15,ease:"steps(12)"}},0.1);
tl.to("#logoR",{{y:-1100,rotation:-6,duration:0.4,ease:"power2.in"}},1.6);
// TAG pop
tl.from("#tagflip",{{scale:0,rotation:-25,duration:0.45,ease:"back.out(2.2)"}},1.85);
// hourglass fill
tl.fromTo("#fill",{{attr:{{y:530}}}},{{attr:{{y:150}},duration:{DUR-2.0},ease:"none"}},1.9);
// idle bob
tl.to("#tagflip",{{y:-12,duration:0.9,repeat:15,yoyo:true,ease:"sine.inOut"}},2.3);
// line boil 8fps
const fl=["url(#b0)","url(#b1)","url(#b2)"];
for(let i=0;i<{int(DUR*8)};i++){{tl.set(["#tagboil","#rcin","#logoR"],{{filter:fl[i%3]}},i/8);}}
// blinks
for(const t of [2.05,4.7,8.3,12.6,15.0]){{tl.to("#eyes",{{scaleY:0.1,transformOrigin:"50% 292px",duration:0.06}},t);tl.to("#eyes",{{scaleY:1,duration:0.08}},t+0.09);}}
// brow raise on "real one"
tl.to("#browR",{{y:-16,rotation:-8,transformOrigin:"250px 245px",duration:0.18,ease:"back.out(3)"}},4.95);
tl.to("#browR",{{y:0,rotation:0,duration:0.3}},5.8);
// kinetic words
tl.from("#t1 .w",{{y:80,opacity:0,scale:1.25,duration:0.22,stagger:0.32,ease:"back.out(2)"}},2.3);
tl.from("#t2 .w2",{{y:80,opacity:0,scale:1.25,duration:0.22,stagger:0.45,ease:"back.out(2)"}},4.05);
// receipt in + print
tl.from("#rcin",{{y:900,duration:0.35,ease:"power3.out"}},5.9);
tl.to("#tagwrap",{{x:-60,duration:0.4,ease:"power2.out"}},5.9);
tl.fromTo("#pr",{{height:0}},{{height:430,duration:1.3,ease:"steps(14)"}},6.05);
// flip TAG to reveal
tl.to("#tagflip",{{scaleX:0,duration:0.16,ease:"power1.in"}},9.9);
tl.set("#front",{{visibility:"hidden"}},10.06);tl.set("#back",{{visibility:"visible"}},10.06);
tl.to("#tagflip",{{scaleX:1,duration:0.18,ease:"back.out(2)"}},10.06);
tl.set("#q",{{display:"none"}},10.5);tl.set("#ans",{{display:"inline"}},10.5);
tl.from("#ans",{{scale:1.8,opacity:0,duration:0.2,ease:"back.out(2)"}},10.5);
tl.set("#tot",{{textContent:"$4,679"}},10.6);tl.set("#tot",{{color:"{RED}"}},10.6);
tl.to("#stamp",{{opacity:1,duration:0.01}},10.72);
tl.from("#stamp",{{scale:2.6,duration:0.16,ease:"power4.in"}},10.72);
tl.to("#rc",{{x:"+=10",duration:0.04,repeat:5,yoyo:true}},10.88);
// flip back, sweat
tl.to("#tagflip",{{scaleX:0,duration:0.14,ease:"power1.in"}},12.1);
tl.set("#back",{{visibility:"hidden"}},12.24);tl.set("#front",{{visibility:"visible"}},12.24);
tl.to("#tagflip",{{scaleX:1,duration:0.16,ease:"back.out(2)"}},12.24);
tl.to("#sweat",{{opacity:1,duration:0.1}},12.9);tl.to("#sweat",{{y:60,opacity:0,duration:0.8,ease:"power1.in"}},13.1);
tl.to("#browL",{{y:-10,rotation:10,transformOrigin:"150px 248px",duration:0.15}},12.9);
tl.to("#browR",{{y:-14,rotation:-10,duration:0.15}},12.9);
// tear out receipt, end card
tl.to("#rc",{{y:-1200,rotation:8,duration:0.4,ease:"power2.in"}},14.05);
tl.to("#tagwrap",{{x:40,duration:0.4}},14.1);
tl.to("#browL",{{y:0,rotation:0,duration:0.2}},14.1);tl.to("#browR",{{y:0,rotation:0,duration:0.2}},14.1);
tl.to("#arm",{{attr:{{d:"M340,380 Q420,360 470,300"}},duration:0.25,ease:"back.out(2)"}},14.3);
tl.from("#end .e",{{y:80,opacity:0,scale:1.2,duration:0.22,stagger:0.25,ease:"back.out(2)"}},14.3);
// lip sync
const M={json.dumps(mouth)};
for(let i=0;i<M.length;i++){{const v=M[i];tl.set("#mouth",{{attr:{{ry:4+30*v,rx:30-6*v}}}},i/30);}}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open("index.html","w").write(html); print("ok", len(html))

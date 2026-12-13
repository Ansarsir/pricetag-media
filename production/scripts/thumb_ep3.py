# Episode 3 thumbnail on the BRAND.md thumbnail system: python3 thumb_ep3.py out.html ; screenshot 1280x720
# (receipt paper, ONE object left = gas pump, TAG right holding the key number, max 3 words)
import sys
INK="#141A2A"; YEL="#FFC400"; RED="#D64545"
html=f'''<!doctype html><html><head><meta charset="UTF-8"/><style>
@font-face{{font-family:Anton;src:url(assets/Anton-Regular.ttf)}}
@font-face{{font-family:Anon;font-weight:700;src:url(assets/AnonymousPro-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1280px;height:720px;overflow:hidden;background:#F6F1E7}}
.abs{{position:absolute}}
.t{{font-family:Anton;font-size:150px;line-height:1.0;color:{INK}}}
.hl{{display:inline-block;line-height:1.05;background:{YEL};padding:0 22px 0 48px;clip-path:polygon(34px 0,100% 0,100% 100%,34px 100%,0 50%)}}
</style></head><body>
<svg class="abs" width="1280" height="720" style="opacity:.10;mix-blend-mode:multiply"><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1280" height="720" filter="url(#gr)"/></svg>
<svg class="abs" style="left:40px;top:150px" viewBox="0 0 300 470" width="350"><rect x="30" y="20" width="200" height="420" rx="20" fill="{YEL}" stroke="{INK}" stroke-width="12"/><rect x="54" y="52" width="152" height="104" rx="10" fill="{INK}"/><text x="130" y="124" text-anchor="middle" font-family="Anon" font-weight="700" font-size="50" fill="{YEL}">3.46</text><rect x="58" y="186" width="144" height="40" rx="8" fill="#F6F1E7" stroke="{INK}" stroke-width="7"/><rect x="14" y="430" width="232" height="30" rx="8" fill="{INK}"/><path d="M230 120 h30 q20 0 20 20 v200 q0 20 -16 20" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><rect x="244" y="350" width="40" height="70" rx="8" fill="{INK}"/></svg>
<svg class="abs" style="left:150px;top:30px;transform:rotate(-8deg)" viewBox="0 0 200 260" width="120"><rect x="20" y="10" width="160" height="240" rx="26" fill="{INK}"/><rect x="20" y="70" width="160" height="14" fill="{YEL}"/><rect x="20" y="176" width="160" height="14" fill="{YEL}"/><text x="100" y="146" text-anchor="middle" font-family="Anton" font-size="44" fill="#F6F1E7">OIL</text></svg>
<svg class="abs" style="left:262px;top:40px" viewBox="0 0 100 140" width="70"><path d="M50 10 V110 M15 80 L50 120 L85 80" fill="none" stroke="#2E9E6B" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="abs t" style="left:420px;top:40px"><div>OIL FELL.</div><div><span class="hl">GAS?</span></div></div>
<svg class="abs" style="left:820px;top:110px;transform:rotate(8deg)" viewBox="-40 -120 480 680" width="420">
 <path d="M200,120 C200,40 150,-20 120,-60 C100,-90 140,-110 160,-80" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
 <path d="M200,40 L340,150 L340,500 Q340,530 310,530 L90,530 Q60,530 60,500 L60,150 Z" fill="{YEL}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>
 <circle cx="200" cy="120" r="22" fill="#F6F1E7" stroke="{INK}" stroke-width="10"/>
 <circle cx="150" cy="232" r="15" fill="{INK}"/><circle cx="250" cy="232" r="15" fill="{INK}"/>
 <path d="M124,190 Q150,176 176,194" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M224,178 Q250,156 278,172" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>
 <ellipse cx="200" cy="292" rx="24" ry="20" fill="{INK}"/>
 <text x="200" y="430" text-anchor="middle" font-family="Anton" font-size="112" fill="#9E1F1F">+52¢</text>
 <path d="M300,170 Q314,196 300,208 Q286,196 300,170Z" fill="#9fb3c8" stroke="{INK}" stroke-width="5"/>
</svg>
<div class="abs" style="left:640px;top:672px;font-family:Anton;font-size:22px;color:{INK};opacity:.5;transform:translateX(-100%);white-space:nowrap">THE PRICE TAG</div>
</body></html>'''
open(sys.argv[1],"w").write(html)

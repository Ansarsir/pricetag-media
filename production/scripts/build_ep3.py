# Build the Episode 3 HyperFrames composition (gas prices: rocket up, feather down).
# First episode on the BRAND.md system: receipt-paper world, TAG mascot (hourglass + reveal), printer/ding/tear/thud SFX.
# usage: python3 build_ep3.py <beat_dir with script.py + a??.wav + durs.json> <out_project_dir>
import json, sys, html, os
import numpy as np, soundfile as sf
BEATS=sys.argv[1]; OUT=sys.argv[2]
sys.path.insert(0,BEATS); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from script import S
import peeps
durs=json.load(open(f"{BEATS}/durs.json")); N=len(S)
LEAD=1.6; TAIL=2.4
ST=[round(LEAD+sum(durs[:i]),3) for i in range(N)]; END=round(LEAD+sum(durs),3); TOT=round(END+TAIL,3)
d=durs
INK="#141A2A"; PAPER="#F6F1E7"; YEL="#FFC400"; RED="#D64545"; GRN="#2E9E6B"
def wt(i,word,occ=0):
    """time a word/phrase is spoken inside beat i (char-proportional estimate)"""
    s=S[i][0]; k=-1
    for _ in range(occ+1): k=s.index(word,k+1)
    return ST[i]+k/len(s)*(d[i]-0.35)
JS=[]; SFX=[]; sc=[]
def J(s): JS.append(s)
def X(kind,t): SFX.append((round(t,3),kind))
# ---------- characters (Open Peeps, CC0) in brand palette ----------
CAST={"maya":dict(head="MediumBangs",skin="#C68642",top=YEL),
      "owner":dict(head="Bun",skin="#8D5524",top=INK)}
def char(cid,who,pose,faces,x,y,w=520,flip=False):
    c=CAST[who]
    svg=peeps.effigy(pose,c["head"],faces[0],skin=c["skin"],top=c["top"],faces=faces)
    fl="transform:scaleX(-1);" if flip else ""
    return f'<div class="char boil" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px"><div style="{fl}"><svg viewBox="{peeps.VB}" width="{w}">{svg}</svg></div></div>'
def face(cid,a,b,t): J(f'tl.set("#{cid} .f_{a}",{{opacity:0}},{t:.3f});tl.set("#{cid} .f_{b}",{{opacity:1}},{t:.3f});')
def enter(sel,t,dx=-260): J(f'tl.from("{sel}",{{x:{dx},opacity:0,duration:.45,ease:"back.out(1.4)"}},{t:.3f});')
def pop(sel,t,d=.4,sfx="pop"):
    J(f'tl.from("{sel}",{{scale:0,opacity:0,duration:{d},ease:"back.out(2)"}},{t:.3f});')
    if sfx: X(sfx,t)
def fade(sel,t,y=30): J(f'tl.from("{sel}",{{y:{y},opacity:0,duration:.4,ease:"power2.out"}},{t:.3f});')
def slam(sel,t):
    J(f'tl.from("{sel}",{{scale:2.6,opacity:0,duration:.18,ease:"power4.in"}},{t:.3f});'); X("thud",t+.16)
def printin(sel,t,h,dur=1.0,steps=10,snd=True):
    J(f'tl.fromTo("{sel}",{{height:0}},{{height:{h},duration:{dur},ease:"steps({steps})"}},{t:.3f});')
    if snd: X(f"printer:{dur}",t)
def words(sel,t,stag=.3): J(f'tl.from("{sel}",{{y:70,opacity:0,scale:1.2,duration:.22,stagger:{stag},ease:"back.out(2)"}},{t:.3f});')
def cnt(sel,t,v0,v1,pre="$",post="",dec=2,dur=1.4):
    J(f'(function(){{const o={{v:{v0}}};tl.to(o,{{v:{v1},duration:{dur},ease:"power2.out",onUpdate:()=>{{document.querySelector("{sel}").textContent="{pre}"+o.v.toFixed({dec})+"{post}";}}}},{t:.3f});}})();')
def scene(i0,i1,inner,sid=None):
    sid=sid or f"s{i0}"; t0=ST[i0]; t1=ST[i1+1] if i1+1<N else END
    sc.append(f'<div class="scene clip" id="{sid}" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}">{inner}</div>')
    # receipt-printer transition: scene prints in from the top in steps
    J(f'tl.fromTo("#{sid}",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:.32,ease:"steps(8)"}},{t0:.3f});')
    if i0>0: X("printer:0.32",t0)
def slip(outlet,txt): return f'<div class="slip"><b>RECEIPT</b>{html.escape(outlet)} · {html.escape(txt)}</div>'
def rc(rows,cls=""):
    return "".join(f'<div class="rr {cls}"><span>{a}</span><span>{b}</span></div>' for a,b in rows)
# ---------- props (drawn in code, brand palette) ----------
def BARREL(w=220): return f'<svg viewBox="0 0 200 260" width="{w}"><rect x="20" y="10" width="160" height="240" rx="26" fill="{INK}"/><rect x="20" y="70" width="160" height="14" fill="{YEL}"/><rect x="20" y="176" width="160" height="14" fill="{YEL}"/><ellipse cx="100" cy="30" rx="60" ry="10" fill="#2c3550"/><text x="100" y="146" text-anchor="middle" font-family="Anton" font-size="44" fill="{PAPER}">OIL</text></svg>'
def PUMP(w=360,disp="$ -.--",did="pd"):
    return (f'<svg viewBox="0 0 300 470" width="{w}"><rect x="30" y="20" width="200" height="420" rx="20" fill="{YEL}" stroke="{INK}" stroke-width="10"/>'
            f'<rect x="58" y="56" width="144" height="96" rx="10" fill="{INK}"/><text id="{did}" x="130" y="122" text-anchor="middle" font-family="Anon" font-weight="700" font-size="44" fill="{YEL}">{disp}</text>'
            f'<rect x="58" y="180" width="144" height="40" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="6"/><rect x="14" y="430" width="232" height="30" rx="8" fill="{INK}"/>'
            f'<path d="M230 120 h30 q20 0 20 20 v200 q0 20 -16 20" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><rect x="244" y="350" width="40" height="70" rx="8" fill="{INK}"/></svg>')
def ICON(k,w=150):
    p={"crude":f'<rect x="40" y="20" width="120" height="160" rx="20" fill="{INK}"/><rect x="40" y="62" width="120" height="12" fill="{YEL}"/><rect x="40" y="126" width="120" height="12" fill="{YEL}"/>',
       "refine":f'<rect x="20" y="90" width="60" height="100" fill="{INK}"/><rect x="95" y="40" width="40" height="150" fill="{INK}"/><rect x="145" y="70" width="40" height="120" fill="{INK}"/><circle cx="115" cy="24" r="14" fill="#bbb"/><circle cx="140" cy="12" r="10" fill="#ccc"/><rect x="10" y="186" width="185" height="10" fill="{YEL}"/>',
       "truck":f'<rect x="10" y="70" width="120" height="80" rx="10" fill="{YEL}" stroke="{INK}" stroke-width="8"/><path d="M130 90 h40 l22 30 v30 h-62z" fill="{INK}"/><circle cx="50" cy="160" r="20" fill="{INK}"/><circle cx="160" cy="160" r="20" fill="{INK}"/>',
       "tax":f'<path d="M100 18 L186 64 H14Z" fill="{INK}"/><rect x="28" y="72" width="22" height="90" fill="{INK}"/><rect x="72" y="72" width="22" height="90" fill="{INK}"/><rect x="116" y="72" width="22" height="90" fill="{INK}"/><rect x="152" y="72" width="22" height="90" fill="{INK}"/><rect x="14" y="166" width="172" height="20" fill="{INK}"/>'}[k]
    return f'<svg viewBox="0 0 200 200" width="{w}">{p}</svg>'
TANKER=f'<svg viewBox="0 0 220 90" width="200"><path d="M10 40 h200 l-24 40 h-156z" fill="{INK}"/><rect x="150" y="12" width="40" height="28" fill="{INK}"/><rect x="40" y="26" width="90" height="14" rx="6" fill="{YEL}"/></svg>'
ROCKET=f'<svg viewBox="0 0 160 300" width="170"><path d="M80 10 C130 60 130 160 115 220 H45 C30 160 30 60 80 10Z" fill="{PAPER}" stroke="{INK}" stroke-width="10"/><circle cx="80" cy="110" r="24" fill="{YEL}" stroke="{INK}" stroke-width="8"/><path d="M45 180 L10 240 L48 222Z M115 180 L150 240 L112 222Z" fill="{RED}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path class="flame" d="M55 224 Q80 300 105 224Z" fill="{YEL}" stroke="{INK}" stroke-width="6"/></svg>'
FEATHER=f'<svg viewBox="0 0 120 300" width="120"><path d="M60 10 C110 60 110 200 60 280 C10 200 10 60 60 10Z" fill="{PAPER}" stroke="{INK}" stroke-width="8"/><path d="M60 30 V295" stroke="{INK}" stroke-width="6"/><path d="M60 90 l-30 -20 M60 140 l-34 -22 M60 190 l-30 -20 M60 90 l30 -20 M60 140 l34 -22 M60 190 l30 -20" stroke="{INK}" stroke-width="4"/></svg>'
REFINERY=f'<svg viewBox="0 0 520 360" width="560"><rect x="30" y="140" width="110" height="200" fill="{INK}"/><rect x="170" y="60" width="70" height="280" fill="{INK}"/><rect x="270" y="110" width="70" height="230" fill="{INK}"/><rect x="370" y="180" width="120" height="160" rx="50" fill="{YEL}" stroke="{INK}" stroke-width="10"/><g class="smoke"><circle cx="205" cy="40" r="22" fill="#c9c3b6"/><circle cx="232" cy="18" r="16" fill="#d8d2c6"/><circle cx="305" cy="92" r="18" fill="#c9c3b6"/></g><rect x="10" y="336" width="500" height="16" fill="{INK}"/></svg>'
SPEEDO=f'<svg viewBox="0 0 400 240" width="380"><path d="M40 210 A160 160 0 0 1 360 210" fill="none" stroke="{INK}" stroke-width="30"/><path d="M270 70 A160 160 0 0 1 360 210" fill="none" stroke="{RED}" stroke-width="30"/><g id="ndl"><line x1="200" y1="210" x2="200" y2="80" stroke="{INK}" stroke-width="12" stroke-linecap="round"/></g><circle cx="200" cy="210" r="20" fill="{INK}"/></svg>'
DROP=lambda c=YEL:f'<svg viewBox="0 0 60 80" width="54"><path d="M30 4 Q56 44 52 56 A22 22 0 0 1 8 56 Q4 44 30 4Z" fill="{c}" stroke="{INK}" stroke-width="6"/></svg>'

# ---------- TAG rig (persistent: big host on screen, then corner hourglass) ----------
BODY="M200,40 L340,150 L340,500 Q340,530 310,530 L90,530 Q60,530 60,500 L60,150 Z"
TAG=f'''<div class="clip" id="TAGc" data-start="0" data-duration="{TOT}" style="position:absolute;inset:0;pointer-events:none"><div id="TAG"><div id="Tflip" style="transform-origin:50% 50%"><div class="boil">
<svg viewBox="-40 -120 480 680" width="210">
 <defs><clipPath id="Tclip"><path d="{BODY}"/></clipPath></defs>
 <path d="M200,120 C200,40 150,-20 120,-60 C100,-90 140,-110 160,-80" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
 <g id="Tfront">
  <path d="{BODY}" fill="#FFF3C4"/>
  <g clip-path="url(#Tclip)"><rect id="Tfill" x="40" y="530" width="320" height="520" fill="{YEL}"/></g>
  <path d="{BODY}" fill="none" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>
  <circle cx="200" cy="120" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="10"/>
  <ellipse cx="128" cy="345" rx="20" ry="11" fill="{RED}" opacity=".28"/><ellipse cx="272" cy="345" rx="20" ry="11" fill="{RED}" opacity=".28"/>
  <g id="Teyes"><circle cx="150" cy="292" r="18" fill="{INK}"/><circle cx="250" cy="292" r="18" fill="{INK}"/><circle cx="156" cy="286" r="5" fill="#fff"/><circle cx="256" cy="286" r="5" fill="#fff"/></g>
  <path id="TbrowL" d="M128,250 Q150,244 172,250" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
  <path id="TbrowR" d="M226,248 Q250,236 276,246" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round"/>
  <g transform="translate(200,384)"><ellipse id="Tmouth" cx="0" cy="0" rx="30" ry="4" fill="{INK}"/></g>
  <path id="Tsweat" d="M300,220 Q314,246 300,258 Q286,246 300,220Z" fill="#9fb3c8" stroke="{INK}" stroke-width="5" opacity="0"/>
  <ellipse id="Thalo" cx="200" cy="-8" rx="90" ry="18" fill="none" stroke="{YEL}" stroke-width="12" opacity="0"/>
  <path id="Tarm" d="M340,380 Q390,370 420,330" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>
 </g>
 <g id="Tback" style="visibility:hidden">
  <path d="{BODY}" fill="{YEL}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>
  <circle cx="200" cy="120" r="20" fill="{PAPER}" stroke="{INK}" stroke-width="10"/>
  <text x="200" y="350" text-anchor="middle" font-family="Anton" font-size="104" fill="#9E1F1F">$462</text>
  <text x="200" y="420" text-anchor="middle" font-family="Anon" font-weight="700" font-size="42" fill="{INK}">EXTRA</text>
 </g>
</svg></div></div><div id="Tq">?</div></div></div>'''
# TAG poses: corner (identity) / big (host on the left)
BIG='x:-1500,y:250,scale:2.25,transformOrigin:"0 0"'; CTR='x:-1250,y:170,scale:2.45,transformOrigin:"0 0"'
def tag_to(pose,t,dur=.5):
    J(f'tl.to("#TAG",{{{pose},duration:{dur},ease:"back.out(1.3)"}},{t:.3f});'); X("tear",t)
def tag_corner(t,dur=.45):
    J(f'tl.to("#TAG",{{x:0,y:0,scale:1,duration:{dur},ease:"power2.inOut"}},{t:.3f});')
def brow(t,hold=.8,sweat=False,both=False):
    J(f'tl.to("#TbrowR",{{y:-16,rotation:-8,svgOrigin:"250 245",duration:.15,ease:"back.out(3)"}},{t:.3f});tl.to("#TbrowR",{{y:0,rotation:0,duration:.25}},{t+hold:.3f});')
    if both: J(f'tl.to("#TbrowL",{{y:-12,rotation:10,svgOrigin:"150 248",duration:.15}},{t:.3f});tl.to("#TbrowL",{{y:0,rotation:0,duration:.25}},{t+hold:.3f});')
    if sweat: J(f'tl.fromTo("#Tsweat",{{opacity:1,y:0}},{{opacity:0,y:70,duration:.9,ease:"power1.in"}},{t+.1:.3f});')
def spin(t): J(f'tl.to("#Tflip",{{rotation:"+=360",duration:.6,ease:"back.out(1.5)"}},{t:.3f});'); X("pop",t)

# ======================= SCENES =======================
# 0 TAG intro: sonic logo receipt prints, TAG pops big with "?"
scene(0,0,f'<div class="rcpt" id="lg0" style="left:640px;top:200px;width:640px"><div class="rh" style="font-size:76px;white-space:nowrap">THE PRICE TAG</div><div class="dash"></div><div class="rr"><span>RECEIPT</span><span>#0003</span></div></div>'
      +'<div class="abs" id="q0" style="left:820px;top:240px;width:1000px"><div class="head m w0">WHAT DID THIS YEAR\'S</div><div class="head m w0">GAS <span class="hl">REALLY</span> COST?</div><div class="sub w0" style="margin-top:20px">One driver. One number. Opened at the end.</div></div>',sid="s0")
J(f'tl.fromTo("#lg0",{{y:-900}},{{y:0,duration:.9,ease:"steps(12)"}},0.05);tl.to("#lg0",{{y:-1150,rotation:-6,duration:.35,ease:"power2.in"}},1.25);')
X("tear",1.25)  # sonic logo (printer + ding) is placed by score_ep3.py
J(f'tl.set("#TAG",{{{BIG}}},0);tl.from("#Tflip",{{scale:0,rotation:-25,duration:.45,ease:"back.out(2.2)"}},1.45);'); X("pop",1.45)
J(f'tl.from("#Tq",{{scale:0,duration:.35,ease:"back.out(3)"}},1.7);tl.to("#Tq",{{rotation:12,duration:.12,yoyo:true,repeat:7}},2.0);')
words("#q0 .w0",ST[0]+.5,.45); brow(wt(0,"really"),1.0)
tag_corner(ST[1]-.15)
# 1-2 news slips
def news(i,outlet,head,sub,extra):
    return (f'<div class="rcpt boil" id="nw{i}" style="left:470px;top:200px;width:980px;padding-top:28px"><div class="rs" style="font-size:30px;opacity:.9">{html.escape(outlet)}</div><div class="dash" style="margin-top:14px"></div>'
            f'<div class="head s" style="text-align:center;margin-top:24px;font-size:60px;line-height:1.1">“{html.escape(head)}”</div><div class="rs" style="margin-top:18px;font-size:32px">{html.escape(sub)}</div>{extra}</div>')
scene(1,1,news(1,S[1][1][1],S[1][1][2],S[1][1][3],'<div style="display:flex;justify-content:center;gap:40px;margin-top:30px;align-items:flex-end">'+f'<div id="br1">{BARREL(150)}</div><div id="tk1a">{TANKER}</div><div id="tk1b">{TANKER}</div></div>')
      +slip("Reuters","Dec 8, 2026: oil extends decline"))
J(f'tl.from("#nw1",{{y:900,rotation:4,duration:.45,ease:"power3.out"}},{ST[1]:.3f});tl.from("#br1",{{y:-30,duration:.6,ease:"bounce.out"}},{wt(1,"sliding"):.3f});tl.to("#br1",{{y:20,duration:.6}},{wt(1,"low"):.3f});')
J(f'tl.from(["#tk1a","#tk1b"],{{x:400,opacity:0,duration:.6,stagger:.25}},{wt(1,"tankers"):.3f});tl.to("#tk1a",{{rotation:-8,y:10,duration:.2,yoyo:true,repeat:3}},{wt(1,"hit"):.3f});')
X("thud",wt(1,"hit"))
scene(2,2,news(2,S[2][1][1],S[2][1][2],S[2][1][3],'<div style="display:flex;justify-content:center;margin-top:26px"><div class="num" id="n2" style="font-size:120px">$3.46</div></div>')
      +'<div class="stamp" id="st2" style="left:1150px;top:640px">+50¢ vs 2025</div>'+slip("AAA","Dec 10, 2026: pump prices keep falling"))
J(f'tl.from("#nw2",{{y:900,rotation:-4,duration:.45,ease:"power3.out"}},{ST[2]:.3f});'); slam("#st2",wt(2,"over")); brow(wt(2,"over"),1.0,both=True)
# 3 signature line
scene(3,3,'<div class="abs" id="sg3" style="left:820px;top:260px;width:1000px"><div><span class="head s3">EVERYTHING</span></div><div><span class="head s3">HAS A</span> <span class="head s3 hl">PRICE TAG.</span></div></div>'
      +'<div class="abs" id="sg3b" style="left:820px;top:260px;width:1000px"><div><span class="head s4">TODAY WE FIND</span></div><div><span class="head s4" style="color:#D64545">THE REAL ONE.</span></div></div>')
tag_to(BIG,ST[3]); words("#sg3 .s3",ST[3]+.15,.3)
tb=wt(3,"Today"); J(f'tl.to("#sg3",{{opacity:0,duration:.15}},{tb-.1:.3f});'); words("#sg3b .s4",tb,.4); J(f'tl.set("#sg3b",{{opacity:0}},{ST[3]:.3f});tl.set("#sg3b",{{opacity:1}},{tb-.01:.3f});')
brow(wt(3,"real"),.9); tag_corner(ST[4]-.1)
# 4 Maya at the pump
scene(4,4,f'<div class="abs" id="pm4" style="left:1100px;top:300px">{PUMP(340,"$ -.--","pd4")}</div>'+char("c4","maya","Coffee",["Smile","BigSmile"],420,300,560)
      +'<div class="pill y" id="pl4" style="left:1060px;top:220px">HOLIDAY DRIVE</div><div class="abs head s" id="h4" style="left:120px;top:200px">MEET MAYA.</div>')
enter("#c4",ST[4]); fade("#h4",ST[4]+.1); J(f'tl.from("#pm4",{{x:300,opacity:0,duration:.5,ease:"back.out(1.4)"}},{ST[4]+.2:.3f});'); pop("#pl4",wt(4,"holiday")); face("c4","Smile","BigSmile",wt(4,"holiday"))
# 5 pump compare
scene(5,5,f'<div class="abs" style="left:330px;top:250px;text-align:center"><div class="sub">DEC 2025</div>{PUMP(300,"$2.94","pd5a")}</div><div class="abs" style="left:1050px;top:250px;text-align:center"><div class="sub">DEC 2026</div>{PUMP(300,"$0.00","pd5b")}</div>'
      +'<div class="stamp" id="st5" style="left:690px;top:560px">+52¢</div>'+slip("EIA",S[5][1][3]))
J(f'(function(){{const o={{v:2.94}};tl.to(o,{{v:3.464,duration:1.2,ease:"power2.out",onUpdate:()=>{{document.querySelector("#pd5b").textContent="$"+o.v.toFixed(2);}}}},{wt(5,"In early"):.3f});}})();')
J(f'tl.set("#pd5b",{{textContent:"$2.94"}},{ST[5]:.3f});'); slam("#st5",wt(5,"forty")+.3); brow(wt(5,"forty")+.3,.8,sweat=True)
# 6 chapter: receipt for one gallon
scene(6,6,'<div class="rcpt boil" id="r6" style="left:560px;top:200px;width:800px"><div class="rh" style="font-size:84px">RECEIPT FOR<br>ONE GALLON</div><div class="rs">REGULAR · U.S. AVERAGE</div><div id="p6" style="overflow:hidden;height:0"><div class="dash"></div>'
      +rc([("CRUDE OIL","$?.??"),("REFINING","$?.??"),("TO THE STATION","$?.??"),("TAXES","$?.??")])+'</div></div>')
J(f'tl.from("#r6",{{y:-900,duration:.9,ease:"steps(10)"}},{ST[6]:.3f});'); X("printer:0.9",ST[6]); printin("#p6",wt(6,"print"),330,1.2,12)
# 7 four parts
parts=[("crude","CRUDE OIL"),("refine","REFINING"),("truck","TO THE STATION"),("tax","TAXES")]
scene(7,7,"".join(f'<div class="tile" id="t7_{k}" style="left:{110+k*400}px;top:320px">{ICON(p,150)}<div class="tl">{n}</div></div>' for k,(p,n) in enumerate(parts))
      +'<div class="abs head s" id="h7" style="left:0;width:1920px;text-align:center;top:170px">EVERY GALLON SPLITS 4 WAYS</div>'+slip("EIA","Gasoline pump components"))
fade("#h7",ST[7]);
for k,w_ in enumerate(["Crude","refining","getting","taxes"]): pop(f"#t7_{k}",wt(7,w_))
# 8-9 receipt A (Sep 2025)
RA=[("CRUDE OIL","$1.53"),("REFINING","$0.56"),("DISTRIBUTION + STATION","$0.56"),("TAXES","$0.52")]
scene(8,9,f'<div class="rcpt boil" id="ra" style="left:820px;top:150px;width:800px"><div class="rh">SEP 2025</div><div class="rs">1 GAL REGULAR · $3.166</div><div class="dash"></div>'
      +"".join(f'<div class="rr" id="ra{k}"><span>{a}</span><span>{b}</span></div>' for k,(a,b) in enumerate(RA))
      +'<div class="dash"></div><div class="rr big" id="raT"><span>TOTAL</span><span>$3.17</span></div></div>'
      +char("c8","maya","Paper",["Calm","Suspicious"],120,330,560)+slip("EIA","Gasoline pump components, Sep 2025"))
enter("#c8",ST[8]); J(f'tl.from("#ra",{{y:-1000,duration:.8,ease:"steps(10)"}},{ST[8]:.3f});'); X("printer:0.8",ST[8])
J(f'tl.set("#ra1,#ra2,#ra3,#raT",{{opacity:0}},{ST[8]:.3f});tl.from("#ra0",{{opacity:0,duration:.05}},{ST[8]+.1:.3f});')
for k,w_ in [(1,"Refining"),(2,"Distribution"),(3,"Taxes")]: J(f'tl.set("#ra{k}",{{opacity:1}},{wt(9,w_):.3f});'); X("printer:0.25",wt(9,w_))
J(f'tl.set("#raT",{{opacity:1}},{ST[9]+d[9]-.6:.3f});'); X("ding",ST[9]+d[9]-.6); face("c8","Calm","Suspicious",ST[9]+1.0)
# 10-13 receipt B (Sep 2026) next to A
RB=[("CRUDE OIL","$2.26","+73¢","red"),("REFINING","$1.08","+52¢","red"),("TAXES","$0.52","SAME","ink"),("DISTRIBUTION + STATION","$0.49","−7¢","grn")]
scene(10,13,'<div class="rcpt" id="rsm" style="left:90px;top:230px;width:560px;opacity:.55;transform:rotate(-3deg)"><div class="rh" style="font-size:44px">SEP 2025</div><div class="rs">$3.166 / GAL</div><div class="dash"></div>'
      +"".join(f'<div class="rr" style="font-size:28px"><span>{a}</span><span>{b}</span></div>' for a,b in [RA[0],RA[1],RA[3],RA[2]])+'</div>'
      +f'<div class="rcpt boil" id="rb" style="left:760px;top:150px;width:860px"><div class="rh">SEP 2026</div><div class="rs">1 GAL REGULAR · $4.355</div><div class="dash"></div>'
      +"".join(f'<div class="rr" id="rb{k}"><span>{a}</span><span class="{c if c!="ink" else ""}">{b} <small style="font-size:28px">{dl}</small></span></div>' for k,(a,b,dl,c) in enumerate(RB))
      +'<div class="dash"></div><div class="rr big" id="rbT"><span>TOTAL</span><span>$4.36</span></div></div>'
      +'<div class="stamp ink" id="inn" style="left:1250px;top:640px;font-size:60px">TAXES: INNOCENT</div>'+slip("EIA","Gasoline pump components, Sep 2025 vs Sep 2026"))
J(f'tl.from("#rb",{{y:-1000,duration:.8,ease:"steps(10)"}},{ST[10]:.3f});tl.from("#rsm",{{x:-700,duration:.5,ease:"power3.out"}},{ST[10]:.3f});'); X("printer:0.8",ST[10])
J(f'tl.set("#rb0,#rb1,#rb2,#rb3,#rbT",{{opacity:0}},{ST[10]:.3f});')
for k,(i,w_) in enumerate([(11,"Crude"),(11,"Refining"),(12,"Taxes"),(13,"station")]):
    J(f'tl.set("#rb{k}",{{opacity:1}},{wt(i,w_):.3f});tl.from("#rb{k}",{{x:-30,duration:.2}},{wt(i,w_):.3f});'); X("printer:0.25",wt(i,w_))
brow(wt(11,"doubled"),1.2,sweat=True,both=True)
slam("#inn",wt(12,"innocent")); J(f'tl.fromTo("#Thalo",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3}},{wt(12,"innocent"):.3f});tl.to("#Thalo",{{opacity:0,duration:.3}},{ST[13]+.4:.3f});'); X("ding",wt(12,"innocent"))
J(f'tl.set("#rbT",{{opacity:1}},{ST[13]+d[13]-.6:.3f});'); X("ding",ST[13]+d[13]-.6)
# 14 our take
scene(14,14,'<div class="take" id="tk14" style="left:160px;top:200px">OUR TAKE</div><div class="abs head m" id="h14" style="left:160px;top:290px;width:1500px">THE RAISE WENT TO <span class="hl">OIL + REFINERS.</span></div>'
      +'<div class="pill r" id="c14a" style="left:160px;top:560px">OIL +73¢</div><div class="pill r" id="c14b" style="left:520px;top:560px">REFINERS +52¢</div><div class="pill" id="c14c" style="left:1000px;top:560px">TAXES ~0¢</div><div class="pill g" id="c14d" style="left:1340px;top:560px">STATION −7¢</div>'
      +'<div class="abs sub" id="sb14" style="left:160px;top:720px">Per gallon, Sep 2025 → Sep 2026 · EIA, our calculation</div>')
pop("#tk14",ST[14]); fade("#h14",ST[14]+.2)
for k,w_ in enumerate(["oil","refiners","taxes","station"]): pop(f"#c14{'abcd'[k]}",wt(14,w_))
# 15 the strait
scene(15,15,'<svg class="abs" id="mp15" style="left:360px;top:180px" width="1200" height="640" viewBox="0 0 1200 640"><path d="M0 0 H1200 V250 Q980 230 900 300 Q820 360 700 330 Q560 290 420 330 Q240 380 0 300Z" fill="#E4DCCB" stroke="#141A2A" stroke-width="8"/>'
      +'<path d="M0 640 V470 Q200 430 420 440 Q600 450 720 420 Q860 380 960 440 Q1080 500 1200 470 V640Z" fill="#E4DCCB" stroke="#141A2A" stroke-width="8"/>'
      +f'<text x="600" y="90" text-anchor="middle" font-family="Anton" font-size="44" fill="{INK}" opacity=".7">IRAN</text><text x="1020" y="590" text-anchor="middle" font-family="Anton" font-size="40" fill="{INK}" opacity=".7">OMAN</text></svg>'
      +f'<div class="abs" id="tk15a" style="left:520px;top:540px">{TANKER}</div><div class="abs" id="tk15b" style="left:900px;top:560px">{TANKER}</div>'
      +'<div class="pill k" id="pl15" style="left:640px;top:420px">STRAIT OF HORMUZ</div><div class="stamp" id="st15" style="left:1180px;top:660px;font-size:58px">~1/5 OF WORLD OIL</div>'
      +slip("EIA","Hormuz flows ~20 million barrels/day, about 1/5 of global use (2024)"))
J(f'tl.from("#mp15",{{scale:.85,opacity:0,duration:.5}},{ST[15]:.3f});'); pop("#pl15",wt(15,"Strait"))
J(f'tl.from(["#tk15a","#tk15b"],{{x:-500,duration:2.2,ease:"power1.out",stagger:.3}},{ST[15]:.3f});tl.to(["#tk15a","#tk15b"],{{rotation:6,duration:.25,yoyo:true,repeat:5}},{wt(15,"choked"):.3f});'); X("buzz",wt(15,"choked"))
slam("#st15",wt(15,"fifth"))
# chapter pulse on TAG hourglass at chapter starts
# 16 jump
scene(16,16,f'<div class="abs" id="br16" style="left:240px;top:300px">{BARREL(260)}</div><div class="rcpt boil" id="r16" style="left:640px;top:240px;width:1000px"><div class="rs" style="font-size:30px">WTI CRUDE · PER BARREL</div><div class="dash"></div>'
      +'<div class="rr big" style="font-size:96px;justify-content:center"><span id="n16">$66.96</span></div><div class="dash"></div><div class="rr"><span>BEFORE THE WAR</span><span>$66.96</span></div><div class="rr"><span>ABOUT A WEEK LATER</span><span class="red">$90.77</span></div></div>'
      +'<div class="stamp" id="st16" style="left:1180px;top:700px">IN ~1 WEEK</div>'+slip("St. Louis Fed","Aug 11, 2026, On the Economy blog"))
J(f'tl.from("#r16",{{y:-900,duration:.7,ease:"steps(9)"}},{ST[16]:.3f});'); X("printer:0.7",ST[16]); cnt("#n16",wt(16,"almost"),66.96,90.77,"$","",2,1.3); slam("#st16",wt(16,"week")); brow(wt(16,"ninety"),1.0,both=True)
J(f'tl.to("#br16",{{y:-40,duration:.3,yoyo:true,repeat:3,ease:"power1.inOut"}},{wt(16,"jumped"):.3f});')
# 17 rule of thumb
scene(17,17,'<div class="rcpt boil" id="r17" style="left:360px;top:230px;width:1200px;text-align:center"><div class="rs" style="font-size:30px">EIA RULE OF THUMB</div><div class="dash"></div>'
      +'<div style="display:flex;justify-content:center;align-items:center;gap:40px;margin-top:40px"><div class="num" id="a17" style="font-size:110px">+$1</div><div class="mono" style="font-size:40px">/ BARREL</div><div class="head" id="eq17" style="font-size:110px">=</div><div class="num red" id="b17" style="font-size:110px">+2.4¢</div><div class="mono" style="font-size:40px">/ GALLON</div></div>'
      +'<div class="rs" id="f17" style="margin-top:30px;font-size:32px">(a barrel holds 42 gallons)</div></div>'+slip("EIA via St. Louis Fed","rough rule, not exact"))
J(f'tl.from("#r17",{{y:-900,duration:.7,ease:"steps(9)"}},{ST[17]:.3f});'); X("printer:0.7",ST[17]); pop("#a17",wt(17,"dollar")); pop("#b17",wt(17,"two")); fade("#f17",wt(17,"gallon"))
# 18 chapter: rocket / feather title
scene(18,18,f'<div class="abs head" id="h18" style="left:0;width:1920px;top:300px;text-align:center">ROCKET UP.<br><span class="hl">FEATHER DOWN.</span></div><div class="abs" id="rk18" style="left:300px;top:340px">{ROCKET}</div><div class="abs" id="ft18" style="left:1500px;top:300px">{FEATHER}</div>')
words("#h18",ST[18]+.1,.3); J(f'tl.from("#rk18",{{y:700,duration:.8,ease:"power3.out"}},{ST[18]+.3:.3f});tl.from("#ft18",{{y:-600,rotation:40,duration:2.2,ease:"sine.out"}},{ST[18]+.3:.3f});'); X("swoosh",ST[18]+.3)
# 19 rocket vs feather race
scene(19,19,f'<div class="abs" id="rk19" style="left:420px;top:600px">{ROCKET}</div><div class="abs" id="ft19" style="left:1260px;top:230px">{FEATHER}</div>'
      +'<div class="pill r" id="p19a" style="left:640px;top:330px">PRICES UP: FAST</div><div class="pill g" id="p19b" style="left:1420px;top:560px">PRICES DOWN: SLOW</div><div class="take" id="tk19" style="left:760px;top:120px">ECONOMISTS CALL IT</div>')
pop("#tk19",ST[19]); J(f'tl.to("#rk19",{{y:-480,duration:.7,ease:"power3.in"}},{wt(19,"rocket"):.3f});tl.to("#rk19 .flame",{{scaleY:1.5,transformOrigin:"50% 0",duration:.08,yoyo:true,repeat:12}},{wt(19,"rocket"):.3f});'); X("swoosh",wt(19,"rocket"))
pop("#p19a",wt(19,"rocket")+.4); J(f'tl.to("#ft19",{{y:380,x:"+=0",rotation:25,duration:{d[19]-(wt(19,"feather")-ST[19])+.2:.2f},ease:"sine.inOut"}},{wt(19,"feather"):.3f});'); pop("#p19b",wt(19,"feather")+.3)
# 20 summer
scene(20,20,'<div class="rcpt boil" id="r20" style="left:300px;top:190px;width:1320px"><div class="rh" style="font-size:52px">SUMMER 2026</div><div class="dash"></div>'
      +'<div class="rr"><span></span><span>BEFORE</span><span>JUL 6</span><span>CHANGE</span></div>'
      +'<div class="rr big" id="o20"><span>OIL (WTI)</span><span>$99.76 (JUN 3)</span><span>$69.60</span><span class="grn">−30%</span></div>'
      +'<div class="rr big" id="g20"><span>GAS / GAL</span><span>$4.50 (MAY PEAK)</span><span class="red">$3.78</span><span class="red">STILL HIGH</span></div></div>'
      +slip("St. Louis Fed","Aug 11, 2026"))
J(f'tl.from("#r20",{{y:-900,duration:.7,ease:"steps(9)"}},{ST[20]:.3f});tl.set("#o20,#g20",{{opacity:0}},{ST[20]:.3f});tl.set("#o20",{{opacity:1}},{wt(20,"oil"):.3f});tl.set("#g20",{{opacity:1}},{wt(20,"Gas"):.3f});'); X("printer:0.7",ST[20]); X("printer:0.3",wt(20,"oil")); X("printer:0.3",wt(20,"Gas")); brow(wt(20,"still"),1.0,sweat=True)
# 21 slow cutters
scene(21,21,'<div class="sign" id="sg21" style="left:1140px;top:250px"><small>REGULAR</small><span id="sv21">3.78</span></div>'
      +f'<div class="abs" id="br21" style="left:1500px;top:500px">{BARREL(170)}</div><div class="pill g" id="pl21" style="left:1450px;top:430px">OIL ↓</div>'
      +char("c21","owner","BlazerBlackTee",["Calm","Cheeky"],560,300,520,True)
      +'<div class="abs head s" id="h21" style="left:110px;top:230px;width:520px">MOST OF US DON’T <span class="hl">SHOP AROUND</span></div>'+slip("St. Louis Fed","Aug 11, 2026, citing Borenstein, Cameron & Gilbert (1997)"))
enter("#c21",ST[21],300); fade("#h21",ST[21]+.2); pop("#pl21",ST[21]+.3)
J(f'(function(){{const v=["3.78","3.78","3.77","3.77","3.77","3.76","3.76","3.75"];const o={{v:0}};tl.to(o,{{v:7.99,duration:{d[21]-1.0:.2f},ease:"none",onUpdate:()=>{{document.querySelector("#sv21").textContent=v[Math.floor(o.v)];}}}},{ST[21]+.6:.3f});}})();')
face("c21","Calm","Cheeky",wt(21,"slow"))
# 22 our take 2
scene(22,22,'<div class="take" id="tk22" style="left:800px;top:220px">OUR TAKE</div><div class="abs head m" id="h22" style="left:800px;top:310px;width:900px">WHEN YOU <span class="hl">COMPARE,</span><br>SLOW CUTTERS LOSE.</div>'
      +'<div class="sign" id="sa22" style="left:820px;top:620px;width:240px;font-size:60px"><small>A</small>3.59</div><div class="sign" id="sb22" style="left:1120px;top:620px;width:240px;font-size:60px"><small>B</small>3.41</div>'
      +char("c22","maya","PointingUp",["Driven","BigSmile"],140,300,560))
enter("#c22",ST[22]); pop("#tk22",ST[22]+.1); fade("#h22",wt(22,"When")); pop("#sa22",wt(22,"compare")); pop("#sb22",wt(22,"compare")+.2)
J(f'tl.to("#sa22",{{opacity:.35,scale:.9,duration:.3}},{wt(22,"lose"):.3f});tl.to("#sb22",{{scale:1.12,duration:.3,ease:"back.out(3)"}},{wt(22,"lose"):.3f});'); face("c22","Driven","BigSmile",wt(22,"lose")); X("ding",wt(22,"lose"))
# 23 refinery
scene(23,23,f'<div class="abs" id="rf23" style="left:200px;top:300px">{REFINERY}</div>'+"".join(f'<div class="abs dr23" style="left:{860+k*80}px;top:{640-(k%2)*30}px">{DROP()}</div>' for k in range(6))
      +'<div class="abs head s" id="h23" style="left:900px;top:300px;width:820px">REFINERIES RUNNING HARD + <span class="hl">LOWER DEMAND</span></div>'+slip("EIA","Short-Term Energy Outlook, Dec 2026"))
J(f'tl.from("#rf23",{{y:200,opacity:0,duration:.5}},{ST[23]:.3f});tl.to("#rf23 .smoke",{{y:-30,opacity:.4,duration:1.2,repeat:3,yoyo:true}},{ST[23]:.3f});'); fade("#h23",wt(23,"EIA"))
J(f'tl.from("#s23 .dr23",{{y:-200,opacity:0,duration:.5,stagger:.35,ease:"bounce.out"}},{wt(23,"running"):.3f});'); X("pop",wt(23,"running")); X("pop",wt(23,"winter"))
# 24 chapter: 3 moves
scene(24,24,'<div class="rcpt boil" id="r24" style="left:560px;top:200px;width:800px"><div class="rh" style="font-size:96px">3 MOVES</div><div class="rs">WHAT YOU CAN CONTROL</div><div class="dash"></div>'
      +rc([("[ ] COMPARE",""),("[ ] DRIVE SMOOTHER",""),("[ ] BUDGET HIGH","")])+'</div>')
J(f'tl.from("#r24",{{y:-900,duration:.9,ease:"steps(10)"}},{ST[24]:.3f});'); X("printer:0.9",ST[24])
# 25-27 moves (one scene, checklist + detail panel per move)
MV=[("COMPARE BEFORE YOU FILL",'<div class="pill g" style="position:relative;display:inline-block">OHIO $2.82</div> &nbsp; <div class="pill r" style="position:relative;display:inline-block">CALIFORNIA $5.13</div>',"EIA weekly averages, Dec 7, 2026"),
    ("DRIVE SMOOTHER",f'<div style="display:flex;align-items:center;gap:30px">{SPEEDO}<div class="num red" style="font-size:96px">−15–30%</div></div><div class="sub">highway MPG lost to aggressive driving</div>',"fueleconomy.gov, Driving more efficiently"),
    ("BUDGET HIGH",'<div class="num" style="font-size:90px">ABOVE AVG</div><div class="sub">until late 2027 (vs the 2021–2025 average)</div>',"EIA Short-Term Energy Outlook, Dec 2026")]
inner=('<div class="rcpt" id="r25" style="left:110px;top:220px;width:640px"><div class="rh" style="font-size:60px">3 MOVES</div><div class="dash"></div>'
       +"".join(f'<div class="rr" id="m25_{k}"><span><span class="bx{k}">[ ]</span><span class="ck{k}" style="display:none;color:{GRN}">[✓]</span> {["COMPARE","DRIVE SMOOTH","BUDGET HIGH"][k]}</span></div>' for k,(n,_,_) in enumerate(MV))+'</div>')
for k,(n,body,src) in enumerate(MV):
    i=25+k
    inner+=(f'<div class="clip abs" id="mv{k}" data-start="{ST[i]:.3f}" data-duration="{d[i]:.3f}" style="left:840px;top:220px;width:980px">'
            f'<div class="head m" style="position:relative">{n}</div><div style="margin-top:40px;position:relative">{body}</div></div>'
            f'<div class="clip" data-start="{ST[i]:.3f}" data-duration="{d[i]:.3f}" style="position:absolute;inset:0">{slip(src.split(",")[0],",".join(src.split(",")[1:]).strip() or src)}</div>')
scene(25,27,inner)
for k in range(3):
    i=25+k; fade(f"#mv{k} .head.m",ST[i]+.1); fade(f"#mv{k} > div:last-child",ST[i]+.8)
    J(f'tl.set("#s25 .bx{k}",{{display:"none"}},{ST[i]+.5:.3f});tl.set("#s25 .ck{k}",{{display:"inline"}},{ST[i]+.5:.3f});tl.from("#s25 .ck{k}",{{scale:2,duration:.2}},{ST[i]+.5:.3f});'); X("thud",ST[i]+.5)
J(f'tl.fromTo("#ndl",{{rotation:-40,svgOrigin:"200 210"}},{{rotation:60,svgOrigin:"200 210",duration:.6,yoyo:true,repeat:3,ease:"power2.inOut"}},{wt(26,"aggressive"):.3f});')
# 28 reveal setup: TAG flies to centre, receipt prints the math (answer still hidden)
scene(28,29,'<div class="rcpt boil" id="r28" style="left:1010px;top:150px;width:820px"><div class="rh" style="font-size:52px">MAYA · 2026 GAS</div><div class="dash"></div>'
      +'<div class="rr" id="q28a"><span>12 GAL × 52 WEEKS</span><span>624 GAL</span></div><div class="rr" id="q28b"><span>2026 AVG / GAL</span><span>$3.84</span></div><div class="rr" id="q28c"><span>2025 AVG / GAL</span><span>$3.10</span></div><div class="dash"></div>'
      +'<div class="rr big"><span>EXTRA</span><span id="ans28">???</span></div></div>'
      +'<div class="stamp" id="st29" style="left:1130px;top:620px">REAL PRICE</div>'
      +'<div class="abs" id="src29" style="left:1010px;top:860px;width:820px;font-family:Anon;font-weight:700;font-size:24px;opacity:0">Our calculation: 624 gal × ($3.84 − $3.10), EIA STEO Dec 2026 annual averages. Maya is fictional.</div>')
tag_to(CTR,ST[28]); J(f'tl.to("#Tq",{{opacity:0,duration:.2}},{ST[28]:.3f});')
J(f'tl.from("#r28",{{y:-1000,duration:.7,ease:"steps(9)"}},{ST[28]+.2:.3f});tl.set("#q28a,#q28b,#q28c",{{opacity:0}},{ST[28]:.3f});'); X("printer:0.7",ST[28]+.2)
for k,w_ in zip("abc",["twelve","three eighty","three ten"]): J(f'tl.set("#q28{k}",{{opacity:1}},{wt(28,w_):.3f});'); X("printer:0.25",wt(28,w_))
J(f'tl.to("#Tflip",{{rotation:5,duration:.07,yoyo:true,repeat:{int((wt(29,"About")-ST[28]-1.0)/.07)},ease:"none"}},{ST[28]+.8:.3f});')
RV=wt(29,"About")
J(f'tl.to("#Tflip",{{scaleX:0,rotation:0,duration:.15,ease:"power1.in"}},{RV-.15:.3f});tl.set("#Tfront",{{visibility:"hidden"}},{RV:.3f});tl.set("#Tback",{{visibility:"visible"}},{RV:.3f});tl.to("#Tflip",{{scaleX:1,duration:.2,ease:"back.out(2)"}},{RV:.3f});tl.fromTo("#Tflip",{{scale:1}},{{scale:1.15,duration:.25,yoyo:true,repeat:1}},{RV:.3f});')
J(f'tl.set("#ans28",{{textContent:"$462",color:"{RED}"}},{RV+.2:.3f});tl.from("#ans28",{{scale:1.8,opacity:0,duration:.25,ease:"back.out(2)"}},{RV+.2:.3f});tl.to("#src29",{{opacity:.8,duration:.3}},{RV+.4:.3f});')
X("reveal",RV-.15); X("ding",RV); slam("#st29",RV+.5)
# 30 check the receipt (TAG flips back, back to corner, arm points)
scene(30,30,'<div class="abs" id="ck30" style="left:820px;top:300px;width:1000px"><div><span class="head e30">CHECK THE</span></div><div><span class="head e30 hl">RECEIPT.</span></div><div class="sub e30" style="margin-top:24px;font-family:Anon">Every number + source in the description</div></div>')
J(f'tl.to("#Tflip",{{scaleX:0,duration:.14}},{ST[30]:.3f});tl.set("#Tback",{{visibility:"hidden"}},{ST[30]+.14:.3f});tl.set("#Tfront",{{visibility:"visible"}},{ST[30]+.14:.3f});tl.to("#Tflip",{{scaleX:1,duration:.16}},{ST[30]+.14:.3f});')
tag_to(BIG,ST[30]+.1,.4); J(f'tl.to("#Tarm",{{attr:{{d:"M340,380 Q420,360 470,300"}},duration:.25,ease:"back.out(2)"}},{ST[30]+.4:.3f});'); words("#ck30 .e30",ST[30]+.2,.25)
J(f'tl.set("#Tfill",{{attr:{{y:150}}}},{ST[30]:.3f});')
tag_corner(ST[31]-.1)
# 31 CTA
scene(31,31,'<div class="abs" id="pd31" style="left:760px;top:200px;border:8px solid #141A2A;box-shadow:14px 14px 0 rgba(20,26,42,.2)"><img src="assets/debt_tracker_cover.png" width="860" style="display:block"/></div><div class="pill r" id="pl31" style="left:960px;top:740px">LINK IN THE DESCRIPTION ↓</div>'
      +char("c31","maya","PointingUp",["Smile","BigSmile"],140,300,560))
enter("#c31",ST[31]); J(f'tl.from("#pd31",{{x:1200,rotation:8,duration:.6,ease:"back.out(1.3)"}},{ST[31]+.3:.3f});'); X("tear",ST[31]+.3); pop("#pl31",wt(31,"linked"),.5,"ding"); face("c31","Smile","BigSmile",wt(31,"tracker"))
# 32 comments
scene(32,32,'<div class="abs head m" id="h32" style="left:0;width:1700px;top:200px;text-align:center">WHO GETS THE BLAME?</div>'
      +'<div class="bub" id="b32a" style="left:300px;top:420px">OIL</div><div class="bub" id="b32b" style="left:720px;top:470px">REFINERS</div><div class="bub" id="b32c" style="left:1220px;top:420px">STATIONS</div><div class="pill k" id="pl32" style="left:640px;top:700px">TELL US IN THE COMMENTS</div>')
fade("#h32",ST[32]); pop("#b32a",wt(32,"oil")); pop("#b32b",wt(32,"refiners")); pop("#b32c",wt(32,"stations")); pop("#pl32",wt(32,"Tell"))
# tail: sonic logo end card
sc.append(f'<div class="scene clip" id="end" data-start="{END:.3f}" data-duration="{TAIL:.3f}"><div class="rcpt" id="lgE" style="left:640px;top:300px;width:640px"><div class="rh" style="font-size:76px;white-space:nowrap">THE PRICE TAG</div><div class="rs">THE MONEY BEHIND EVERYDAY THINGS</div><div class="dash"></div><div class="rr"><span>CHECK THE RECEIPT</span><span>#0003</span></div></div></div>')
J(f'tl.fromTo("#lgE",{{y:-900}},{{y:0,duration:.9,ease:"steps(12)"}},{END+.05:.3f});'); pass  # sonic logo at END placed by score_ep3.py
J(f'tl.to("#TAG",{{x:-1500,y:300,scale:1.4,duration:.5,ease:"back.out(1.4)"}},{END+.2:.3f});')

# ---------- TAG global behaviour ----------
H0=ST[1]; H1=ST[28]
J(f'tl.fromTo("#Tfill",{{attr:{{y:530}}}},{{attr:{{y:170}},duration:{H1-H0:.3f},ease:"none"}},{H0:.3f});')   # hourglass: fills with progress
for i in (6,15,18,24):   # chapter tick + pulse
    J(f'tl.fromTo("#Tflip",{{scale:1}},{{scale:1.18,duration:.16,yoyo:true,repeat:1}},{ST[i]:.3f});tl.fromTo("#Tq",{{rotation:-25}},{{rotation:0,duration:.5,ease:"elastic.out(1,0.4)"}},{ST[i]:.3f});'); X("tick",ST[i])
J(f'tl.to("#TAG",{{y:"+=8",duration:.9,repeat:{int(TOT/.9)},yoyo:true,ease:"sine.inOut"}},0.2);')
for t in np.arange(2.3,TOT-1,3.7): J(f'tl.to("#Teyes",{{scaleY:.1,svgOrigin:"200 292",duration:.06}},{t:.2f});tl.to("#Teyes",{{scaleY:1,duration:.08}},{t+.09:.2f});')
# line boil (8 fps)
J(f'(function(){{const fl=["url(#b0)","url(#b1)","url(#b2)"];for(let i=0;i<{int(TOT*8)};i++){{tl.set(".boil",{{filter:fl[i%3]}},i/8);}}}})();')
# ---------- voice track + TAG lip-sync ----------
SR=24000; NS=int(TOT*SR)+SR; voice=np.zeros(NS)
for i in range(N):
    a,sr=sf.read(f"{BEATS}/a{i:02d}.wav"); assert sr==SR
    s=int(ST[i]*SR); voice[s:s+len(a)]+=a
sf.write(f"{OUT}/voice.wav",voice[:int(TOT*SR)],SR)
FPS=30; hop=SR//FPS; m=np.array([np.sqrt(np.mean(voice[k*hop:(k+1)*hop]**2)) for k in range(int(TOT*FPS))])
m=np.clip(m/np.percentile(m[m>0],95),0,1); m=np.convolve(m,[.25,.5,.25],"same")
J(f'(function(){{const M={json.dumps([round(float(x),2) for x in m])};let p=-1;for(let i=0;i<M.length;i++){{if(M[i]===p)continue;p=M[i];tl.set("#Tmouth",{{attr:{{ry:4+28*M[i],rx:30-6*M[i]}}}},i/30);}}}})();')
# ---------- captions (word level) ----------
caps=[]
for i in range(N):
    ws=S[i][0].split(); speak=d[i]-.35; tot=sum(len(w)+1 for w in ws); acc=0
    for w in ws: caps.append((ST[i]+acc/tot*speak,w)); acc+=len(w)+1
groups=[caps[j:j+5] for j in range(0,len(caps),5)]; caph=""
for gi,g in enumerate(groups):
    end=min(groups[gi+1][0][0] if gi+1<len(groups) else END, g[-1][0]+1.2)
    caph+=f'<div class="cap clip" id="cg{gi}" data-start="{g[0][0]:.3f}" data-duration="{end-g[0][0]:.3f}"><div class="capbox">'+"".join(f'<span class="w" id="w{gi}_{k}">{html.escape(w)}</span>' for k,(t,w) in enumerate(g))+'</div></div>'
    for k,(t,w) in enumerate(g):
        nt=g[k+1][0] if k+1<len(g) else end
        J(f'tl.to("#w{gi}_{k}",{{color:"{YEL}",duration:.05}},{t:.3f});tl.to("#w{gi}_{k}",{{color:"{PAPER}",duration:.05}},{max(t+.1,nt-.02):.3f});')
here=os.path.dirname(os.path.abspath(__file__)); CSS=open(f"{here}/ep3.css").read()
FILT="".join(f'<filter id="b{k}"><feTurbulence type="fractalNoise" baseFrequency="0.025" numOctaves="1" seed="{s}"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>' for k,s in enumerate((1,7,13)))
doc=f'''<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1920" data-height="1080">
<svg width="0" height="0" style="position:absolute"><defs>{FILT}</defs></svg>
<div class="clip" id="bg" data-start="0" data-duration="{TOT}" style="position:absolute;inset:0"><svg class="grain" width="1920" height="1080"><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1920" height="1080" filter="url(#gr)"/></svg><div class="brand">THE PRICE TAG</div></div>
{"".join(sc)}{TAG}{caph}
<audio class="clip" id="aud" src="assets/mix.wav" data-start="0" data-duration="{TOT}"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(JS)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
open(f"{OUT}/index.html","w").write(doc); json.dump(SFX,open(f"{OUT}/sfx.json","w"))
json.dump({"ST":ST,"END":END,"TOT":TOT,"RV":RV},open(f"{OUT}/timing.json","w")); print("ok",TOT,len(SFX),"reveal at",round(RV,2))

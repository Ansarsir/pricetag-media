# Build the Episode 2 HyperFrames composition (credit score vs salary).
# usage: python3 build_ep2.py <beat_dir with script.py+durs.json> <out_project_dir>
import json, sys, html, math, os
BEATS=sys.argv[1]; OUT=sys.argv[2]
sys.path.insert(0,BEATS); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from script import S
import peeps
durs=json.load(open(f"{BEATS}/durs.json")); N=len(S)
ST=[round(sum(durs[:i]),3) for i in range(N)]; TOT=round(sum(durs),3)
# scene ids keep the first-draft numbering; ORDER maps playback position -> scene id
ORDER=list(range(0,22))+list(range(24,35))+[22,35,36,37]; assert len(ORDER)==N
T={sid:ST[k] for k,sid in enumerate(ORDER)}; DD={sid:durs[k] for k,sid in enumerate(ORDER)}
SC={sid:S[k] for k,sid in enumerate(ORDER)}
VB=peeps.VB
CAST={"maya":dict(head="MediumBangs",skin="#C68642",top="#FFB800"),
      "dev":dict(head="ShortTwo",skin="#8D5524",top="#3D7BFF"),
      "ins":dict(head="Bun",skin="#F1C27D",top="#2FA36B"),
      "bank":dict(head="GrayShort",skin="#E0AC69",top="#2a3450",extra={"blazerColor":"#2a3450"})}
JS=[]; SFX=[]; sc=[]
def J(s): JS.append(s)
def char(cid,who,pose,faces,x,y,w=560,flip=False):
    c=CAST[who]
    svg=peeps.effigy(pose,c["head"],faces[0],skin=c["skin"],top=c["top"],extra=c.get("extra"),head_opts=c.get("head_opts"),faces=faces)
    fl="transform:scaleX(-1);" if flip else ""
    return f'<div class="char" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px"><div style="{fl}"><svg viewBox="{VB}" width="{w}">{svg}</svg></div></div>'
def enter(sel,t,dx=-300,dy=0): J(f'tl.from("{sel}",{{x:{dx},y:{dy},opacity:0,duration:0.55,ease:"back.out(1.4)"}},{t:.3f});')
def bob(sel,t,d): J(f'tl.to("{sel} svg",{{y:-12,duration:0.6,yoyo:true,repeat:{max(1,int(d/0.6)-1)},ease:"sine.inOut"}},{t:.3f});')
def face(cid,a,b,t): J(f'tl.set("#{cid} .f_{a}",{{opacity:0}},{t:.3f});tl.set("#{cid} .f_{b}",{{opacity:1}},{t:.3f});')
def tilt(cid,t,deg=-5): J(f'tl.to("#{cid} .head",{{rotation:{deg},svgOrigin:"650 820",duration:0.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{t:.3f});')
def pop(sel,t,ease="back.out(2)",d=0.5): J(f'tl.from("{sel}",{{scale:0,opacity:0,duration:{d},ease:"{ease}"}},{t:.3f});')
def fade(sel,t,y=30): J(f'tl.from("{sel}",{{y:{y},opacity:0,duration:0.45,ease:"power2.out"}},{t:.3f});')
def slam(sel,t): J(f'tl.from("{sel}",{{scale:3,opacity:0,rotation:-20,duration:.3,ease:"power4.in"}},{t:.3f});')
def cnt(sel,t,v,pre="$",post="",dec=0,d=1.6,comma=False):
    fmt='o.v.toLocaleString("en-US",{minimumFractionDigits:%d,maximumFractionDigits:%d})'%(dec,dec) if comma else f'o.v.toFixed({dec})'
    J(f'(function(){{const o={{v:0}};tl.to(o,{{v:{v},duration:{d},ease:"power2.out",onUpdate:()=>{{document.querySelector("{sel}").textContent="{pre}"+{fmt}+"{post}";}}}},{t:.3f});}})();')
def scene(i,inner): sc.append(f'<div class="scene clip" id="s{i}" data-start="{T[i]:.3f}" data-duration="{DD[i]:.3f}">{inner}</div>')
d=DD
def src(txt,top=860,left=0,width=1920): return f'<div class="abs src" style="left:{left}px;width:{width}px;top:{top}px">{html.escape(txt)}</div>'

# ---------- props ----------
def CHECK(col="#2FA36B",amt="$ ▬▬▬",w=380): return f'<div class="cheque" style="width:{w}px"><div class="ch1">PAYCHECK</div><div class="ch2">{amt}</div><div class="chl"></div><div class="chl s"></div><div class="chb" style="background:{col}"></div></div>'
def GAUGE(gid,w=700,label=True):
    labs=f'<text x="70" y="440" font-size="40" font-weight="800" text-anchor="middle" fill="#141A2A">300</text><text x="630" y="440" font-size="40" font-weight="800" text-anchor="middle" fill="#141A2A">850</text>' if label else ''
    return f'''<svg viewBox="0 0 700 460" width="{w}"><defs><linearGradient id="gg{gid}"><stop offset="0" stop-color="#E5484D"/><stop offset=".5" stop-color="#FFB800"/><stop offset="1" stop-color="#2FA36B"/></linearGradient></defs><path d="M70 380 A280 280 0 0 1 630 380" stroke="#141A2A" stroke-width="76" fill="none"/><path d="M70 380 A280 280 0 0 1 630 380" stroke="url(#gg{gid})" stroke-width="60" fill="none"/>{labs}<g id="nd{gid}"><line x1="350" y1="380" x2="350" y2="150" stroke="#141A2A" stroke-width="16" stroke-linecap="round"/><circle cx="350" cy="380" r="28" fill="#141A2A"/></g></svg>'''
def needle(gid,t,a0,a1,dur=1.6,ease="elastic.out(1,0.45)"): J(f'tl.fromTo("#nd{gid}",{{rotation:{a0},svgOrigin:"350 380"}},{{rotation:{a1},svgOrigin:"350 380",duration:{dur},ease:"{ease}"}},{t:.3f});')
CAR='''<svg viewBox="0 0 620 300" width="620"><path d="M40 200 q0 -50 50 -55 l70 -10 l70 -70 q20 -18 50 -18 h140 q30 0 50 22 l60 66 l60 10 q40 8 40 50 v35 h-590z" fill="#E5484D" stroke="#141A2A" stroke-width="8" stroke-linejoin="round"/><path d="M250 75 h110 v70 h-170z" fill="#bcd3ff" stroke="#141A2A" stroke-width="6"/><path d="M380 75 h40 q20 0 35 18 l45 52 h-120z" fill="#bcd3ff" stroke="#141A2A" stroke-width="6"/><g class="wheel"><circle cx="160" cy="235" r="50" fill="#141A2A"/><circle cx="160" cy="235" r="20" fill="#e5ddcc"/></g><g class="wheel"><circle cx="480" cy="235" r="50" fill="#141A2A"/><circle cx="480" cy="235" r="20" fill="#e5ddcc"/></g><rect x="560" y="170" width="30" height="18" rx="6" fill="#FFB800"/></svg>'''
SHIELD='''<svg viewBox="0 0 400 460" width="400"><path d="M200 20 L370 80 V220 Q370 370 200 440 Q30 370 30 220 V80Z" fill="#2FA36B" stroke="#141A2A" stroke-width="10" stroke-linejoin="round"/><path d="M200 70 L320 112 V220 Q320 330 200 385Z" fill="#fff" opacity=".25"/><path d="M125 230 l55 55 l105 -115" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
NEWS='<div class="paper"><div class="pmast">CREDIT NEWS</div><div class="pline"></div><div class="phead" id="PH">{h}</div><div class="pdate">{dt}</div><div class="pcols"><div class="pl"></div><div class="pl"></div><div class="pl s"></div><div class="pl"></div></div></div>'

# 0 duo
scene(0, '<div class="abs headline" id="h0" style="left:0;width:1920px;top:110px">Same job. Same pay.</div>'
      +f'<div class="abs" id="ck0a" style="left:700px;top:430px;transform:rotate(-5deg)">{CHECK()}</div><div class="abs eq" id="eq0" style="left:925px;top:640px">=</div><div class="abs" id="ck0b" style="left:860px;top:700px;transform:rotate(4deg)">{CHECK()}</div>'
      +char("c0a","maya","Explaining",["Smile","BigSmile"],80,330,600)+char("c0b","dev","Hoodie",["Calm","SmileTeeth"],1260,330,600,True)
      +'<div class="abs nametag" id="nt0a" style="left:260px;top:300px">Maya</div><div class="abs nametag blue" id="nt0b" style="left:1480px;top:300px">Dev</div>')
enter("#c0a",T[0]); enter("#c0b",T[0],300); fade("#h0",T[0]+.1); pop("#nt0a",T[0]+.4); pop("#nt0b",T[0]+.6)
pop("#ck0a",T[0]+2.2); pop("#ck0b",T[0]+3.0); pop("#eq0",T[0]+3.4); face("c0a","Smile","BigSmile",T[0]+3.4); face("c0b","Calm","SmileTeeth",T[0]+3.4)
SFX+=[(T[0]+2.2,"pop"),(T[0]+3.0,"pop"),(T[0]+3.4,"ding")]
# 1 bills pile on Dev
bills=[("Car loan","+$133/mo"),("Insurance","+$132/mo")]
scene(1, '<div class="abs yearchip" id="yc1" style="left:1340px;top:110px">1 YEAR LATER</div>'
      +"".join(f'<div class="abs bill" id="bl1_{k}" style="left:{760+k*60}px;top:{300+k*170}px;transform:rotate({(-3,2,-1)[k]}deg)"><span>{b}</span><b>{a}</b></div>' for k,(b,a) in enumerate(bills))
      +'<div class="abs mtag" id="mt1" style="left:1380px;top:400px"><div class="mtq">?</div><div class="mts">per year</div></div>'
      +char("c1","dev","Hoodie",["Concerned","Tired"],60,330,600))
enter("#c1",T[1]); pop("#yc1",T[1]+.1)
J(f'tl.from("#mt1",{{scale:0,rotation:-30,opacity:0,duration:.6,ease:"back.out(2.2)"}},{T[1]+3.6:.3f});tl.to("#mt1",{{rotation:6,duration:.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{T[1]+4.3:.3f});tl.to("#mt1",{{x:420,y:-400,scale:.35,opacity:0,duration:.55,ease:"power2.in"}},{T[1]+d[1]-.6:.3f});'); SFX+=[(T[1]+3.6,"ding")]
for k in range(2): J(f'tl.from("#bl1_{k}",{{y:-700,rotation:{(k-1)*25},duration:.55,ease:"bounce.out"}},{T[1]+1.0+k*.55:.3f});'); SFX.append((T[1]+1.4+k*.55,"thud"))
face("c1","Concerned","Tired",T[1]+2.4); tilt("c1",T[1]+2.6,7)
# 2 gauge
scene(2, f'<div class="abs" id="g2" style="left:610px;top:170px">{GAUGE("g2")}</div><div class="abs bignum" id="n2" style="left:0;width:1920px;top:600px">???</div><div class="abs sub" id="sb2" style="left:0;width:1920px;top:830px">one three-digit number, 300 to 850</div>')
pop("#g2",T[2],"back.out(1.6)"); needle("g2",T[2]+.3,-85,70,2.4); fade("#n2",T[2]+.8); fade("#sb2",T[2]+1.2); SFX.append((T[2]+.3,"swoosh"))
J(f'(function(){{const o={{v:300}};tl.to(o,{{v:850,duration:2.4,ease:"power1.inOut",onUpdate:()=>{{document.querySelector("#n2").textContent=Math.round(o.v);}}}},{T[2]+.8:.3f});}})();')
# 3 title
scene(3, f'<div class="abs" id="ck3" style="left:300px;top:330px;transform:rotate(-8deg)">{CHECK(w=460)}</div><div class="abs vs" id="vs3">VS</div><div class="abs" id="g3" style="left:1160px;top:300px">{GAUGE("g3",520,False)}</div><div class="abs headline" id="h3" style="left:0;width:1920px;top:110px">Score vs. Salary</div><div class="abs sub" id="sb3" style="left:0;width:1920px;top:760px">Why the 3-digit number wins</div>')
pop("#ck3",T[3]); pop("#g3",T[3]+.2); needle("g3",T[3]+.3,-70,55,1.4); slam("#vs3",T[3]+.7); fade("#h3",T[3]+.1); fade("#sb3",T[3]+1.2); SFX.append((T[3]+.7,"thud"))
J(f'tl.to("#g3",{{scale:1.12,duration:.3,yoyo:true,repeat:1}},{T[3]+2.0:.3f});tl.to("#ck3",{{scale:.85,opacity:.6,duration:.4}},{T[3]+2.0:.3f});')
# 4 paystub
scene(4, '<div class="abs stub" id="pb4"><div class="sth">PAY STUB</div><div class="strow"><span>Gross salary</span><span>$ ▬▬,▬▬▬</span></div><div class="strow"><span>Taxes</span><span>− ▬▬▬</span></div><div class="strow"><span>Take-home</span><span>$ ▬▬▬▬</span></div></div><div class="abs stamp red" id="stp4" style="left:800px;top:640px;font-size:72px">NOT IN YOUR SCORE</div>'
      +char("c4","maya","Paper",["Calm","Awe"],60,330,600))
enter("#c4",T[4]); fade("#pb4",T[4]+.2,200); slam("#stp4",T[4]+2.0); face("c4","Calm","Awe",T[4]+2.2); SFX.append((T[4]+2.1,"thud"))
# 5 xlist
xs=SC[5][1][1]
scene(5, '<div class="abs headline" id="h5" style="left:600px;width:1300px;top:120px">Not in your FICO Score</div>'+"".join(f'<div class="abs xrow" id="xr5_{k}" style="top:{300+k*170}px">{x}<div class="strike" id="sk5_{k}"></div></div>' for k,x in enumerate(xs))+src("Source: myFICO, “What’s in my FICO Scores”",880,600,1300)
      +char("c5","maya","Paper",["Suspicious","Cheeky"],40,380,520))
enter("#c5",T[5]); fade("#h5",T[5])
for k in range(3): J(f'tl.from("#xr5_{k}",{{x:400,opacity:0,duration:.4,ease:"back.out(1.5)"}},{T[5]+.6+k*.55:.3f});tl.from("#sk5_{k}",{{scaleX:0,transformOrigin:"left",duration:.3}},{T[5]+1.0+k*.55:.3f});'); SFX.append((T[5]+1.0+k*.55,"pop"))
face("c5","Suspicious","Cheeky",T[5]+2.6)
# 6-9 donut
PIE=[("Payment history",35,"#E5484D"),("Amounts owed",30,"#FFB800"),("Length of history",15,"#3D7BFF"),("New credit",10,"#2FA36B"),("Credit mix",10,"#7c5cff")]
C=2*math.pi*200
def donut(i,hl):
    segs=""; acc=0
    for k,(n,p,c) in enumerate(PIE):
        L=C*p/100; op=1 if (hl is None or k in hl) else .18
        segs+=f'<circle class="seg" id="sg{i}_{k}" cx="300" cy="300" r="200" stroke="{c}" stroke-width="130" fill="none" stroke-dasharray="{L-4:.1f} {C:.1f}" stroke-dashoffset="{-C*acc/100:.1f}" transform="rotate(-90 300 300)" opacity="{op}"/>'
        acc+=p
    legend="".join(f'<div class="leg {"on" if (hl is None or k in hl) else ""}" style="top:{200+k*130}px"><i style="background:{c}"></i>{n}<b>{p}%</b></div>' for k,(n,p,c) in enumerate(PIE))
    return f'<svg class="abs" id="pie{i}" style="left:160px;top:190px" width="600" height="600" viewBox="0 0 600 600"><circle cx="300" cy="300" r="270" fill="#fff" stroke="#141A2A" stroke-width="6"/><circle cx="300" cy="300" r="132" fill="#F4EFE6"/>{segs}</svg><div class="abs pc" id="pct{i}" style="left:160px;top:430px;width:600px">{"FICO" if hl is None else ("+".join(str(PIE[k][1]) for k in hl) if len(hl)>1 else str(PIE[hl[0]][1])+"%")}</div><div class="abs legend" id="lg{i}">{legend}</div>'
for i,hl in [(6,None),(7,[0]),(8,[1]),(9,[2,3,4])]:
    scene(i, donut(i,hl)+src("Source: myFICO",880,980,800))
J(f'tl.from("#s6 .seg",{{attr:{{"stroke-dasharray":"0 {C:.1f}"}},duration:.6,stagger:.25,ease:"power2.out"}},{T[6]+.1:.3f});tl.from("#s6 .leg",{{x:200,opacity:0,duration:.4,stagger:.2}},{T[6]+.1:.3f});')
SFX.append((T[6]+.1,"swoosh"))
for i in (7,8,9): J(f'tl.from("#s{i} .leg.on",{{scale:.85,duration:.4,ease:"back.out(2.5)"}},{T[i]+.2:.3f});tl.from("#pct{i}",{{scale:.4,opacity:0,duration:.4,ease:"back.out(2)"}},{T[i]+.2:.3f});'); SFX.append((T[i]+.2,"pop"))
J(f'tl.to("#sg7_0",{{scale:1.06,transformOrigin:"300px 300px",duration:.4,yoyo:true,repeat:3}},{T[7]+.5:.3f});')
# 10 missing
miss=SC[10][1][1]
scene(10, '<div class="abs headline" id="h10" style="left:600px;width:1300px;top:120px">What’s missing?</div>'+"".join(f'<div class="abs ghost" id="gh10_{k}" style="left:{640+k*420}px;top:380px"><div class="q">?</div>{m}</div>' for k,m in enumerate(miss))
      +char("c10","dev","TeeArmsCrossed",["Serious","Contempt"],40,380,520))
enter("#c10",T[10]); fade("#h10",T[10])
for k in range(3): J(f'tl.from("#gh10_{k}",{{y:80,opacity:0,duration:.4,ease:"back.out(1.6)"}},{T[10]+.9+k*.8:.3f});tl.to("#gh10_{k} .q",{{rotation:15,duration:.12,yoyo:true,repeat:5}},{T[10]+1.2+k*.8:.3f});'); SFX.append((T[10]+.9+k*.8,"pop"))
face("c10","Serious","Contempt",T[10]+3.2)
# 11 opinion race
scene(11, '<div class="abs optag" id="ot11">OUR TAKE</div><div class="abs bubble" id="bb11" style="left:760px;top:220px;width:900px">A little unfair… <b>but good news.</b></div>'
      +'<div class="abs track" style="top:560px"><span>Your score</span><div class="runner" id="rn11a">🚀</div></div><div class="abs track" style="top:740px"><span>Your salary</span><div class="runner" id="rn11b">🐢</div></div>'
      +char("c11","maya","Explaining",["Concerned","Driven"],40,330,560))
enter("#c11",T[11]); pop("#ot11",T[11]+.1); pop("#bb11",T[11]+.6); face("c11","Concerned","Driven",T[11]+3.0)
J(f'tl.fromTo("#rn11a",{{x:0}},{{x:820,duration:2.2,ease:"power3.in"}},{T[11]+4.0:.3f});tl.fromTo("#rn11b",{{x:0}},{{x:160,duration:3.0,ease:"none"}},{T[11]+4.0:.3f});'); SFX.append((T[11]+4.0,"swoosh"))
# 12 title the bill
scene(12, '<div class="abs receipt2" id="rc12"><div class="rt">THE BILL</div><div class="rl"></div><div class="rl s"></div><div class="rl"></div><div class="rl s"></div></div><div class="abs headline big" id="h12" style="left:700px;width:1200px;top:330px">The bill</div><div class="abs sub" id="sb12" style="left:700px;width:1200px;top:520px">Same car. Two scores.</div>')
J(f'tl.from("#rc12",{{y:-900,rotation:-15,duration:.7,ease:"bounce.out"}},{T[12]:.3f});'); pop("#h12",T[12]+.4); fade("#sb12",T[12]+1.6); SFX.append((T[12]+.6,"thud"))
# 13 car
scene(13, f'<div class="abs" id="car13" style="left:650px;top:430px">{CAR}</div><div class="abs road" style="top:740px"></div><div class="abs tag" id="tg13" style="left:700px;top:170px">$30,000</div><div class="abs pill dark" id="pl13" style="left:1250px;top:205px">60-month loan</div>')
J(f'tl.from("#car13",{{x:-1500,duration:1.0,ease:"power3.out"}},{T[13]:.3f});tl.to("#car13 .wheel",{{rotation:720,svgOrigin:"320 235",duration:1.0}},{T[13]:.3f});'); pop("#tg13",T[13]+.9,"elastic.out(1,0.5)",.8); pop("#pl13",T[13]+1.6); SFX+= [(T[13],"swoosh"),(T[13]+.9,"ding")]
# 14 Maya rate
scene(14, f'<div class="abs" id="g14" style="left:1180px;top:120px">{GAUGE("g14",520,False)}</div><div class="abs bignum green" id="n14" style="left:640px;width:1200px;top:450px">0%</div><div class="abs sub" id="sb14" style="left:640px;width:1200px;top:690px">Maya · top-tier score · avg. new-car APR</div>'+src("Super prime (781–850), Q2 2026 · Experian via Bankrate",880,640,1200)
      +char("c14","maya","Explaining",["Smile","BigSmile"],40,330,600))
enter("#c14",T[14]); pop("#g14",T[14]+.2); needle("g14",T[14]+.3,-80,62,1.6); cnt("#n14",T[14]+2.5,4.41,"","%",2,2.0); fade("#sb14",T[14]+3.0); face("c14","Smile","BigSmile",T[14]+4.5); bob("#c14",T[14]+.5,d[14])
# 15 Dev rate
scene(15, f'<div class="abs" id="g15" style="left:1180px;top:120px">{GAUGE("g15",520,False)}</div><div class="abs bignum red" id="n15" style="left:640px;width:1200px;top:450px">0%</div><div class="abs sub" id="sb15" style="left:640px;width:1200px;top:690px">Dev · subprime score · avg. new-car APR</div>'+src("Subprime (501–600), Q2 2026 · Experian via Bankrate",880,640,1200)
      +char("c15","dev","Hoodie",["Concerned","ConcernedFear"],40,330,600))
enter("#c15",T[15]); pop("#g15",T[15]+.2); needle("g15",T[15]+.3,30,-38,1.4); cnt("#n15",T[15]+1.0,13.52,"","%",2,2.0); fade("#sb15",T[15]+1.6); face("c15","Concerned","ConcernedFear",T[15]+2.4); tilt("c15",T[15]+2.6,6)
# 16 split monthly
scene(16, '<div class="abs card2 good" id="pa16" style="left:420px;top:300px"><div class="lab">Maya pays</div><div class="val">$558</div><div class="lab">a month</div></div><div class="abs card2 bad" id="pb16" style="left:1060px;top:300px"><div class="lab">Dev pays</div><div class="val">$691</div><div class="lab">a month</div></div><div class="abs diffchip" id="df16">+$133 every month</div>'+src("$30,000 new-car loan, 60 months, at 4.41% vs 13.52% APR · our calculation",860))
pop("#pa16",T[16]+.2); pop("#pb16",T[16]+2.2); slam("#df16",T[16]+3.6); SFX+= [(T[16]+.2,"pop"),(T[16]+2.2,"pop"),(T[16]+3.6,"thud")]
# 17 interest bars
scene(17, '<div class="abs headline" id="h17" style="left:0;width:1920px;top:90px">Total interest, same car</div><div class="abs barwrap" style="left:560px"><div class="vbar g" id="vb17a"></div><div class="blab">Maya<br><b>$3,484</b></div></div><div class="abs barwrap" style="left:1060px"><div class="vbar r" id="vb17b"></div><div class="blab">Dev<br><b>$11,436</b></div></div><div class="abs diffchip" id="df17" style="left:1380px;top:300px">+$7,952</div>'+src("$30,000, 60 months, Experian Q2 2026 average APRs · our calculation",860))
fade("#h17",T[17]); J(f'tl.from("#vb17a",{{scaleY:0,transformOrigin:"bottom",duration:.8,ease:"power2.out"}},{T[17]+.6:.3f});tl.from("#vb17b",{{scaleY:0,transformOrigin:"bottom",duration:1.6,ease:"power2.out"}},{T[17]+1.2:.3f});'); slam("#df17",T[17]+3.0); SFX+= [(T[17]+1.2,"swoosh"),(T[17]+3.0,"coins")]
# 18 insurance shield
scene(18, f'<div class="abs" id="sh18" style="left:760px;top:220px">{SHIELD}</div><div class="abs pill dark" id="pl18" style="left:1180px;top:330px">Car insurance</div><div class="abs pill red" id="pr18" style="left:1180px;top:470px;white-space:nowrap">uses credit history</div>'
      +char("c18","ins","Paper",["Calm","Explaining"],60,330,600))
enter("#c18",T[18]); pop("#sh18",T[18]+.4,"back.out(1.6)"); pop("#pl18",T[18]+1.0); pop("#pr18",T[18]+3.0); face("c18","Calm","Explaining",T[18]+3.0); bob("#c18",T[18]+.5,d[18]); SFX.append((T[18]+3.0,"pop"))
# 19 number
scene(19, '<div class="abs newsflag" id="nf19">NerdWallet · Nov 2026</div><div class="abs bignum red" id="n19" style="left:0;width:1920px;top:250px">$0</div><div class="abs sub" id="sb19" style="left:0;width:1920px;top:500px">median yearly full-coverage premium, poor credit</div>'
      +"".join(f'<div class="abs doc" id="dc19_{k}" style="left:{360+k*320}px;top:640px"></div>' for k in range(4))+src("Source: NerdWallet analysis of 2026 rates, clean driving record",860))
pop("#nf19",T[19]); cnt("#n19",T[19]+1.4,3944,"$","",0,2.6,True); fade("#sb19",T[19]+2.0); J(f'tl.from("#s19 .doc",{{y:200,opacity:0,duration:.5,stagger:.25,ease:"back.out(1.5)"}},{T[19]+3.0:.3f});')
# 20 compare
scene(20, '<div class="abs hbar" style="top:300px"><span>Good credit</span><div class="hb g" id="hb20a"></div><b>$2,359</b></div><div class="abs hbar" style="top:500px"><span>Poor credit</span><div class="hb r" id="hb20b"></div><b>$3,944</b></div><div class="abs diffchip" id="df20" style="left:1370px;top:680px">+67%</div><div class="abs sub" id="sb20" style="left:0;width:1300px;top:720px">same clean driving record</div>'+src("Median full-coverage premiums · NerdWallet, Nov 2026",860))
J(f'tl.from("#hb20a",{{scaleX:0,transformOrigin:"left",duration:.8}},{T[20]+.2:.3f});tl.from("#hb20b",{{scaleX:0,transformOrigin:"left",duration:1.2}},{T[20]+1.0:.3f});'); slam("#df20",T[20]+4.2); fade("#sb20",T[20]+5.4); SFX+= [(T[20]+4.2,"thud")]
# 21 states
st=SC[21][1][1]
scene(21, '<div class="abs headline" id="h21" style="left:0;width:1920px;top:140px;font-size:68px">These states ban credit-based car insurance pricing</div>'+"".join(f'<div class="abs statepill" id="sp21_{k}" style="left:{180+k*540}px;top:420px">{s}</div>' for k,s in enumerate(st))+'<div class="abs sub" id="sb21" style="left:0;width:1920px;top:660px">Most other states allow it</div>'+src("Source: NerdWallet, Nov 2026",860))
fade("#h21",T[21])
for k in range(3): pop(f"#sp21_{k}",T[21]+1.6+k*.5); SFX.append((T[21]+1.6+k*.5,"pop"))
fade("#sb21",T[21]+3.4)
# 22 REVEAL of the mystery price tag (plays right before the CTA)
_w=SC[22][0]; _f=_w.index("about")/len(_w); RV=T[22]+_f*(d[22]-.35)
scene(22, '<div class="abs burst22" style="left:860px;top:220px"></div><div class="abs burst22" style="left:860px;top:220px"></div><div class="abs mtag big" id="mt22" style="left:560px;top:110px"><div class="mtq" id="mq22">?</div><div class="mtv" id="mv22">$3,181<small> a year</small></div></div>'
      +'<div class="abs revrows" id="rr22"><div><span>Car loan</span><b>+$1,596</b></div><div><span>Insurance</span><b>+$1,585</b></div></div>'
      +'<div class="abs headline" id="h22" style="left:310px;width:1300px;top:700px;font-size:56px;white-space:nowrap">Same paycheck. <span class="hl">Very different life.</span></div>'
      +src("Illustration: $133/mo × 12 + NerdWallet median premium gap",860,420,1080)
      +char("c22a","maya","Coffee",["Smile","BigSmile"],-20,470,430)+char("c22b","dev","Hoodie",["Concerned","Tired"],1510,470,430,True))
J(f'tl.from("#mt22",{{scale:.2,y:-300,x:500,opacity:0,duration:.6,ease:"back.out(1.6)"}},{T[22]:.3f});tl.to("#mt22",{{rotation:4,duration:.08,yoyo:true,repeat:{max(3,int((RV-T[22]-.8)/.08))},ease:"none"}},{T[22]+.7:.3f});')
J(f'tl.set("#mq22",{{opacity:0}},{RV:.3f});tl.fromTo("#mv22",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:.5,ease:"elastic.out(1,0.45)"}},{RV:.3f});tl.fromTo(".burst22",{{scale:0,opacity:1}},{{scale:2.4,opacity:0,duration:.8,stagger:.05}},{RV:.3f});')
J(f'tl.from("#rr22 div",{{x:200,opacity:0,stagger:.3,duration:.4}},{T[22]+1.6:.3f});'); fade("#h22",RV+2.2)
J(f'tl.from(["#c22a","#c22b"],{{y:300,opacity:0,duration:.5,stagger:.15,ease:"back.out(1.4)"}},{T[22]:.3f});'); face("c22a","Smile","BigSmile",RV+.3); face("c22b","Concerned","Tired",RV+.3)
SFX+=[(RV-.05,"reveal"),(RV,"coins")]
# 24 glitch
scene(24, '<div class="abs glitchbg" id="gb24"></div><div class="abs glitch" id="gl24" data-t="ERROR">ERROR</div><div class="abs scorebox" id="sx24">Your score: <span id="sv24">742</span></div>')
J(f'tl.from("#gl24",{{scale:.4,opacity:0,duration:.25}},{T[24]:.3f});tl.to("#gl24",{{x:"random(-24,24)",skewX:"random(-20,20)",duration:.06,repeat:{int(d[24]/.06)-2},yoyo:true,ease:"none"}},{T[24]+.25:.3f});tl.to("#gb24",{{opacity:.5,duration:.08,repeat:{int(d[24]/.16)},yoyo:true}},{T[24]:.3f});')
pop("#sx24",T[24]+1.4)
J(f'(function(){{const v=["742","698","731","655","744","702"];const o={{v:0}};tl.to(o,{{v:5.99,duration:2.4,ease:"none",onUpdate:()=>{{document.querySelector("#sv24").textContent=v[Math.floor(o.v)];}}}},{T[24]+1.6:.3f});}})();')
SFX+= [(T[24],"buzz"),(T[24]+1.6,"buzz")]
# 25 news
scene(25, f'<div class="abs" id="np25" style="left:640px;top:150px">{NEWS.format(h="Equifax glitch sent inaccurate credit scores to lenders",dt="SPRING 2022")}</div>'+src("Source: Fox 5 New York, Nov 30, 2026; ConsumerAffairs, Dec 2, 2026",860,640,1200)
      +char("c25","maya","Paper",["Calm","Suspicious"],40,330,560))
enter("#c25",T[25]); J(f'tl.from("#np25",{{rotation:540,scale:.1,opacity:0,duration:.8,ease:"power2.out"}},{T[25]+.2:.3f});'); face("c25","Calm","Suspicious",T[25]+2.5); SFX.append((T[25]+.2,"swoosh"))
# 26 settlement
scene(26, '<div class="abs gavel" id="gv26">⚖</div><div class="abs bignum" id="n26" style="left:0;width:1920px;top:200px">$0M</div><div class="abs sub" id="sb26" style="left:0;width:1920px;top:450px">Equifax settlement · about 4 million people</div><div class="abs pill dark" id="pl26" style="left:660px;top:600px">Equifax denies wrongdoing</div>'+src("Source: Fox 5 New York, Nov 30, 2026",860))
cnt("#n26",T[26]+.2,100,"$","M",0,2.0); fade("#sb26",T[26]+1.6); pop("#pl26",T[26]+5.0); J(f'tl.from("#gv26",{{rotation:-60,opacity:0,duration:.4,ease:"back.out(2)"}},{T[26]+.2:.3f});'); SFX.append((T[26]+2.2,"thud"))
# 27 calendar
scene(27, '<div class="abs cal" id="cl27"><div class="calt">DEC</div><div class="calb">28</div></div><div class="abs sub" id="sb27" style="left:1080px;width:760px;top:250px;text-align:left">Claim deadline</div><div class="abs pill gold" id="pl27" style="left:1080px;top:380px">est. $95–$280 per claim</div><div class="abs sub small" id="sc27" style="left:1080px;width:760px;top:520px;text-align:left">Payout depends on how many people file</div>'+src("Source: Fox 5 New York, Nov 30, 2026",860))
pop("#cl27",T[27]); fade("#sb27",T[27]+.5); pop("#pl27",T[27]+4.6); fade("#sc27",T[27]+6.0); J(f'tl.to("#cl27",{{rotation:-4,duration:.12,yoyo:true,repeat:5}},{T[27]+2.0:.3f});'); SFX+= [(T[27]+.1,"ding"),(T[27]+4.6,"coin")]
# 28 don't panic
scene(28, '<div class="abs headline big" id="h28" style="left:640px;width:1240px;top:300px">Don’t panic.<br><span class="hl">Check.</span></div><div class="abs mag" id="mg28" style="left:1540px;top:560px"><div class="lens"></div><div class="handle"></div></div>'
      +char("c28","maya","Explaining",["Calm","Driven"],40,330,600))
enter("#c28",T[28]); fade("#h28",T[28]+.1); J(f'tl.from("#mg28",{{x:300,rotation:40,opacity:0,duration:.5}},{T[28]+1.0:.3f});'); face("c28","Calm","Driven",T[28]+1.2)
# 29 4 moves
scene(29, '<div class="abs headline big" id="h29" style="left:640px;width:1240px;top:320px">4 moves</div><div class="abs sub" id="sb29" style="left:640px;width:1240px;top:500px">Build a score that pays you back</div>'+"".join(f'<div class="abs tile mini" id="mt29_{k}" style="left:{820+k*230}px;top:640px">{k+1}</div>' for k in range(4))
      +char("c29","maya","PointingUp",["Driven","BigSmile"],40,330,600))
enter("#c29",T[29]); pop("#h29",T[29]+.1); fade("#sb29",T[29]+.6); J(f'tl.from("#s29 .tile",{{y:120,opacity:0,stagger:.15,duration:.4,ease:"back.out(2)"}},{T[29]+1.4:.3f});'); face("c29","Driven","BigSmile",T[29]+1.8)
# 30-33 tiles
MOVES=[("⏰","Never miss a payment","Autopay at least the minimum. 30+ days late can stay up to 7 years (Experian)."),
       ("📉","Keep balances low","Best scores: under 10% of each card’s limit (Experian)."),
       ("🗓","Keep your oldest card","Length of history is 15% of FICO (myFICO)."),
       ("🔍","Check your reports","Free weekly: AnnualCreditReport.com (FTC). Dispute errors.")]
for j in range(4):
    i=30+j
    tiles="".join(f'<div class="abs tile {"on" if k==j else ("done" if k<j else "")}" style="left:{90+k*440}px;top:{230 if k!=j else 200}px"><div class="ti">{"✓" if k<j else MOVES[k][0]}</div><div class="tn">{k+1}</div><div class="tt">{MOVES[k][1]}</div></div>' for k in range(4))
    scene(i, tiles+f'<div class="abs detail" id="dt{i}">{html.escape(MOVES[j][2])}</div>')
    J(f'tl.from("#s{i} .tile.on",{{y:60,scale:.85,duration:.45,ease:"back.out(2)"}},{T[i]:.3f});'); fade(f"#dt{i}",T[i]+.6); SFX.append((T[i],"pop"))
# 34 duo end
scene(34, '<div class="abs checklist" id="ck34">'+"".join(f'<div class="ci" id="ci34_{k}"><span>✓</span>{MOVES[k][1]}</div>' for k in range(4))+'</div><div class="abs nametag" style="left:250px;top:280px">Maya: done</div><div class="abs nametag blue" style="left:1450px;top:280px">Dev: tonight</div>'
      +char("c34a","maya","Coffee",["Smile","BigSmile"],40,330,560)+char("c34b","dev","Computer",["Calm","Driven"],1340,330,560,True))
enter("#c34a",T[34]); enter("#c34b",T[34],300); fade("#ck34",T[34]+.2)
for k in range(4): J(f'tl.from("#ci34_{k} span",{{scale:0,duration:.3,ease:"back.out(3)"}},{T[34]+.6+k*.4:.3f});'); SFX.append((T[34]+.6+k*.4,"pop"))
face("c34a","Smile","BigSmile",T[34]+2.2); face("c34b","Calm","Driven",T[34]+2.6)
# 35 CTA
scene(35, '<div class="abs prod" id="pd35"><img src="assets/debt_tracker_cover.png" width="880"/></div><div class="abs pill red big" id="pl35" style="left:1000px;top:735px">Link in the description ↓</div>'
      +char("c35","maya","PointingUp",["Smile","BigSmile"],20,330,600))
enter("#c35",T[35]); J(f'tl.from("#pd35",{{x:1200,rotation:8,duration:.7,ease:"back.out(1.3)"}},{T[35]+.3:.3f});'); pop("#pl35",T[35]+4.5,"elastic.out(1,0.5)",.8); face("c35","Smile","BigSmile",T[35]+1.0); bob("#c35",T[35]+.8,d[35]); SFX+= [(T[35]+.3,"swoosh"),(T[35]+4.5,"ding")]
# 36 logo
scene(36, '<div class="abs logo" id="lg36"><div class="ltag">$</div></div><div class="abs headline" id="h36" style="left:0;width:1920px;top:560px">Your salary is what you earn.<br><span class="hl">Your score decides what you keep.</span></div>')
pop("#lg36",T[36],"back.out(2)",.6); fade("#h36",T[36]+.4)
# 37 comments
scene(37, '<div class="abs headline" id="h37" style="left:0;width:1920px;top:120px">Should your salary count in your score?</div><div class="abs cbub" id="cb37a" style="left:420px;top:380px">💬 Yes, obviously</div><div class="abs cbub alt" id="cb37b" style="left:1020px;top:500px">💬 No way</div><div class="abs pill dark" id="pl37" style="left:700px;top:760px">Tell us in the comments</div>')
fade("#h37",T[37]); pop("#cb37a",T[37]+1.4); pop("#cb37b",T[37]+1.9); pop("#pl37",T[37]+2.8); SFX+= [(T[37]+1.4,"pop"),(T[37]+1.9,"pop")]

# transitions: soft rise + slow push-in (ep01 used side slides)
J(f'const ST={json.dumps(ST)},DU={json.dumps([round(x,3) for x in durs])},ID={json.dumps(ORDER)};for(let i=0;i<ST.length;i++){{tl.from("#s"+ID[i],{{y:70,opacity:0,duration:.28,ease:"power3.out"}},ST[i]);tl.fromTo("#s"+ID[i],{{scale:1}},{{scale:1.035,duration:DU[i],ease:"none"}},ST[i]);}}')
J(f'tl.to("#blobA",{{x:280,y:140,duration:{TOT},ease:"none"}},0);tl.to("#blobB",{{x:-240,y:-110,duration:{TOT},ease:"none"}},0);')
for k in range(1,N): SFX.append((ST[k],"whoosh"))
H0=T[1]+d[1]-.1; H1=T[22]
corner=f'<div class="clip" id="hg" data-start="{H0:.3f}" data-duration="{H1-H0:.3f}" style="position:absolute;left:1700px;top:24px;width:190px;height:100px"><div class="ctag"><div class="cfill" id="cf"></div><div class="cq">?</div></div></div>'
J(f'tl.from("#hg .ctag",{{scale:2.5,opacity:0,duration:.4,ease:"back.out(1.8)"}},{H0:.3f});tl.fromTo("#cf",{{scaleY:0}},{{scaleY:1,transformOrigin:"bottom",duration:{H1-H0:.3f},ease:"none"}},{H0:.3f});')
for sid in (4,12,18,24,29): J(f'tl.to("#hg .ctag",{{scale:1.25,duration:.18,yoyo:true,repeat:1}},{T[sid]:.3f});tl.fromTo("#hg .cq",{{rotation:-20}},{{rotation:0,duration:.5,ease:"elastic.out(1,0.4)"}},{T[sid]:.3f});'); SFX.append((T[sid]+.05,"tick"))
# captions
caps=[]
for i in range(N):
    words=S[i][0].split(); speak=durs[i]-0.35; tot=sum(len(w)+1 for w in words); acc=0
    for w in words: caps.append((ST[i]+acc/tot*speak,w)); acc+=len(w)+1
groups=[caps[j:j+5] for j in range(0,len(caps),5)]; caph=""
for gi,g in enumerate(groups):
    end=groups[gi+1][0][0] if gi+1<len(groups) else TOT
    caph+=f'<div class="cap clip" id="cg{gi}" data-start="{g[0][0]:.3f}" data-duration="{end-g[0][0]:.3f}"><div class="capbox">'+"".join(f'<span class="w" id="w{gi}_{k}">{html.escape(w)}</span>' for k,(t,w) in enumerate(g))+'</div></div>'
    J(f'tl.from("#cg{gi} .capbox",{{y:24,opacity:0,duration:.15}},{g[0][0]:.3f});')
    for k,(t,w) in enumerate(g):
        nt=g[k+1][0] if k+1<len(g) else end
        J(f'tl.to("#w{gi}_{k}",{{color:"#FFC400",duration:.06}},{t:.3f});tl.to("#w{gi}_{k}",{{color:"#FFFFFF",duration:.06}},{max(t+.1,nt-.02):.3f});')
here=os.path.dirname(os.path.abspath(__file__))
CSS=open(f"{here}/ep1.css").read()+open(f"{here}/ep2.css").read()
doc=f'''<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1920" data-height="1080">
<div class="clip" id="bg" data-start="0" data-duration="{TOT}" style="position:absolute;inset:0"><div class="blob" id="blobA" style="left:-250px;top:-250px;width:900px;height:900px;background:#b9e6cf"></div><div class="blob" id="blobB" style="left:1250px;top:520px;width:900px;height:900px;background:#ffd98a"></div><div class="brand">THE PRICE TAG</div></div>
{"".join(sc)}{corner}{caph}
<audio class="clip" id="aud" src="assets/mix.wav" data-start="0" data-duration="{TOT}"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(JS)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
open(f"{OUT}/index.html","w").write(doc); json.dump(SFX,open(f"{OUT}/sfx.json","w")); print("ok",TOT,len(SFX))

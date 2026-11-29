import json, sys, html, math
sys.path.insert(0,"/home/claude/v1"); sys.path.insert(0,"/home/claude/scripts")
from script import S
import peeps
durs=json.load(open("/home/claude/v1/durs.json")); N=len(S)
ST=[round(sum(durs[:i]),3) for i in range(N)]; TOT=round(sum(durs),3)
LIB="/home/claude/opeepsfun/open-peeps/lib"; VB=peeps.VB
CAST={"maya":dict(head="MediumBangs",skin="#C68642",top="#FFB800"),
      "shop":dict(head="Beanie",skin="#F1C27D",top="#3D7BFF"),
      "bank":dict(head="GrayShort",skin="#E0AC69",top="#2a3450",extra={"blazerColor":"#2a3450"}),
      "cash":dict(head="Hijab",skin="#8D5524",top="#2FA36B",head_opts={"hijabColor":"#7c5cff"})}
JS=[]; 
def J(s): JS.append(s)
def char(cid,who,pose,faces,x,y,w=560,flip=False):
    c=CAST[who]
    svg=peeps.effigy(pose,c["head"],faces[0],skin=c["skin"],top=c["top"],extra=c.get("extra"),head_opts=c.get("head_opts"),faces=faces)
    fl="transform:scaleX(-1);" if flip else ""
    return f'<div class="char" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px"><div style="{fl}"><svg viewBox="{VB}" width="{w}">{svg}</svg></div></div>'
def enter(sel,t,dx=-300,dy=0): J(f'tl.from("{sel}",{{x:{dx},y:{dy},opacity:0,duration:0.55,ease:"back.out(1.4)"}},{t:.3f});')
def bob(sel,t,d): J(f'tl.to("{sel} svg",{{y:-14,duration:0.55,yoyo:true,repeat:{max(1,int(d/0.55)-1)},ease:"sine.inOut"}},{t:.3f});')
def face(cid,a,b,t): J(f'tl.set("#{cid} .f_{a}",{{opacity:0}},{t:.3f});tl.set("#{cid} .f_{b}",{{opacity:1}},{t:.3f});')
def tilt(cid,t,deg=-5): J(f'tl.to("#{cid} .head",{{rotation:{deg},svgOrigin:"650 820",duration:0.35,yoyo:true,repeat:1,ease:"sine.inOut"}},{t:.3f});')
def pop(sel,t,ease="back.out(2)",d=0.5): J(f'tl.from("{sel}",{{scale:0,opacity:0,duration:{d},ease:"{ease}"}},{t:.3f});')
def fade(sel,t,y=30): J(f'tl.from("{sel}",{{y:{y},opacity:0,duration:0.45,ease:"power2.out"}},{t:.3f});')
def coin(i,x,y,s=1): return f'<div class="coin" id="{i}" style="left:{x}px;top:{y}px;transform:scale({s})">$</div>'
def cnt(sel,t,v,pre="$",post="",dec=0,d=1.6): J(f'(function(){{const o={{v:0}};tl.to(o,{{v:{v},duration:{d},ease:"power2.out",onUpdate:()=>{{document.querySelector("{sel}").textContent="{pre}"+o.v.toFixed({dec})+"{post}";}}}},{t:.3f});}})();')
SFX=[]  # (time, kind)
CUP='''<svg viewBox="0 0 300 300" width="300" height="300"><g stroke="#8a93a8" stroke-width="10" fill="none" stroke-linecap="round"><path class="st" d="M110 70 q-20 -25 0 -50"/><path class="st" d="M150 70 q-20 -25 0 -50"/><path class="st" d="M190 70 q-20 -25 0 -50"/></g><path d="M60 90 h180 l-20 170 q-3 20 -23 20 h-94 q-20 0 -23 -20z" fill="#fff" stroke="#141A2A" stroke-width="8"/><rect x="74" y="140" width="152" height="56" fill="#FFB800"/><path d="M238 120 q55 5 40 55 q-10 30 -48 30" stroke="#141A2A" stroke-width="14" fill="none"/></svg>'''
CARD=lambda col="#3D7BFF",w=340: f'<svg viewBox="0 0 340 214" width="{w}"><rect rx="22" width="340" height="214" fill="{col}" stroke="#141A2A" stroke-width="6"/><rect x="3" y="40" width="334" height="40" fill="#141A2A" opacity=".85"/><rect x="30" y="110" width="56" height="42" rx="8" fill="#FFB800"/><text x="30" y="190" font-size="24" fill="#fff" font-weight="700">•••• 4821</text></svg>'
TERM='<svg viewBox="0 0 220 300" width="220"><rect x="10" y="10" rx="26" width="200" height="280" fill="#2a3450" stroke="#141A2A" stroke-width="6"/><rect x="35" y="40" width="150" height="80" rx="10" fill="#9ff0c4"/><text x="110" y="92" font-size="34" font-weight="900" text-anchor="middle" fill="#141A2A">$5.00</text><g fill="#45507a">'+"".join(f'<rect x="{40+(k%3)*50}" y="{145+(k//3)*42}" width="38" height="30" rx="7"/>' for k in range(9))+'</g></svg>'
BANK='<svg viewBox="0 0 400 360" width="400"><polygon points="200,20 380,110 20,110" fill="#FFB800" stroke="#141A2A" stroke-width="6"/><rect x="40" y="110" width="320" height="24" fill="#e0a000"/>'+"".join(f'<rect x="{62+k*70}" y="140" width="36" height="160" fill="#fff" stroke="#141A2A" stroke-width="5"/>' for k in range(5))+'<rect x="20" y="300" width="360" height="40" fill="#fff" stroke="#141A2A" stroke-width="6"/><text x="200" y="88" text-anchor="middle" font-size="38" font-weight="900" fill="#141A2A">BANK</text></svg>'
SHOP='<svg viewBox="0 0 420 380" width="420"><rect x="30" y="120" width="360" height="240" fill="#fff" stroke="#141A2A" stroke-width="6"/>'+"".join(f'<path d="M{30+k*60} 70 h60 v50 q-30 30 -60 0z" fill="{"#E5484D" if k%2==0 else "#fff"}" stroke="#141A2A" stroke-width="5"/>' for k in range(6))+'<rect x="60" y="180" width="130" height="180" fill="#3D7BFF" stroke="#141A2A" stroke-width="5"/><rect x="220" y="180" width="140" height="100" fill="#9ff0c4" stroke="#141A2A" stroke-width="5"/><text x="210" y="52" text-anchor="middle" font-size="46" font-weight="900" fill="#141A2A">SHOP</text></svg>'
sc=[]
def scene(i,inner): sc.append(f'<div class="scene clip" id="s{i}" data-start="{ST[i]:.3f}" data-duration="{durs[i]:.3f}">{inner}</div>')
d=durs; T=ST
# 0
scene(0, char("c0","maya","Coffee",["Smile","BigSmile"],120,300,600)+f'<div class="abs tag" id="tag0" style="left:820px;top:300px">$5.00</div><div class="abs" id="term0" style="left:1300px;top:380px">{TERM}</div><div class="abs" id="card0" style="left:1560px;top:700px">{CARD()}</div><div class="ring" id="r0" style="left:1410px;top:470px"></div>')
enter("#c0",T[0]); bob("#c0",T[0]+.5,d[0]); pop("#tag0",T[0]+.3,"elastic.out(1,0.5)",.8); fade("#term0",T[0]+.3,200)
J(f'tl.to("#card0",{{x:-160,y:-260,rotation:-12,duration:0.5,ease:"power2.inOut"}},{T[0]+.9:.3f});tl.fromTo("#r0",{{scale:.2,opacity:1}},{{scale:2.6,opacity:0,duration:.6}},{T[0]+1.4:.3f});'); face("c0","Smile","BigSmile",T[0]+1.4); SFX.append((T[0]+1.4,"ding"))
# 1
scene(1, char("c1","maya","Paper",["Calm","SmileTeeth"],140,300,600)+'<div class="abs receipt" id="rc1" style="left:900px;top:200px"><div class="rt">STATEMENT</div><div class="rl"></div><div class="rl s"></div><div class="rrow"><span>Paid in full</span><span>$5.00</span></div><div class="rrow big"><span>Interest</span><span id="z1">$0</span></div></div><div class="abs stamp" id="stp1" style="left:1300px;top:560px">PAID ✓</div>')
enter("#c1",T[1],-200); bob("#c1",T[1]+.5,d[1]); fade("#rc1",T[1]+.1,300); J(f'tl.from("#stp1",{{scale:3.5,opacity:0,rotation:-30,duration:.3,ease:"power4.in"}},{T[1]+1.4:.3f});'); face("c1","Calm","SmileTeeth",T[1]+1.7); SFX.append((T[1]+1.7,"thud"))
# 2
scene(2, f'<div class="abs headline" id="h2" style="left:0;width:1920px;top:90px">But the card company still got paid</div><div class="abs" id="cup2" style="left:240px;top:500px">{CUP}</div><div class="abs" id="bank2" style="left:880px;top:380px">{BANK}</div>'+char("c2","bank","BlazerBlackTee",["Calm","Cheeky"],1300,330,560)+coin("k1",480,560,.7)+coin("k2",480,560,.7)+coin("k3",480,560,.7))
fade("#h2",T[2]); pop("#bank2",T[2]+.1); enter("#c2",T[2]+.2,300); bob("#c2",T[2]+.7,d[2])
for k in range(3): J(f'tl.fromTo("#k{k+1}",{{x:0,y:0,opacity:1}},{{keyframes:[{{x:260,y:-200,duration:.4,ease:"power1.out"}},{{x:560,y:-40,duration:.4,ease:"power1.in"}},{{opacity:0,duration:.05}}]}},{T[2]+.6+k*.4:.3f});'); SFX.append((T[2]+1.4+k*.4,"coin"))
face("c2","Calm","Cheeky",T[2]+1.5)
# 3
stacks="".join(f'<div class="stack" id="sk{k}" style="left:{760+k*100}px;height:{60+k*40}px"></div>' for k in range(10))
scene(3, f'<div class="abs bignum" id="n3" style="left:0;width:1920px;top:110px">$0B</div><div class="abs sub" id="sb3" style="left:0;width:1920px;top:340px">credit card swipe fees paid by US businesses in 2025</div>{stacks}'+char("c3","maya","Coffee",["Calm","Awe"],80,420,520))
J(f'tl.from(".stack",{{scaleY:0,transformOrigin:"bottom",duration:.6,stagger:.12,ease:"back.out(1.4)"}},{T[3]+.2:.3f});'); cnt("#n3",T[3]+.2,158,"$","B",0,2.4); fade("#sb3",T[3]+.9); enter("#c3",T[3],-300); face("c3","Calm","Awe",T[3]+1.8); bob("#c3",T[3]+.6,d[3])
# 4
scene(4, f'<svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="tr4" d="M640 860 C 900 640, 1100 940, 1350 700 S 1700 420, 1780 330" stroke="#FFB800" stroke-width="12" stroke-dasharray="4 28" stroke-linecap="round" fill="none"/></svg>{coin("k4",600,820,1.2)}<div class="abs headline" id="h4" style="left:600px;width:1300px;top:160px">Who really pays?</div><div class="abs mag" id="mg4" style="left:1520px;top:180px"><div class="lens"></div><div class="handle"></div></div>'+char("c4","maya","Explaining",["Suspicious","Driven"],60,320,620))
enter("#c4",T[4]); bob("#c4",T[4]+.5,d[4]); pop("#h4",T[4]+.1); J(f'tl.to("#k4",{{keyframes:[{{x:300,y:-200,duration:.7}},{{x:720,y:-140,duration:.7}},{{x:1140,y:-480,duration:.7}}],ease:"sine.inOut"}},{T[4]+.4:.3f});tl.from("#mg4",{{x:200,rotation:30,opacity:0,duration:.6}},{T[4]+.5:.3f});'); face("c4","Suspicious","Driven",T[4]+1.6)
# 5
scene(5, f'<div class="abs" id="shop5" style="left:760px;top:330px">{SHOP}</div><div class="abs tag" id="tag5" style="left:1260px;top:240px">$5.00</div><div class="abs slice" id="sl5" style="left:1500px;top:420px">−12¢</div>'+char("c5","shop","Explaining",["Calm","Concerned"],80,330,620))
enter("#c5",T[5]); bob("#c5",T[5]+.5,d[5]); pop("#shop5",T[5]+.1); pop("#tag5",T[5]+.6); J(f'tl.from("#sl5",{{x:-300,opacity:0,duration:.45,ease:"power3.out"}},{T[5]+1.6:.3f});'); face("c5","Calm","Concerned",T[5]+1.8); SFX.append((T[5]+1.6,"swoosh"))
# 6
scene(6, '<svg class="abs" style="left:760px;top:170px" width="600" height="600" viewBox="0 0 600 600"><circle cx="300" cy="300" r="220" stroke="#e5ddcc" stroke-width="90" fill="none"/><circle id="arc6" cx="300" cy="300" r="220" stroke="#E5484D" stroke-width="90" fill="none" stroke-dasharray="0 1383" transform="rotate(-90 300 300)"/></svg><div class="abs bignum" id="p6" style="left:460px;width:1200px;top:390px;font-size:110px">1.5% – 3.5%</div><div class="abs sub" id="sb6" style="left:460px;width:1200px;top:790px">taken from every card sale</div>'+char("c6","shop","Explaining",["Concerned","Tired"],40,420,480))
J(f'tl.to("#arc6",{{attr:{{"stroke-dasharray":"48 1383"}},duration:1.1,ease:"power2.out"}},{T[6]+.2:.3f});tl.to("#arc6",{{attr:{{"stroke-dasharray":"110 1383"}},duration:.9,yoyo:true,repeat:1}},{T[6]+1.4:.3f});'); pop("#p6",T[6]+.3); fade("#sb6",T[6]+.9); enter("#c6",T[6]); face("c6","Concerned","Tired",T[6]+1.5); bob("#c6",T[6]+.5,d[6])
# 7
nodes="".join(f'<div class="node" id="nd7{k}" style="left:{x}px;background:{c};color:{tc}">{lab}</div>' for k,(x,lab,c,tc) in enumerate([(180,"Shop","#fff","#141A2A"),(780,"Card network<br><small>Visa · Mastercard</small>","#fff","#141A2A"),(1380,"Your bank","#FFB800","#141A2A")]))
scene(7, nodes+coin("kb7",340,330,1.6)+coin("ks7",340,330,.8)+'<div class="abs sub" id="sb7" style="left:0;width:1920px;top:760px">Most of the fee goes to the bank that issued your card</div>')
J(f'tl.from(".node",{{y:120,opacity:0,duration:.5,stagger:.18,ease:"back.out(1.6)"}},{T[7]:.3f});tl.to("#kb7",{{keyframes:[{{x:600,y:-60,duration:.7}},{{x:1180,y:0,duration:.7}}],ease:"sine.inOut"}},{T[7]+.8:.3f});tl.to("#ks7",{{x:600,y:40,duration:.8}},{T[7]+.9:.3f});tl.to("#nd72",{{scale:1.08,duration:.25,yoyo:true,repeat:3}},{T[7]+2.2:.3f});'); fade("#sb7",T[7]+1.6); SFX+= [(T[7]+2.2,"coin")]
# 8
scene(8, '<div class="abs card2" id="pa8" style="left:560px;top:300px"><div class="lab">You pay</div><div class="val">$5.00</div></div><div class="abs arrow" id="ar8" style="left:930px;top:400px">→</div><div class="abs card2 hl" id="pb8" style="left:1080px;top:300px"><div class="lab">Shop keeps</div><div class="val">$4.88</div></div>'+char("c8a","maya","Coffee",["Smile","Calm"],40,460,440)+char("c8b","shop","Explaining",["Concerned","Tired"],1480,460,440,True))
enter("#c8a",T[8]); enter("#c8b",T[8],300); pop("#pa8",T[8]+.2); pop("#ar8",T[8]+.6); pop("#pb8",T[8]+.9); face("c8b","Concerned","Tired",T[8]+1.3)
# 9
rain="".join(coin(f"rn9_{k}",120+k*150,-300,.8) for k in range(12))
scene(9, rain+'<div class="abs bignum" id="n9" style="left:0;width:1920px;top:330px">12¢</div><div class="abs sub" id="sb9" style="left:0;width:1920px;top:580px">× every card swipe in America</div>')
pop("#n9",T[9]); fade("#sb9",T[9]+1.6)
for k in range(12): J(f'tl.to("#rn9_{k}",{{y:1300,rotation:{(k%3-1)*180},duration:1.4,ease:"power1.in"}},{T[9]+1.5+(k%6)*0.18+(k//6)*0.5:.3f});')
SFX.append((T[9]+1.6,"coins"))
# 10
scene(10, f'<div class="abs" id="pc10" style="left:820px;top:300px">{CARD("#141A2A",520)}</div><div class="abs pill red" id="pl10" style="left:900px;top:680px">Highest fees for shops</div>'+"".join(f'<div class="spark" id="sp10_{k}" style="left:{820+k*130}px;top:{260+(k%2)*400}px">✦</div>' for k in range(5))+char("c10","shop","Explaining",["Serious","Angry"],60,330,600))
pop("#pc10",T[10],"back.out(1.7)",.6); J(f'tl.from(".spark",{{scale:0,rotation:-90,duration:.5,stagger:.1}},{T[10]+.4:.3f});'); pop("#pl10",T[10]+1.6); enter("#c10",T[10]); face("c10","Serious","Angry",T[10]+1.8); bob("#c10",T[10]+.5,d[10])
# 11
scene(11, f'<div class="abs" id="pc11" style="left:860px;top:380px">{CARD("#141A2A",420)}</div>'+"".join(f'<div class="pts" id="pt11_{k}" style="left:{900+k*120}px;top:420px">+{(k+1)*100} pts</div>' for k in range(4))+char("c11","maya","Coffee",["Calm","Cheeky"],80,330,600))
enter("#c11",T[11]); pop("#pc11",T[11]+.1)
for k in range(4): J(f'tl.fromTo("#pt11_{k}",{{y:0,opacity:0}},{{y:-260,opacity:1,duration:.9,ease:"power2.out"}},{T[11]+.5+k*.35:.3f});')
face("c11","Calm","Cheeky",T[11]+1.4)
# 12
scene(12, '<div class="abs tag" id="tg12" style="left:760px;top:200px">$5.00</div><div class="abs sub" id="sb12" style="left:0;width:1920px;top:400px">Same price for every customer</div>'+char("c12a","maya","Coffee",["Calm","Calm"],300,470,460)+char("c12b","cash","Paper",["Calm","Calm"],760,470,460)+char("c12c","bank","BlazerBlackTee",["Calm","Calm"],1220,470,460))
pop("#tg12",T[12]); fade("#sb12",T[12]+.3); J(f'tl.from(["#c12a","#c12b","#c12c"],{{y:300,opacity:0,duration:.5,stagger:.15,ease:"back.out(1.4)"}},{T[12]+.2:.3f});')
# 13
scene(13, '<div class="abs tag" id="tg13" style="left:900px;top:330px"><span id="pr13">$5.00</span></div><div class="abs uparrow" id="ua13" style="left:1500px;top:280px">▲</div><div class="abs sub" id="sb13" style="left:700px;width:1200px;top:600px">Prices rise to cover card fees</div>'+char("c13","shop","Explaining",["Serious","Cheeky"],80,330,600))
enter("#c13",T[13]); pop("#tg13",T[13]+.2); cnt("#pr13",T[13]+1.0,5.15,"$","",2,1.0); J(f'tl.from("#ua13",{{y:80,opacity:0,duration:.4,repeat:2,yoyo:true}},{T[13]+1.0:.3f});'); fade("#sb13",T[13]+1.4); face("c13","Serious","Cheeky",T[13]+1.6)
# 14
scene(14, '<div class="abs bubble" id="bb14a" style="left:220px;top:150px">Pays cash: <b>no points</b></div><div class="abs bubble good" id="bb14b" style="left:1120px;top:150px">Rewards card: <b>+ points</b></div>'+char("c14a","cash","Paper",["Calm","Concerned"],200,330,600)+char("c14b","maya","Coffee",["Calm","BigSmile"],1120,330,600,True))
enter("#c14a",T[14]); enter("#c14b",T[14],300); pop("#bb14a",T[14]+.8); pop("#bb14b",T[14]+2.2); face("c14a","Calm","Concerned",T[14]+1.4); face("c14b","Calm","BigSmile",T[14]+2.4); bob("#c14a",T[14]+.5,d[14]); bob("#c14b",T[14]+.5,d[14])
# 15
scene(15, '<div class="abs bignum" id="n15" style="left:0;width:1920px;top:120px">$0B a year</div><div class="abs node2" id="na15" style="left:300px;top:520px">Cash &amp; debit users</div><div class="abs node2 hl" id="nb15" style="left:1160px;top:520px">Credit card users</div><div class="abs flowarrow" id="fa15" style="left:780px;top:560px"></div>'+coin("k15a",700,560,.8)+coin("k15b",700,560,.8)+coin("k15c",700,560,.8)+'<div class="abs src" id="src15" style="left:0;width:1920px;top:820px">Estimate by Harvard researchers</div>')
cnt("#n15",T[15]+.1,30,"$","B a year",0,1.6); pop("#na15",T[15]+.3); pop("#nb15",T[15]+.6); fade("#src15",T[15]+1)
for k in range(3): J(f'tl.fromTo("#k15{"abc"[k]}",{{x:0,opacity:0}},{{keyframes:[{{opacity:1,duration:.1}},{{x:420,duration:.8,ease:"power1.inOut"}},{{opacity:0,duration:.1}}]}},{T[15]+1.6+k*.6:.3f});')
# 16
scene(16, '<div class="abs stamp red" id="st16" style="left:980px;top:230px">HIDDEN TAX?</div><div class="abs plane" id="pl16" style="left:-200px;top:640px">✈</div>'+char("c16","cash","Paper",["Concerned","Angry"],100,330,600))
enter("#c16",T[16]); J(f'tl.from("#st16",{{scale:3,opacity:0,rotation:-25,duration:.3,ease:"power4.in"}},{T[16]+.8:.3f});tl.to("#pl16",{{x:2300,y:-300,duration:2.6,ease:"power1.inOut"}},{T[16]+2.6:.3f});'); face("c16","Concerned","Angry",T[16]+1.0); SFX.append((T[16]+1.1,"thud")); bob("#c16",T[16]+.5,d[16])
# 17
burst="".join(coin(f"bu17_{k}",900,520,.9) for k in range(10))
scene(17, burst+'<div class="abs headline big" id="h17" style="left:0;width:1920px;top:300px">Interest</div><div class="abs sub" id="sb17" style="left:0;width:1920px;top:470px">the real jackpot</div>')
pop("#h17",T[17]+.6,"back.out(2.5)",.6); fade("#sb17",T[17]+1.2)
for k in range(10):
    a=k/10*2*math.pi; J(f'tl.fromTo("#bu17_{k}",{{x:0,y:0,opacity:0}},{{x:{int(math.cos(a)*700)},y:{int(math.sin(a)*380)},opacity:1,rotation:360,duration:1.0,ease:"power3.out"}},{T[17]+1.3:.3f});')
SFX.append((T[17]+1.3,"coins"))
# 18
scene(18, '<div class="abs bignum red" id="n18" style="left:500px;width:1300px;top:200px">0%</div><div class="abs sub" id="sb18" style="left:500px;width:1300px;top:460px">average rate on cards that charge interest (Aug 2026)</div>'+char("c18","maya","Computer",["Calm","ConcernedFear"],60,360,560))
cnt("#n18",T[18]+.2,22,"","%",0,1.8); fade("#sb18",T[18]+.8); enter("#c18",T[18]); face("c18","Calm","ConcernedFear",T[18]+1.8); tilt("c18",T[18]+2.0,6)
# 19
stacks2="".join(f'<div class="stack" id="sq{k}" style="left:{360+k*110}px;height:{80+k*45}px"></div>' for k in range(12))
scene(19, f'<div class="abs bignum" id="n19" style="left:0;width:1920px;top:110px">$0T</div><div class="abs sub" id="sb19" style="left:0;width:1920px;top:340px">US credit card debt at the start of 2026</div>{stacks2}')
J(f'tl.from("#s19 .stack",{{scaleY:0,transformOrigin:"bottom",duration:.6,stagger:.08,ease:"back.out(1.4)"}},{T[19]+.2:.3f});'); cnt("#n19",T[19]+.2,1.23,"$","T",2,2.2); fade("#sb19",T[19]+.8)
# 20 line chart
bal=3000; r=.22/12; pts=[]; pi=0; m=0
while bal>0 and m<360:
    i_=bal*r; pay=max(bal*.01+i_,40); pay=min(pay,bal+i_); pi+=i_; bal=bal+i_-pay; m+=1; pts.append((m,bal,pi))
x0,x1,y0,y1=700,1820,880,300; mx=len(pts); my=max(3000,pts[-1][2])
P=lambda mm,v:(x0+(x1-x0)*mm/mx, y0-(y0-y1)*v/my)
pb="M"+" L".join(f"{P(q[0],q[1])[0]:.1f},{P(q[0],q[1])[1]:.1f}" for q in [(0,3000,0)]+pts)
pr="M"+" L".join(f"{P(q[0],q[2])[0]:.1f},{P(q[0],q[2])[1]:.1f}" for q in [(0,3000,0)]+pts)
scene(20, f'<div class="abs sub" style="left:700px;width:1120px;top:170px;text-align:left">$3,000 balance, minimum payments only</div><svg class="abs" style="left:0;top:0" width="1920" height="1080"><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#141A2A" stroke-width="4"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1-20}" stroke="#141A2A" stroke-width="4"/><path id="lb20" d="{pb}" stroke="#3D7BFF" stroke-width="10" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><path id="lr20" d="{pr}" stroke="#E5484D" stroke-width="10" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg><div class="abs lbl red" id="lt20" style="left:730px;top:250px">Interest paid: <span id="ip20">$0</span></div><div class="abs lbl blue" style="left:730px;top:320px">Balance: $3,000 → $0</div><div class="abs yrs" id="yr20" style="left:1560px;top:900px">{mx//12} yrs {mx%12} mo</div><div class="abs foot" style="left:700px;top:950px">Assumes 22% APR; minimum = 1% of balance + interest, at least $40</div>'+char("c20","maya","Computer",["Tired","ConcernedFear"],20,380,560))
J(f'tl.to(["#lb20","#lr20"],{{attr:{{"stroke-dashoffset":0}},duration:{d[20]-1.2:.2f},ease:"none"}},{T[20]+.3:.3f});'); cnt("#ip20",T[20]+.3,round(pts[-1][2]),"$","",0,d[20]-1.2); fade("#yr20",T[20]+d[20]-1.2); enter("#c20",T[20]); face("c20","Tired","ConcernedFear",T[20]+d[20]*.6)
# 21
scene(21, '<div class="abs loop" id="lp21" style="left:1050px;top:250px">↻</div><div class="abs headline" id="h21" style="left:600px;width:1300px;top:730px">Their best customer never finishes paying</div>'+char("c21","maya","Computer",["Hectic","Tired"],80,330,600))
enter("#c21",T[21]); J(f'tl.to("#lp21",{{rotation:720,duration:{d[21]:.2f},ease:"none"}},{T[21]:.3f});'); fade("#h21",T[21]+.4); face("c21","Hectic","Tired",T[21]+1.4)
# 22
scene(22, '<div class="abs cal" id="cl22"><div class="calt">SEPT</div><div class="calb">2026</div></div><div class="abs rate" id="rt22">Fed rate <span class="upr">▲</span></div><div class="abs sub" id="sb22" style="left:0;width:1920px;top:780px">First Federal Reserve rate hike since 2023</div>')
pop("#cl22",T[22]); pop("#rt22",T[22]+1.2); J(f'tl.from("#rt22 .upr",{{y:60,opacity:0,duration:.4,repeat:3,yoyo:true}},{T[22]+1.6:.3f});'); fade("#sb22",T[22]+2.0); SFX.append((T[22]+1.2,"swoosh"))
# 23
nodes23="".join(f'<div class="node" id="nd23{k}" style="left:{x}px;background:{c};color:#141A2A">{lab}</div>' for k,(x,lab,c) in enumerate([(180,"Fed raises rates","#fff"),(780,"Prime rate","#fff"),(1380,"Your card's APR","#E5484D")]))
scene(23, nodes23+'<div class="abs sub" id="sb23" style="left:0;width:1920px;top:760px">Passed on within a billing cycle or two</div>')
J(f'tl.from("#s23 .node",{{y:120,opacity:0,duration:.5,stagger:.35,ease:"back.out(1.6)"}},{T[23]:.3f});'); fade("#sb23",T[23]+1.4)
# 24
scene(24, f'<div class="abs" id="pc24" style="left:820px;top:240px">{CARD("#141A2A",480)}</div><div class="abs tag" id="tg24" style="left:900px;top:600px">$895 / year</div>'+char("c24","maya","Coffee",["Calm","Awe"],80,330,600))
enter("#c24",T[24]); pop("#pc24",T[24]+.3); pop("#tg24",T[24]+2.2,"elastic.out(1,0.5)",.8); face("c24","Calm","Awe",T[24]+2.4); SFX.append((T[24]+2.2,"ding"))
# 25
fees=["Annual fee","Late fee","Cash advance fee","Foreign transaction fee"]
scene(25, "".join(f'<div class="feerow" id="fr25_{k}" style="top:{220+k*150}px"><span class="bang">!</span>{f}</div>' for k,f in enumerate(fees)))
for k in range(4): J(f'tl.from("#fr25_{k}",{{x:-500,opacity:0,duration:.45,ease:"back.out(1.5)"}},{T[25]+k*.6:.3f});'); SFX.append((T[25]+k*.6,"pop"))
# 26
small="".join(coin(f"sm26_{k}",200+(k%8)*200,180+(k//8)*600,.5) for k in range(16))
scene(26, small+'<div class="abs coinbig" id="cb26">$</div><div class="abs headline" id="h26" style="left:0;width:1920px;top:800px">Small fees. Billions in total.</div>')
for k in range(16):
    cx,cy=200+(k%8)*200,180+(k//8)*600
    J(f'tl.to("#sm26_{k}",{{x:{915-cx},y:{455-cy},opacity:0,duration:.9,ease:"power2.in"}},{T[26]+.3+k*.05:.3f});')
pop("#cb26",T[26]+1.4,"back.out(2.5)",.6); fade("#h26",T[26]+.2); SFX.append((T[26]+1.4,"coins"))
# 27
scene(27, '<div class="abs headline big" id="h27" style="left:600px;width:1300px;top:330px">How to win</div><div class="abs sub" id="sb27" style="left:600px;width:1300px;top:500px">4 rules for using credit cards</div>'+char("c27","maya","Explaining",["Driven","BigSmile"],80,300,620))
enter("#c27",T[27]); pop("#h27",T[27]+.2); fade("#sb27",T[27]+.5); face("c27","Driven","BigSmile",T[27]+1.2)
rules=["Pay the full balance","Turn on autopay","Only pay a fee if rewards beat it","Kill debt before chasing points"]
for j in range(4):
    i=28+j
    rows="".join(f'<div class="rule {"on" if k==j else ("done" if k<j else "")}" style="top:{200+k*160}px"><span class="num">{"✓" if k<j else k+1}</span>{rules[k]}</div>' for k in range(4))
    scene(i, rows+char(f"c{i}","maya","Explaining",["Driven","Smile"] if j%2==0 else ["Smile","Driven"],20,380,500))
    J(f'tl.from("#s{i} .rule.on",{{scale:.9,duration:.4,ease:"back.out(2)"}},{T[i]:.3f});'); bob(f"#c{i}",T[i],d[i]); SFX.append((T[i],"pop"))
# 32
scene(32, '<div class="abs toggle" id="tgl32"><div class="knob" id="kn32"></div></div><div class="abs sub" id="sb32" style="left:700px;width:1200px;top:640px">Autopay: full statement balance</div>'+char("c32","maya","Computer",["Calm","BigSmile"],60,360,560))
enter("#c32",T[32]); pop("#tgl32",T[32]+.3); J(f'tl.to("#kn32",{{x:200,duration:.35,ease:"power2.inOut"}},{T[32]+1.6:.3f});tl.to("#tgl32",{{backgroundColor:"#2FA36B",duration:.35}},{T[32]+1.6:.3f});'); fade("#sb32",T[32]+1.9); face("c32","Calm","BigSmile",T[32]+1.9); SFX.append((T[32]+1.6,"ding"))
# 33
scene(33, '<div class="abs logo" id="lg33"><div class="ltag">$</div></div><div class="abs headline big" id="h33" style="left:0;width:1920px;top:560px">The Price Tag</div><div class="abs sub" id="sb33" style="left:0;width:1920px;top:720px">The money behind everyday things</div>')
pop("#lg33",T[33],"back.out(2)",.6); fade("#h33",T[33]+.4); fade("#sb33",T[33]+.8)
# 34
scene(34, '<svg class="abs" style="left:610px;top:150px" width="700" height="420" viewBox="0 0 700 420"><path d="M70 380 A280 280 0 0 1 630 380" stroke="#e5ddcc" stroke-width="60" fill="none"/><path d="M70 380 A280 280 0 0 1 630 380" stroke="url(#gg)" stroke-width="60" fill="none"/><defs><linearGradient id="gg"><stop offset="0" stop-color="#E5484D"/><stop offset=".5" stop-color="#FFB800"/><stop offset="1" stop-color="#2FA36B"/></linearGradient></defs><g id="nd34" style="transform-origin:350px 380px"><line x1="350" y1="380" x2="350" y2="140" stroke="#141A2A" stroke-width="14" stroke-linecap="round"/><circle cx="350" cy="380" r="24" fill="#141A2A"/></g></svg><div class="abs sub" id="sb34" style="left:0;width:1920px;top:620px">Next: why your credit score matters more than your salary</div><div class="abs subbtn" id="sbb34">SUBSCRIBE</div>')
J(f'tl.fromTo("#nd34",{{rotation:-80}},{{rotation:60,duration:2.0,ease:"elastic.out(1,0.4)"}},{T[34]+.2:.3f});'); fade("#sb34",T[34]+.5); pop("#sbb34",T[34]+1.5)
# scene transitions
J(f'const ST={json.dumps(ST)},DU={json.dumps([round(x,3) for x in durs])};for(let i=0;i<ST.length;i++){{tl.from("#s"+i,{{x:160,opacity:0,duration:.3,ease:"power3.out"}},ST[i]);tl.fromTo("#s"+i,{{scale:1}},{{scale:1.04,duration:DU[i],ease:"none"}},ST[i]);}}')
J(f'tl.to(".st",{{y:-14,opacity:.2,duration:.9,stagger:.2,repeat:{int(TOT/1.8)},yoyo:true,ease:"sine.inOut"}},0);')
J(f'tl.to("#blobA",{{x:300,y:120,duration:{TOT},ease:"none"}},0);tl.to("#blobB",{{x:-260,y:-90,duration:{TOT},ease:"none"}},0);')
for k in range(1,N): SFX.append((ST[k],"whoosh"))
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
CSS=open("/home/claude/scripts/ep1.css").read()
doc=f'''<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1920" data-height="1080">
<div class="clip" id="bg" data-start="0" data-duration="{TOT}" style="position:absolute;inset:0"><div class="blob" id="blobA" style="left:-250px;top:-250px;width:900px;height:900px;background:#ffd98a"></div><div class="blob" id="blobB" style="left:1250px;top:520px;width:900px;height:900px;background:#bcd3ff"></div><div class="brand">THE PRICE TAG</div></div>
{"".join(sc)}{caph}
<audio class="clip" id="aud" src="assets/mix.wav" data-start="0" data-duration="{TOT}"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(JS)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
out=sys.argv[1]; open(f"{out}/index.html","w").write(doc); json.dump(SFX,open(f"{out}/sfx.json","w")); print("ok",TOT,len(SFX))

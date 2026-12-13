# Episode 3 score: original synthesized mood music + the brand SFX set (printer, ding, tear, thud) + sonic logo.
# usage: python3 score_ep3.py <project_dir>   (reads voice.wav, sfx.json, timing.json; writes assets/mix.wav)
import numpy as np, soundfile as sf, json, sys, os
P=sys.argv[1]; sr=24000; rng=np.random.default_rng(11)
tm=json.load(open(f"{P}/timing.json")); ST=tm["ST"]; END=tm["END"]; TOT=tm["TOT"]; RV=tm["RV"]
N=int(TOT*sr)+sr
def note(m): return 440*2**((m-69)/12)
def add(buf,t,sig):
    s=int(t*sr); e=min(len(buf),s+len(sig))
    if 0<=s<len(buf): buf[s:e]+=sig[:e-s]
def env(n,a=.01,r=.1):
    e=np.ones(n); A=min(n//2,int(a*sr)); R=min(n//2,int(r*sr))
    if A: e[:A]=np.linspace(0,1,A)
    if R: e[-R:]*=np.linspace(1,0,R)
    return e
def pluck(f,dur,amp): n=int(dur*sr); t=np.arange(n)/sr; return amp*np.exp(-t*5)*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))
def pad(f,dur,amp): n=int(dur*sr); t=np.arange(n)/sr; return amp*env(n,.5,.5)*(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.004*t)+.25*np.sin(2*np.pi*2*f*t))
def kick(a=.5): n=int(.25*sr); t=np.arange(n)/sr; return a*np.sin(2*np.pi*(45+90*np.exp(-t*35))*t)*np.exp(-t*14)
def hat(a=.05): n=int(.05*sr); return a*rng.standard_normal(n)*np.exp(-np.arange(n)/250)
# ---- brand SFX set ----
def printer(L):
    n=int(L*sr); s=np.zeros(n); step=int(sr/38)
    for i in range(0,max(1,n-400),step):
        b=rng.standard_normal(380); b=np.diff(np.concatenate([[0],b]))*np.exp(-np.arange(380)/60); s[i:i+380]+=b*(.6+.4*rng.random())
    t=np.arange(n)/sr; return (s+.08*np.sin(2*np.pi*120*t)*(np.sin(2*np.pi*19*t)>0))*.3
def ding(): n=int(1.3*sr); t=np.arange(n)/sr; return (np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2093*t)+.25*np.sin(2*np.pi*3136*t))*np.exp(-t*3.2)*.26
def thud(): n=int(.45*sr); t=np.arange(n)/sr; f=110*np.exp(-t*9)+45; return (np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)+.35*rng.standard_normal(n)*np.exp(-t*60))*.6
def tear(): n=int(.35*sr); s=np.diff(np.concatenate([[0],rng.standard_normal(n)])); return s*np.abs(np.sin(np.pi*np.arange(n)/n))*(.6+.4*(rng.random(n)>.7))*.15
def pop(): n=int(.14*sr); t=np.arange(n)/sr; f=380+1400*t/.14; return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*22)*.22
def tick(): n=int(.06*sr); t=np.arange(n)/sr; return .2*np.sin(2*np.pi*2600*t)*np.exp(-t*80)
def buzz(): n=int(.45*sr); t=np.arange(n)/sr; return .07*np.sign(np.sin(2*np.pi*110*t))*np.exp(-t*4)
def swoosh(): n=int(.45*sr); x=np.convolve(rng.standard_normal(n),np.ones(12)/12,"same"); return .1*x*np.sin(np.linspace(0,np.pi,n))**2
def reveal(): n=int(.6*sr); t=np.arange(n)/sr; return .1*np.sin(2*np.pi*np.cumsum(300+1200*(t/.6)**2)/sr)*np.linspace(.2,1,n)
def register(): return np.concatenate([thud()[:int(.08*sr)]*.5,np.zeros(int(.02*sr))])
K={"ding":ding,"thud":thud,"tear":tear,"pop":pop,"tick":tick,"buzz":buzz,"swoosh":swoosh,"reveal":reveal}
# sonic logo: same file every episode (create once if missing)
LOGO=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets","sonic_logo.wav")
if not os.path.exists(LOGO):
    os.makedirs(os.path.dirname(LOGO),exist_ok=True); lg=np.zeros(int(2.0*sr)); add(lg,0,printer(1.0)); add(lg,1.0,register()); add(lg,1.02,ding()[:int(.98*sr)])
    sf.write(LOGO,lg.astype(np.float32),sr)
logo,lsr=sf.read(LOGO); assert lsr==sr
sfx=np.zeros(N)
add(sfx,0.0,logo); add(sfx,END,logo)
for t,k in json.load(open(f"{P}/sfx.json")):
    add(sfx,t,printer(float(k.split(":")[1])) if k.startswith("printer") else K[k]())
# ---- mood music by section (beat index ranges) ----
mus=np.zeros(N)
SEC=[(0,4,"news"),(4,8,"curious"),(8,15,"receipt"),(15,18,"tension"),(18,24,"curious"),(24,28,"bright"),(28,30,"build"),(30,33,"bright")]
for b0,b1,mood in SEC:
    t0=ST[b0] if b0>0 else 1.7; t1=ST[b1] if b1<len(ST) else END
    if mood=="news":
        n=int((t1-t0)*sr); t=np.arange(n)/sr
        add(mus,t0,.05*env(n,.8,.6)*(np.sin(2*np.pi*note(38)*t)+.5*np.sin(2*np.pi*note(45)*t)))
        tt=t0; k=0
        while tt<t1: add(mus,tt,pluck(note([62,65,62,69][k%4]),.25,.05)); tt+=60/120; k+=1
    elif mood in ("curious","receipt"):
        bpm=100 if mood=="curious" else 108; beat=60/bpm; seq=[72,76,79,76,74,77,81,77] if mood=="curious" else [64,67,71,67,62,65,69,65]
        t=t0; k=0
        while t<t1:
            add(mus,t,pluck(note(seq[k%8]),.4,.07))
            if k%4==0: add(mus,t,kick(.3))
            if mood=="receipt" and k%2==1: add(mus,t,hat(.04))
            t+=beat/2; k+=1
        add(mus,t0,pad(note(48 if mood=="curious" else 52),t1-t0,.025))
    elif mood=="tension":
        n=int((t1-t0)*sr); t=np.arange(n)/sr
        add(mus,t0,.06*env(n,1.0,.8)*(np.sin(2*np.pi*note(33)*t)+.6*np.sin(2*np.pi*note(40)*t)))
        tt=t0
        while tt<t1: add(mus,tt,kick(.4)); add(mus,tt+.22,kick(.28)); tt+=1.05
    elif mood=="bright":
        bpm=112; beat=60/bpm; prog=[60,67,69,65]; t=t0; k=0
        while t<t1:
            root=prog[(k//8)%4]
            for iv in (0,4,7): add(mus,t,pluck(note(root+iv),.35,.03))
            add(mus,t,kick(.3) if k%2==0 else hat(.05)); t+=beat/2; k+=1
    elif mood=="build":
        n=int((RV-t0)*sr); t=np.arange(n)/sr
        add(mus,t0,.1*np.sin(2*np.pi*(150+500*(t/max(t[-1],1))**2)*t)*np.linspace(0,1,n))
        tt=t0; gap=.5
        while tt<RV-.2: add(mus,tt,kick(.35)); tt+=gap; gap=max(.12,gap*.9)
        add(mus,RV,pad(note(60),t1-RV,.05)); add(mus,RV,pad(note(64),t1-RV,.04))
mus/=np.abs(mus).max(); mus*=.15
voice,vsr=sf.read(f"{P}/voice.wav"); assert vsr==sr
mix=np.zeros(N); mix[:len(voice)]+=voice
ev=np.convolve(np.abs(mix),np.ones(2400)/2400,"same"); duck=1-.55*np.clip(ev/.05,0,1)
mix+=mus*duck+sfx; mix/=max(1,np.abs(mix).max()/.95)
sf.write(f"{P}/assets/mix.wav",mix[:int(TOT*sr)].astype(np.float32),sr); print("mix ok",TOT)

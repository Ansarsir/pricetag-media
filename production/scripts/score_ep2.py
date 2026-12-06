# Original mood score + SFX, synthesized (no third-party audio).
import numpy as np, soundfile as sf, json, sys
D=sys.argv[1]; OUT=sys.argv[2]; SFXF=sys.argv[3]
durs=json.load(open(f"{D}/durs.json")); sr=24000; ST=np.cumsum([0]+durs)
total=float(ST[-1]); N=int(total*sr)+sr; rng=np.random.default_rng(3)
def note(m): return 440*2**((m-69)/12)
def env(n,a=.02,r=.2):
    e=np.ones(n); A=min(n//2,int(a*sr)); R=min(n//2,int(r*sr))
    if A: e[:A]=np.linspace(0,1,A)
    if R and R<n: e[-R:]*=np.linspace(1,0,R)
    return e
mus=np.zeros(N)
def add(buf,start,sig):
    s=int(start*sr); e=min(len(buf),s+len(sig)); 
    if s<len(buf): buf[s:e]+=sig[:e-s]
def pluck(f,dur,amp):
    n=int(dur*sr); t=np.arange(n)/sr; return amp*np.exp(-t*5)*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))
def pad(f,dur,amp):
    n=int(dur*sr); t=np.arange(n)/sr; return amp*env(n,.6,.6)*(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.003*t)+.3*np.sin(2*np.pi*2*f*t))
def kick(amp=.5):
    n=int(.25*sr); t=np.arange(n)/sr; return amp*np.sin(2*np.pi*(45+90*np.exp(-t*35))*t)*np.exp(-t*14)
def hat(amp=.05):
    n=int(.05*sr); return amp*rng.standard_normal(n)*np.exp(-np.arange(n)/250)
# sections: (start_beat,end_beat,mood)
SEC=[(0,4,"curious"),(4,12,"pulse"),(12,22,"tension"),(22,27,"glitch"),(27,33,"bright"),(33,34,"pulse"),(34,37,"bright")]
for b0,b1,mood in SEC:
    t0,t1=float(ST[b0]),float(ST[b1])
    if mood=="curious":
        bpm=104; beat=60/bpm; seq=[72,76,79,76,74,77,81,77]
        k=0; t=t0
        while t<t1:
            add(mus,t,pluck(note(seq[k%8]),.5,.09)); 
            if k%2==0: add(mus,t,kick(.25))
            t+=beat/2; k+=1
        add(mus,t0,pad(note(48),t1-t0,.03))
    elif mood=="pulse":
        bpm=96; beat=60/bpm; prog=[45,41,48,43]; t=t0; k=0
        while t<t1:
            root=prog[(k//8)%4]; add(mus,t,pluck(note(root+12),.3,.07)); add(mus,t,pluck(note(root+24+(7 if k%4==2 else 0)),.25,.04))
            if k%4==0: add(mus,t,kick(.4))
            if k%2==1: add(mus,t,hat())
            t+=beat/2; k+=1
        for j,ch in enumerate([45,41,48,43]*20):
            ts=t0+j*beat*4
            if ts>=t1: break
            add(mus,ts,pad(note(ch+12),min(beat*4,t1-ts),.025))
    elif mood=="tension":
        n=int((t1-t0)*sr); t=np.arange(n)/sr
        drone=.06*env(n,1.5,1.0)*(np.sin(2*np.pi*note(33)*t)+.6*np.sin(2*np.pi*note(40)*t)+.3*np.sin(2*np.pi*note(45)*1.01*t))
        add(mus,t0,drone)
        tt=t0
        while tt<t1:  # heartbeat
            add(mus,tt,kick(.45)); add(mus,tt+.22,kick(.3)); tt+=1.05
        tt=t0
        while tt<t1:  # clock tick
            n2=int(.02*sr); add(mus,tt,.08*rng.standard_normal(n2)*np.exp(-np.arange(n2)/60)); tt+=.5
    elif mood=="glitch":
        n=int((t1-t0)*sr); t=np.arange(n)/sr
        add(mus,t0,.07*env(n,.3,1.0)*np.sign(np.sin(2*np.pi*note(38)*t))*.5+.05*env(n,.3,1.0)*np.sin(2*np.pi*note(37)*t))
        tt=t0; k=0
        while tt<t1:
            add(mus,tt,pluck(note([62,61,62,58][k%4]),.4,.06)); 
            if k%2==0: add(mus,tt,kick(.35))
            tt+=60/88; k+=1
    elif mood=="bright":
        bpm=112; beat=60/bpm; prog=[60,67,69,65]; t=t0; k=0
        while t<t1:
            root=prog[(k//8)%4]
            for iv in (0,4,7): add(mus,t,pluck(note(root+iv),.35,.035))
            if k%2==0: add(mus,t,kick(.35))
            else: add(mus,t,hat(.06))
            t+=beat/2; k+=1
# riser into 'Interest is the jackpot'
rs=float(ST[12])-1.5; n=int(1.5*sr); t=np.arange(n)/sr
add(mus,rs,.12*np.sin(2*np.pi*(200+600*(t/1.5)**2)*t)*np.linspace(0,1,n)+.05*rng.standard_normal(n)*np.linspace(0,1,n))
mus/=np.abs(mus).max(); mus*=.16
# SFX
sfx=np.zeros(N)
def sweep(dur,f0,f1,amp):
    n=int(dur*sr); t=np.arange(n)/sr; f=f0+(f1-f0)*t/dur; return amp*np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*t/dur)
def noise_whoosh(dur=.35,amp=.08):
    n=int(dur*sr); x=rng.standard_normal(n); x=np.convolve(x,np.ones(10)/10,"same"); return amp*x*np.sin(np.linspace(0,np.pi,n))**2
def ding(): 
    n=int(1.0*sr); t=np.arange(n)/sr; return .18*np.exp(-t*4)*(np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2093*t))
def coinsnd():
    n=int(.25*sr); t=np.arange(n)/sr; return .12*np.exp(-t*18)*(np.sin(2*np.pi*2637*t)+np.sin(2*np.pi*3520*t))
KIND={"whoosh":lambda:noise_whoosh(),"swoosh":lambda:noise_whoosh(.5,.12),"ding":ding,"coin":coinsnd,
      "coins":lambda:sum(np.pad(coinsnd(),(int(k*.07*sr),0))[:int(.9*sr)] if len(np.pad(coinsnd(),(int(k*.07*sr),0)))>=int(.9*sr) else np.pad(np.pad(coinsnd(),(int(k*.07*sr),0)),(0,int(.9*sr)))[:int(.9*sr)] for k in range(6)),
      "thud":lambda:kick(.6),"tick":lambda:sweep(.08,1800,2600,.07),"reveal":lambda:np.concatenate([sweep(.6,300,1500,.12),ding()]),"buzz":lambda:.09*np.sign(np.sin(2*np.pi*110*np.arange(int(.45*sr))/sr))*np.exp(-np.arange(int(.45*sr))/sr*4),"pop":lambda:sweep(.12,400,1200,.12)}
for tm,kind in json.load(open(SFXF)): add(sfx,tm,KIND[kind]())
voice,vsr=sf.read(f"{D}/audio.wav"); assert vsr==sr
if voice.ndim>1: voice=voice.mean(1)
mix=np.zeros(N); mix[:len(voice)]+=voice
ev=np.convolve(np.abs(mix),np.ones(2400)/2400,"same"); duck=1-.5*np.clip(ev/.05,0,1)
mix+=mus*duck+sfx; mix/=max(1,np.abs(mix).max()/.95)
sf.write(OUT,mix[:int(total*sr)],sr); print("ok")

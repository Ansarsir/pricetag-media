import json, numpy as np, soundfile as sf
SR=44100; FPS=30; DUR=16.6
vo=json.load(open("vo.json")); vsr=vo["sr"]; d=vo["durs"]
VO_AT=[2.3, 6.25, 10.05, 14.35]
# ---------- audio ----------
N=int(SR*DUR); mix=np.zeros(N); voice=np.zeros(N)
def place(buf, sig, t, g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); buf[i:j]+=g*sig[:j-i]
def resamp(a, sr):
    x=np.linspace(0,len(a)-1,int(len(a)*SR/sr)); return np.interp(x,np.arange(len(a)),a)
for k,t in enumerate(VO_AT):
    a,_=sf.read(f"assets/vo{k}.wav"); a=a if a.ndim==1 else a.mean(1)
    place(voice, resamp(a,vsr), t)
rng=np.random.default_rng(7)
def env(n, a=0.002, r=0.05):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def printer(len_s):
    n=int(len_s*SR); s=np.zeros(n); step=int(SR/38)
    for i in range(0,n-800,step):
        b=rng.standard_normal(700); b=np.diff(np.concatenate([[0],b]))*env(700,0.0005,0.004)
        s[i:i+700]+=b*(0.6+0.4*rng.random())
    hum=0.08*np.sin(2*np.pi*120*np.arange(n)/SR)*(0.5+0.5*np.sign(np.sin(2*np.pi*19*np.arange(n)/SR)))
    return (s+hum)*0.35
def ding():
    n=int(1.4*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*1568*t)+0.5*np.sin(2*np.pi*2093*t)+0.25*np.sin(2*np.pi*3136*t))*np.exp(-t*3.2)*0.32
def thud():
    n=int(0.5*SR); t=np.arange(n)/SR; f=110*np.exp(-t*9)+45
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)+0.4*rng.standard_normal(n)*np.exp(-t*60))*0.7
def tear():
    n=int(0.4*SR); s=rng.standard_normal(n); s=np.diff(np.concatenate([[0],s]))
    am=np.abs(np.sin(np.pi*np.arange(n)/n))*(0.6+0.4*(rng.random(n)>0.7)); return s*am*0.18
def pop():
    n=int(0.18*SR); t=np.arange(n)/SR; f=380+1400*t/0.18
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*22)*0.35
def click():
    n=int(0.03*SR); return rng.standard_normal(n)*env(n,0.0003,0.004)*0.5
for t,s in [(0.1,printer(1.15)),(1.32,ding()),(1.62,tear()),(1.95,pop()),
            (6.0,printer(1.3)),(9.9,click()),(10.05,click()),(10.75,thud()),(12.1,click()),(12.25,click()),
            (14.05,tear()),(15.55,ding())]:
    place(mix,s,t)
# music bed: soft plucks, 96 bpm, I-V-vi-IV in C, ducked under voice
bpm=96; beat=60/bpm; chords=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
music=np.zeros(N)
def pluck(m, dur):
    n=int(dur*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12)
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*4)*0.12
b=0; t=1.9
while t<DUR-0.6:
    ch=chords[(b//4)%4]; place(music, pluck(ch[b%3]+12,1.0), t); 
    if b%4==0: place(music, pluck(ch[0]-12,1.6)*1.4, t)
    b+=1; t+=beat/2*1.0 if False else beat/2
win=int(0.08*SR); ve=np.convolve(np.abs(voice),np.ones(win)/win,'same')
duck=1-0.6*np.clip(ve/ (ve.max()*0.25),0,1)
fade=np.clip((np.arange(N)/SR-1.9)/0.8,0,1)*np.clip((DUR-np.arange(N)/SR)/0.6,0,1)
out=voice*0.9+mix+music*duck*fade*0.9
out=out/max(1e-9,np.abs(out).max())*0.89
sf.write("assets/mix.wav", out.astype(np.float32), SR)
# ---------- lip sync ----------
fr=int(DUR*FPS); hop=SR//FPS; mouth=[]
for i in range(fr):
    seg=voice[i*hop:(i+1)*hop]; mouth.append(float(np.sqrt(np.mean(seg**2))) if len(seg) else 0)
m=np.array(mouth); m=m/ (np.percentile(m[m>0],95) if (m>0).any() else 1); m=np.clip(m,0,1)
m=np.convolve(m,[0.25,0.5,0.25],'same')
mouth=[round(float(x),3) for x in m]
json.dump(mouth, open("mouth.json","w"))
print("audio ok", len(mouth))

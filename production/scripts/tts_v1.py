import sys, json, soundfile as sf, numpy as np
sys.path.insert(0, sys.argv[3])
from script import S
from kokoro_onnx import Kokoro
k = Kokoro(sys.argv[1], sys.argv[2]); out=sys.argv[3]
durs=[]
for i,(txt,_) in enumerate(S):
    a, sr = k.create(txt, voice="af_heart", speed=1.0, lang="en-us")
    pad = np.zeros(int(sr*0.35), dtype=a.dtype)
    a = np.concatenate([a, pad])
    sf.write(f"{out}/a{i:02d}.wav", a, sr); durs.append(len(a)/sr)
json.dump(durs, open(f"{out}/durs.json","w"))
print(len(durs), round(sum(durs),1), "sec")

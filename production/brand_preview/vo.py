import soundfile as sf, numpy as np, json
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
lines = ["Everything has a price tag. Today, we find the real one.",
         "Three thousand dollars on a credit card. You pay just the minimum.",
         "The real price? Sixteen hundred and seventy-nine dollars. Extra.",
         "Check the receipt."]
out=[]
for i,t in enumerate(lines):
    a, sr = k.create(t, voice="af_heart", speed=1.05, lang="en-us")
    sf.write(f"assets/vo{i}.wav", a, sr); out.append(len(a)/sr)
json.dump({"sr":sr,"durs":out}, open("vo.json","w")); print(out)

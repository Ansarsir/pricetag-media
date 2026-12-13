# Brand version (Anton + receipt mono, tag yellow). README rule 11 for Shorts: "?" mystery tag for the first 3 s, reveal of a real, sourced number in the last 3 s.
# usage: python3 short_hook.py in.mp4 out.mp4 "BIG NUMBER" "small caption line"
import sys, subprocess, json, os, tempfile, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
IN, OUT, NUM, CAP = sys.argv[1:5]
F = "/usr/share/fonts/truetype/google-fonts/ofl/"
tmp = tempfile.mkdtemp()
def tag(text, sub, path, fill=(255,196,0)):
    W, H = 760, 230
    im = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    pts = [(0,H/2),(70,0),(W-1,0),(W-1,H-1),(70,H-1)]
    d.polygon([(x+10,y+10) for x,y in pts], fill=(20,26,42,255))
    d.polygon([(x,min(y,H-12)) for x,y in pts], fill=fill+(255,), outline=(20,26,42,255), width=8)
    d.ellipse([52,H/2-20,92,H/2+20], fill=(20,26,42,255))
    big = ImageFont.truetype(F+"anton/Anton-Regular.ttf", 120 if len(text) < 9 else 96)
    d.text(((W+90)/2, 95 if sub else H/2-6), text, font=big, fill=(20,26,42), anchor="mm")
    if sub:
        d.text(((W+90)/2, 178), sub, font=ImageFont.truetype(F+"anonymouspro/AnonymousPro-Bold.ttf", 34), fill=(20,26,42), anchor="mm")
    im.save(path)
tag("?", "wait for it", f"{tmp}/q.png")
tag(NUM, CAP, f"{tmp}/r.png")
D = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",IN]).decode())
sr = 48000; t = np.arange(int(1.0*sr))/sr
ding = .25*np.exp(-t*4)*(np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2093*t))
sf.write(f"{tmp}/ding.wav", np.stack([ding,ding],1), sr)
R = D-3
fc = (f"[1:v]scale=700:-1[q];[2:v]scale=700:-1,format=rgba[r];"
      f"[0:v][q]overlay=(W-w)/2:1300:enable='between(t,0,3)'[v1];"
      f"[v1][r]overlay=(W-w)/2:1300:enable='gte(t,{R:.2f})'[v];"
      f"[3:a]adelay={int(R*1000)}|{int(R*1000)}[dg];[0:a][dg]amix=inputs=2:duration=first:normalize=0[a]")
subprocess.check_call(["ffmpeg","-loglevel","error","-y","-i",IN,"-i",f"{tmp}/q.png","-i",f"{tmp}/r.png","-i",f"{tmp}/ding.wav",
    "-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",
    "-c:a","aac","-b:a","160k","-movflags","+faststart",OUT])
print("ok", OUT, round(D,2))

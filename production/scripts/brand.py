from PIL import Image, ImageDraw, ImageFont
import math
F="/usr/share/fonts/opentype/inter/"
BG=(18,24,38); ACC=(255,196,0); WHITE=(245,245,240); MUTED=(160,170,190)
def tag(d, cx, cy, s, fill, hole_bg):
    # price tag rotated -20deg: polygon body with pointed left end
    w,h=s*1.6,s*0.9
    pts=[(-w/2,0),(-w/2+h/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2+h/2,h/2)]
    a=math.radians(-20)
    r=lambda p:(cx+p[0]*math.cos(a)-p[1]*math.sin(a), cy+p[0]*math.sin(a)+p[1]*math.cos(a))
    d.polygon([r(p) for p in pts], fill=fill)
    hx,hy=r((-w/2+h*0.55,0)); rr=s*0.09
    d.ellipse([hx-rr,hy-rr,hx+rr,hy+rr], fill=hole_bg)
    return r
# Logo 800x800
S=800; im=Image.new("RGB",(S,S),BG); d=ImageDraw.Draw(im)
r=tag(d,S/2-10,S/2-40,330,ACC,BG)
f=ImageFont.truetype(F+"Inter-Black.otf" if __import__('os').path.exists(F+"Inter-Black.otf") else F+"Inter-Bold.otf",190)
tx,ty=r((60,0))
d.text((tx,ty),"$",font=f,fill=BG,anchor="mm")
im.save("/mnt/user-data/outputs/price_tag_logo.png")
# Banner 2560x1440, safe area 1546x423 centered
W,H=2560,1440; b=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(b)
# subtle grid
#for x in range(0,W,80): d.line([(x,0),(x,H)],fill=(24,31,48),width=1)
#for y in range(0,H,80): d.line([(0,y),(W,y)],fill=(24,31,48),width=1)
r=tag(d,W/2-520,H/2+5,140,ACC,BG)
tx,ty=r((28,0)); d.text((tx,ty),"$",font=ImageFont.truetype(F+"Inter-Bold.otf",90),fill=BG,anchor="mm")
d.text((W/2-360,H/2-35),"The Price Tag",font=ImageFont.truetype(F+"Inter-Bold.otf",120),fill=WHITE,anchor="lm")
d.text((W/2-356,H/2+70),"The money behind everyday things",font=ImageFont.truetype(F+"Inter-Medium.otf",44),fill=MUTED,anchor="lm")
b.save("/mnt/user-data/outputs/price_tag_banner.png")

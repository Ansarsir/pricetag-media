# Episode 2 thumbnail: python3 thumb_ep2.py out.html ; then screenshot 1280x720
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import peeps
maya=peeps.effigy("Explaining","MediumBangs","Awe",skin="#C68642",top="#FFB800",faces=["Awe"])
html=f'''<html><head><style>
body{{margin:0;width:1280px;height:720px;background:#F4EFE6;font-family:Inter,"Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative}}
.glow{{position:absolute;left:-150px;top:-150px;width:700px;height:700px;border-radius:50%;background:#b9e6cf;filter:blur(90px)}}
.maya{{position:absolute;left:-40px;top:110px;width:620px}}
.t1{{position:absolute;right:40px;top:60px;width:720px;font-weight:900;font-size:110px;line-height:.98;color:#141A2A;letter-spacing:-3px;text-align:right}}
.t1 span{{background:#FFC400;padding:0 14px}}
.g{{position:absolute;right:330px;bottom:40px}}
.stk{{position:absolute;right:50px;bottom:80px;background:#E5484D;color:#fff;font-weight:900;font-size:84px;padding:8px 30px;border:8px solid #141A2A;border-radius:22px;transform:rotate(-6deg);box-shadow:10px 10px 0 #141A2A}}
</style></head><body><div class="glow"></div>
<div class="t1">SAME SALARY.<br><span>$7,952</span><br>MORE?</div>
<div class="g"><svg viewBox="0 0 700 420" width="330"><path d="M70 380 A280 280 0 0 1 630 380" stroke="#141A2A" stroke-width="80" fill="none"/><path d="M70 380 A280 280 0 0 1 630 380" stroke="url(#q)" stroke-width="62" fill="none"/><defs><linearGradient id="q"><stop offset="0" stop-color="#E5484D"/><stop offset=".5" stop-color="#FFB800"/><stop offset="1" stop-color="#2FA36B"/></linearGradient></defs><g transform="rotate(-55 350 380)"><line x1="350" y1="380" x2="350" y2="150" stroke="#141A2A" stroke-width="18" stroke-linecap="round"/><circle cx="350" cy="380" r="30" fill="#141A2A"/></g></svg></div>
<div class="stk">SCORE</div>
<div class="maya"><svg viewBox="{peeps.VB}" width="620">{maya}</svg></div></body></html>'''
open(sys.argv[1],"w").write(html)

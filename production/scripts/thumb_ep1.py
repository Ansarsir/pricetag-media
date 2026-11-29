import sys; sys.path.insert(0,"/home/claude/scripts")
import peeps
maya=peeps.effigy("Coffee","MediumBangs","Awe",skin="#C68642",top="#FFB800",faces=["ConcernedFear"])
html=f'''<html><head><style>
body{{margin:0;width:1280px;height:720px;background:#F4EFE6;font-family:Inter,"Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative}}
.glow{{position:absolute;left:-150px;top:-150px;width:700px;height:700px;border-radius:50%;background:#ffd98a;filter:blur(90px)}}
.maya{{position:absolute;left:-30px;top:120px;width:640px}}
.t1{{position:absolute;right:40px;top:70px;width:690px;font-weight:900;font-size:104px;line-height:.98;color:#141A2A;letter-spacing:-3px;text-align:right}}
.t1 span{{background:#FFB800;padding:0 14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.stk{{position:absolute;right:60px;bottom:70px;background:#E5484D;color:#fff;font-weight:900;font-size:92px;padding:10px 34px;border:8px solid #141A2A;border-radius:22px;transform:rotate(-6deg);box-shadow:10px 10px 0 #141A2A}}
.card{{position:absolute;left:520px;bottom:60px;width:300px;height:190px;border-radius:22px;background:#141A2A;border:6px solid #141A2A;transform:rotate(-14deg)}}
.card i{{position:absolute;left:28px;top:70px;width:56px;height:42px;border-radius:8px;background:#FFB800}}
</style></head><body><div class="glow"></div>
<div class="t1">PAID IN FULL?<br><span>THEY STILL</span><br><span>GOT PAID</span></div>
<div class="card"><i></i></div>
<div class="maya"><svg viewBox="{peeps.VB}" width="640">{maya}</svg></div>
<div class="stk">$158B</div></body></html>'''
open("/home/claude/thumb/ep1.html","w").write(html)

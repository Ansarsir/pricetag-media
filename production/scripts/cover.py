import sys; sys.path.insert(0,"/home/claude/scripts")
import peeps
maya=peeps.effigy("Computer","MediumBangs","BigSmile",skin="#C68642",top="#FFB800",extra={"computerColor":"#3D7BFF"})
html=f'''<html><head><style>
body{{margin:0;width:1280px;height:720px;background:#F4EFE6;font-family:Inter,"Helvetica Neue",Arial,sans-serif;overflow:hidden;position:relative}}
.glow{{position:absolute;right:-150px;top:-150px;width:700px;height:700px;border-radius:50%;background:#ffd98a;filter:blur(90px)}}
.maya{{position:absolute;left:-20px;top:150px;width:600px}}
.t{{position:absolute;right:50px;top:80px;width:680px;text-align:right;color:#141A2A}}
.k{{font-size:34px;font-weight:800;color:#E5484D;letter-spacing:2px}}
.h{{font-size:92px;font-weight:900;line-height:.98;letter-spacing:-3px;margin-top:10px}}
.h span{{background:#FFC400;padding:0 12px}}
.s{{font-size:32px;font-weight:600;margin-top:24px;color:#3b4258}}
.pill{{position:absolute;right:50px;bottom:60px;background:#141A2A;color:#fff;font-size:30px;font-weight:800;padding:14px 28px;border-radius:40px}}
</style></head><body><div class="glow"></div>
<div class="t"><div class="k">SPREADSHEET TEMPLATE</div><div class="h">Credit Card<br><span>Debt Payoff</span><br>Tracker</div>
<div class="s">See how long until you are debt-free, which card to pay first, and how much interest you save.</div></div>
<div class="pill">Excel + Google Sheets</div>
<div class="maya"><svg viewBox="{peeps.VB}" width="600">{maya}</svg></div></body></html>'''
open("/home/claude/product/cover.html","w").write(html)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.comments import Comment
F="Arial"; NAVY="141A2A"; YEL="FFC400"; CREAM="F4EFE6"
def f(b=False,s=11,c="000000"): return Font(name=F,bold=b,size=s,color=c)
inp=PatternFill("solid",fgColor="FFF4CC"); hdr=PatternFill("solid",fgColor=NAVY); cream=PatternFill("solid",fgColor=CREAM)
thin=Side(style="thin",color="D9D2C3"); box=Border(left=thin,right=thin,top=thin,bottom=thin)
wb=Workbook()
# Start Here
s=wb.active; s.title="Start Here"; s.sheet_view.showGridLines=False
s.column_dimensions["A"].width=3; s.column_dimensions["B"].width=95
rows=[("Credit Card Debt Payoff Tracker",f(True,20,NAVY)),("by The Price Tag · youtube.com/@thepricetagmoney",f(False,11,"6B6455")),("",None),
("How to use it",f(True,13,NAVY)),
("1. Go to the 'My Cards' tab. Replace the example row with your own cards (up to 10).",f()),
("2. Fill in only the light-yellow cells: card name, balance, APR (interest rate) and minimum payment.",f()),
("3. Enter how much EXTRA money you can put toward debt each month, on top of your minimums.",f()),
("4. Choose a method: Avalanche (highest interest first, saves the most money) or Snowball (smallest balance first, quick wins).",f()),
("5. Pay the 'Suggested payment' on each card. Check the 'Dashboard' tab to see your debt-free date and interest saved.",f()),
("",None),("Good to know",f(True,13,NAVY)),
("• Your APR is on your monthly statement or in your card's app, often listed as 'Purchase APR'.",f()),
("• The extra money goes to one priority card at a time. When that card is paid off, move its whole payment to the next card on the list.",f()),
("• Payoff months and interest are estimates that assume fixed payments, a fixed APR and no new spending on the card.",f()),
("• Cards marked 'Never' have a payment too small to beat the interest. Raise that payment first.",f()),
("",None),("For education only, not financial advice.",f(False,10,"6B6455"))]
for i,(t,ft) in enumerate(rows,start=2):
    c=s.cell(row=i,column=2,value=t); 
    if ft: c.font=ft
    c.alignment=Alignment(wrap_text=True,vertical="top")
# My Cards
m=wb.create_sheet("My Cards"); m.sheet_view.showGridLines=False
m["A1"]="My Cards"; m["A1"].font=f(True,16,NAVY)
m["A3"]="Extra money for debt each month ($)"; m["A3"].font=f(True)
m["D3"]=150; m["D3"].fill=inp; m["D3"].font=f(True,11,"0000FF"); m["D3"].number_format='$#,##0'; m["D3"].border=box
m["D3"].comment=Comment("Example value. Enter how much extra, beyond all minimum payments, you can pay each month.","The Price Tag")
m["A4"]="Payoff method"; m["A4"].font=f(True)
m["D4"]="Avalanche"; m["D4"].fill=inp; m["D4"].font=f(True,11,"0000FF"); m["D4"].border=box
dv=DataValidation(type="list",formula1='"Avalanche,Snowball"',allow_blank=False); m.add_data_validation(dv); dv.add("D4")
m["F3"]="Light-yellow cells are yours to fill in. Everything else calculates itself."; m["F3"].font=f(False,10,"6B6455")
H=["Card name","Balance ($)","APR (%)","Minimum payment ($)","Avalanche order","Snowball order","Priority (your method)","Suggested payment ($)","Months to pay off (minimum only)","Interest (minimum only, $)","Months to pay off (suggested)","Interest (suggested, $)","Interest saved ($)"]
for j,h in enumerate(H,1):
    c=m.cell(row=6,column=j,value=h); c.font=f(True,10,"FFFFFF"); c.fill=hdr; c.alignment=Alignment(wrap_text=True,horizontal="center",vertical="center"); c.border=box
m.row_dimensions[6].height=46
widths=[22,13,10,14,11,11,12,14,15,15,15,15,14]
for j,w in enumerate(widths,1): m.column_dimensions[chr(64+j)].width=w
first,last=7,16
for r in range(first,last+1):
    for j in range(1,5):
        c=m.cell(row=r,column=j); c.fill=inp; c.border=box; c.font=f(False,11,"0000FF")
    m[f"B{r}"].number_format='$#,##0.00'; m[f"C{r}"].number_format='0.00%'; m[f"D{r}"].number_format='$#,##0.00'
    rng=f"$B${first}:$B${last}"; apr=f"$C${first}:$C${last}"
    m[f"E{r}"]=f'=IF(OR(B{r}="",B{r}<=0),"",COUNTIFS({apr},">"&C{r},{rng},">0")+COUNTIFS($C${first}:C{r},C{r},$B${first}:B{r},">0"))'
    m[f"F{r}"]=f'=IF(OR(B{r}="",B{r}<=0),"",COUNTIFS({rng},"<"&B{r},{rng},">0")+COUNTIFS($B${first}:B{r},B{r}))'
    m[f"G{r}"]=f'=IF(E{r}="","",IF($D$4="Snowball",F{r},E{r}))'
    m[f"H{r}"]=f'=IF(G{r}="","",D{r}+IF(G{r}=1,$D$3,0))'
    m[f"I{r}"]=f'=IF(G{r}="","",IFERROR(ROUNDUP(NPER(C{r}/12,-D{r},B{r}),0),"Never"))'
    m[f"J{r}"]=f'=IF(OR(G{r}="",I{r}="Never"),"",NPER(C{r}/12,-D{r},B{r})*D{r}-B{r})'
    m[f"K{r}"]=f'=IF(G{r}="","",IFERROR(ROUNDUP(NPER(C{r}/12,-H{r},B{r}),0),"Never"))'
    m[f"L{r}"]=f'=IF(OR(G{r}="",K{r}="Never"),"",NPER(C{r}/12,-H{r},B{r})*H{r}-B{r})'
    m[f"M{r}"]=f'=IF(OR(J{r}="",L{r}=""),"",J{r}-L{r})'
    for col in "EFGHIJKLM":
        c=m[f"{col}{r}"]; c.border=box; c.font=f(); c.alignment=Alignment(horizontal="center")
    for col in "HJLM": m[f"{col}{r}"].number_format='$#,##0'
# example row
m["A7"]="Example Card (replace me)"; m["B7"]=3000; m["C7"]=0.22; m["D7"]=90
m["A7"].comment=Comment("Example row showing the format. Replace with your own card, or clear it.","The Price Tag")
m["A18"]="Note: interest figures are estimates (fixed payments, fixed APR, no new spending). The extra money goes to your Priority 1 card; when it is paid off, move its payment to Priority 2."
m["A18"].font=f(False,9,"6B6455")
m.freeze_panes="A7"
# Dashboard
d=wb.create_sheet("Dashboard"); d.sheet_view.showGridLines=False
d.column_dimensions["A"].width=3; d.column_dimensions["B"].width=40; d.column_dimensions["C"].width=20
d["B2"]="Your Debt Dashboard"; d["B2"].font=f(True,18,NAVY)
R="'My Cards'!"
items=[("Total credit card debt",f"=SUM({R}B7:B16)",'$#,##0'),
("Average APR (weighted by balance)",f"=IFERROR(SUMPRODUCT({R}B7:B16,{R}C7:C16)/SUM({R}B7:B16),0)",'0.0%'),
("Total monthly payment (suggested)",f"=SUM({R}H7:H16)",'$#,##0'),
("Your priority card",f'=IFERROR(INDEX({R}A7:A16,MATCH(1,{R}G7:G16,0)),"Add a card")',"@"),
("Cards that will never be paid off at the minimum",f'=COUNTIF({R}I7:I16,"Never")',"0"),
("Total interest, minimum payments only",f"=SUM({R}J7:J16)",'$#,##0'),
("Total interest, suggested payments",f"=SUM({R}L7:L16)",'$#,##0'),
("Interest you save",f"=C9-C10",'$#,##0'),
("Longest payoff on the suggested plan (months)",f'=IFERROR(MAX({R}K7:K16),0)',"0")]
for i,(lab,fm,nf) in enumerate(items,start=4):
    d[f"B{i}"]=lab; d[f"B{i}"].font=f(); d[f"B{i}"].fill=cream; d[f"B{i}"].border=box
    d[f"C{i}"]=fm; d[f"C{i}"].number_format=nf; d[f"C{i}"].font=f(True,12,NAVY); d[f"C{i}"].fill=cream; d[f"C{i}"].border=box; d[f"C{i}"].alignment=Alignment(horizontal="right")
d["C11"].fill=PatternFill("solid",fgColor=YEL)
d["B14"]="Longest payoff counts each card on its own. Rolling paid-off payments into the next card gets you out sooner."; d["B14"].font=f(False,9,"6B6455")
ch=BarChart(); ch.type="bar"; ch.title="Balance by card"; ch.style=10
ch.add_data(Reference(m,min_col=2,min_row=6,max_row=16),titles_from_data=True)
ch.set_categories(Reference(m,min_col=1,min_row=7,max_row=16))
ch.legend=None; ch.roundedCorners=False; ch.title.overlay=False
ch.x_axis.delete=False; ch.y_axis.delete=False; ch.y_axis.numFmt='$#,##0'
ch.height=8; ch.width=16
d.add_chart(ch,"E3")
wb.move_sheet("Dashboard",offset=-1)
wb.save("/home/claude/product/Credit_Card_Debt_Payoff_Tracker.xlsx"); print("saved")

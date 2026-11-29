# Convert Open Peeps .tsx part files (CC0) into plain SVG markup by text processing only (no code execution).
import re, sys, os
LIB="/home/claude/opeepsfun/open-peeps/lib"
EFF=open(f"{LIB}/Effigy.tsx").read()
def offsets(fn):
    m=re.search(r"const "+fn+r" = .*?\n};",EFF,re.S); body=m.group(0) if m else ""
    return {t:(float(x),float(y)) for t,x,y in re.findall(r'type === "(\w+)"\)\s*{\s*return <g transform=.translate\(([-\d.]+) ([-\d.]+)\)',body)}
HAIR_OFF=offsets("createHair"); HEAD_OFF=offsets("createHead")
ATTR={"fillRule":"fill-rule","clipRule":"clip-rule","strokeWidth":"stroke-width","strokeLinecap":"stroke-linecap","strokeLinejoin":"stroke-linejoin","strokeMiterlimit":"stroke-miterlimit","fillOpacity":"fill-opacity","strokeOpacity":"stroke-opacity","clipPath":"clip-path"}
def part(path, opts):
    s=open(path).read()
    sig=re.search(r"=\s*\(\{([^}]*)\}\)\s*=>",s)
    vals={k:v for k,v in re.findall(r'(\w+)\s*=\s*"([^"]*)"',sig.group(1))} if sig else {}
    vals.update(opts)
    m=re.search(r"<>(.*)</>",s,re.S); jsx=m.group(1) if m else ""
    jsx=re.sub(r"\{(\w+)\}",lambda mm:'"'+vals.get(mm.group(1),"#000")+'"',jsx)
    for a,b in ATTR.items(): jsx=re.sub(r"\b"+a+"=",b+"=",jsx)
    if "{" in jsx: raise ValueError("unsupported jsx in "+path)
    return jsx
def effigy(body,head,face,skin="#D08B5B",top="#FFCF77",hair="#1f1f1f",extra=None,face_id="face",head_opts=None,faces=None):
    bo={"skinColor":skin,"topColor":top,"outlineColor":"#000"}; 
    if extra: bo.update(extra)
    hx,hy=HAIR_OFF.get(head,(0,0)); gx,gy=HEAD_OFF.get(body,(0,0))
    return (f"<g id='Bust'><g transform='translate(147,639)'>{part(f'{LIB}/body/effigy/{body}.tsx',bo)}</g>"
            f"<g transform='translate({gx},{gy})'><g class='head'>"
            f"<g transform='translate({342+hx},{190+hy})'>{part(f'{LIB}/head/{head}.tsx',dict({'hairColor':hair,'skinColor':skin,'outlineColor':'#000'},**(head_opts or {})))}</g>"
            + "".join(f"<g class='face f_{fn}' transform='translate(531,366)' style='opacity:{1 if k==0 else 0}'>{part(f'{LIB}/face/{fn}.tsx',{'outlineColor':'#000'})}</g>" for k,fn in enumerate(faces or [face]))
            + "</g></g></g>")
VB="184.2 210.8 940.3 1130.6"
if __name__=="__main__":
    out=sys.argv[2]
    chars=[("Coffee","ShortOne","Smile","#C68642","#FFCF77"),("Explaining","LongHair","Concerned","#F1C27D","#9DDADB"),("PointingUp","Hijab","Awe","#8D5524","#BA98DE")]
    divs="".join(f"<svg viewBox='{VB}' width='560'>{effigy(*c)}</svg>" for c in chars)
    open(out,"w").write(f"<html><body style='margin:0;background:#0E131F;width:1920px;height:1080px;display:flex;align-items:flex-end;justify-content:space-around'>{divs}</body></html>")
    print("ok")

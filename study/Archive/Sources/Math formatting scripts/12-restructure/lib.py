import re,sys
sys.path.insert(0,'/root/s')
from conv12 import parse,mk_rpr,esc
E=914400
nid=[500]
def emu(v): return str(int(round(v*E)))
def nextid(): nid[0]+=1; return nid[0]
def fill(c):
    if c is None: return ''
    if c.startswith('#'): return '<a:solidFill><a:srgbClr val="%s"/></a:solidFill>'%c[1:]
    return '<a:solidFill><a:schemeClr val="%s"/></a:solidFill>'%c
def runs(markup,sz,color='tx1',bold=False,italic=False,font=None):
    b=' b="1"' if bold else ''
    it=' i="1"' if italic else ''
    lat='<a:latin typeface="%s"/>'%font if font else ''
    base='<a:rPr lang="en-US" sz="%d"%s%s dirty="0">%s%s</a:rPr>'%(sz,b,it,fill(color),lat)
    out=''
    for t,st,bs,m in parse(markup):
        out+='<a:r>%s<a:t>%s</a:t></a:r>'%(mk_rpr(base,st,bs,m) if (m or st) else base,esc(t))
    return out
def para(markup,sz=1500,color='tx1',bold=False,italic=False,algn='l',after=600,font=None,bullet=False):
    bu='<a:buNone/>' if not bullet else '<a:buFont typeface="Arial"/><a:buChar char="•"/>'
    ind=' indent="0" marL="0"' if not bullet else ' indent="-228600" marL="228600"'
    return ('<a:p><a:pPr algn="%s"%s><a:spcAft><a:spcPts val="%d"/></a:spcAft>%s</a:pPr>%s<a:endParaRPr lang="en-US" sz="%d"/></a:p>'
            %(algn,ind,after,bu,runs(markup,sz,color,bold,italic,font),sz))
def textbox(x,y,w,h,paras_xml,anchor='t',wrap='square',name='Text'):
    return ('<p:sp><p:nvSpPr><p:cNvPr id="%d" name="%s"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
     '<p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
     '<p:txBody><a:bodyPr wrap="%s" lIns="0" tIns="0" rIns="0" bIns="0" anchor="%s"><a:noAutofit/></a:bodyPr><a:lstStyle/>%s</p:txBody></p:sp>')%(nextid(),name,emu(x),emu(y),emu(w),emu(h),wrap,anchor,''.join(paras_xml))
def rect(x,y,w,h,color,line=None,lw=0,name='panel',prst='rect'):
    ln='<a:ln w="%d">%s</a:ln>'%(lw,fill(line)) if line else '<a:ln><a:noFill/></a:ln>'
    return ('<p:sp><p:nvSpPr><p:cNvPr id="%d" name="%s"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
     '<p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm><a:prstGeom prst="%s"><a:avLst/></a:prstGeom>%s%s</p:spPr></p:sp>')%(nextid(),name,emu(x),emu(y),emu(w),emu(h),prst,fill(color),ln)
def mtext(x,y,w,h,lines,sz=2000,algn='ctr',anchor='ctr'):
    ps=''.join('<a:p><a:pPr algn="%s" indent="0" marL="0"><a:lnSpc><a:spcPct val="100000"/></a:lnSpc><a:buNone/></a:pPr>%s</a:p>'%(algn,runs(p if '$' in p else '$'+p+'$',sz)) for p in lines)
    return ('<p:sp><p:nvSpPr><p:cNvPr id="%d" name="math"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
     '<p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
     '<p:txBody><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="%s"><a:noAutofit/></a:bodyPr><a:lstStyle/>%s</p:txBody></p:sp>')%(nextid(),emu(x),emu(y),emu(w),emu(h),anchor,ps)
def bracket(x,y,w,h,kind):
    return ('<p:sp><p:nvSpPr><p:cNvPr id="%d" name="matrix %s"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
     '<p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="%s"/></a:xfrm><a:prstGeom prst="%s"><a:avLst><a:gd name="adj" fmla="val 0"/></a:avLst></a:prstGeom><a:noFill/>'
     '<a:ln w="15875"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill></a:ln></p:spPr></p:sp>')%(nextid(),kind,emu(x),emu(y),emu(w),emu(h),kind)
def matrix(x,yc,cols,colw=0.5,rowh=0.36,sz=2000,pad=0.08):
    """cols: list of columns, each a list of row markups. returns xml, right edge"""
    n=len(cols[0]); h=n*rowh+0.06; y=yc-h/2
    out=bracket(x,y,0.09,h,'leftBracket'); cx=x+0.09+pad
    cw=colw if isinstance(colw,list) else [colw]*len(cols)
    for c,w in zip(cols,cw):
        out+=mtext(cx,y,w,h,c,sz); cx+=w
    cx+=pad
    out+=bracket(cx,y,0.09,h,'rightBracket')
    return out,cx+0.09

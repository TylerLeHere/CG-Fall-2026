import re,sys,copy
sys.path.insert(0,'/root/s')
from lib import *
from conv12 import parse,mk_rpr,esc
from pptx import Presentation
from lxml import etree
src,dst=sys.argv[1],sys.argv[2]
prs=Presentation(src)
S=list(prs.slides)
tmpl=S[4]  # old slide 5
NS='xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
def frag(xml):
    return etree.fromstring('<p:spTree %s>%s</p:spTree>'%(NS,xml))
AMBER='#8A5A00'; YEL='#FFF6D5'; YELLN='#E3B23C'; RED='#A8432E'; REDBG='#FBECE8'; GRAY='#52666B'
layout=[l for l in prs.slide_layouts if l.name=='Content'][0]
def new_slide(title,subtitle,notes):
    s=prs.slides.add_slide(layout)
    tree=s.shapes._spTree
    for sp in list(tree):
        if sp.tag.endswith('}sp'): tree.remove(sp)
    for sh in tmpl.shapes:
        if sh.is_placeholder:
            el=copy.deepcopy(sh._element)
            tree.append(el)
    phs=[sh for sh in s.shapes if sh.is_placeholder]
    def settext(sh,markup,sz,color,font=None):
        txb=sh._element.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}txBody')
        A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
        for p in txb.findall(A+'p'): txb.remove(p)
        fnt='<a:latin typeface="Georgia"/><a:ea typeface="Georgia"/><a:cs typeface="Georgia"/>' if font else ''
        base='<a:rPr lang="en-US" sz="%d" dirty="0">%s%s</a:rPr>'%(sz,fill(color),fnt)
        r=''.join('<a:r>%s<a:t>%s</a:t></a:r>'%(mk_rpr(base,st,b,m) if m else base,esc(t)) for t,st,b,m in parse(markup))
        p=etree.fromstring('<a:p %s><a:pPr algn="l" indent="0" marL="0"><a:buNone/></a:pPr>%s</a:p>'%(NS,r))
        txb.append(p)
    settext(phs[0],title,3000,'tx1',font=True)
    settext(phs[1],subtitle,1600,GRAY)
    s.notes_slide.notes_text_frame.text=notes
    return s
def add(s,xml):
    tree=s.shapes._spTree
    for el in frag(xml): tree.append(el)
def ybox(x,y,w,h,label='Formulas you need to know'):
    return (rect(x,y,w,h,YEL,YELLN,19050,name='formula box')+rect(x,y,0.09,h,YELLN,name='formula accent')+
            textbox(x+0.3,y+0.18,w-0.5,0.35,[para(label.upper(),1200,AMBER,bold=True,after=0)]))
def frow(x,y,wf,wc,formula,caption,szf=1900,szc=1300):
    return (textbox(x,y,wf,0.5,[para(formula,szf,'tx1',after=0)],anchor='ctr')+
            textbox(x+wf+0.2,y,wc,0.5,[para(caption,szc,GRAY,after=0)],anchor='ctr'))
def hline(x,y,w):
    return ('<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="%d" name="rule"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr><p:spPr><a:xfrm><a:off x="%s" y="%s"/><a:ext cx="%s" cy="0"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="9525"><a:solidFill><a:srgbClr val="EAD9A6"/></a:solidFill></a:ln></p:spPr></p:cxnSp>')%(nextid(),emu(x),emu(y),emu(w))
def bottom(y,head,text,h=0.75):
    return (rect(0.6,y,12.13,h,'bg2')+textbox(0.85,y+0.15,11.6,h-0.25,[para('<b>'+head+'</b>' if False else head,1400,'accent1',bold=True,after=200),para(text,1400,'tx1',after=0)]))
def keyslide(title,subtitle,ideas,mistakes,exam,notes):
    s=new_slide(title,subtitle,notes)
    ps=[para('Key ideas',1500,'accent1',bold=True,after=500)]
    for i,t in enumerate(ideas,1): ps.append(para('%d.  %s'%(i,t),1450,'tx1',after=700))
    x=rect(7.15,2.2,5.58,3.9,REDBG,name='mistakes panel')+rect(7.15,2.2,0.09,3.9,RED,name='mistakes accent')
    mp=[para('Common mistakes',1500,RED,bold=True,after=500)]+[para('✗  '+t,1350,'tx1',after=600) for t in mistakes]
    x+=textbox(0.6,2.25,6.2,4.0,ps)+textbox(7.45,2.4,5.1,3.6,mp)
    x+=rect(0.6,6.3,12.13,0.65,'bg2')+textbox(0.85,6.3,11.6,0.65,[para('If the exam asks:  '+exam,1350,'tx1',after=0)],anchor='ctr')
    add(s,x); return s

new={}
# ---------- Part 1 formulas
s=new_slide('Formulas you need to know · Part 1','Dividing by depth. Learn these four lines first; the next three slides explain where they come from.',
 'Formula sheet for Part 1 (lecture 12, slides 4-13). Similar triangles: ys/d = y/z, so ys = d y / z, and likewise xs = d x / z. Homogeneous coordinates: (x, y, w) represents the Cartesian point (x/w, y/w); any non-zero multiple represents the same point. A 3x3 matrix with last row (0 0 1) is affine; with any other last row (e f g) it is projective and w changes from point to point.')
x=ybox(0.6,2.2,12.13,3.85)
rows=[('$y_s = d y / z$,   $x_s = d x / z$','Similar triangles. $d$ = distance from the eye to the image plane, $z$ = depth of the point. Twice as far, half as tall.'),
      ('$(x, y, w) ∼ (x/w, y/w, 1)$','Homogeneous point. To read it, divide by the last coordinate $w$.'),
      ('$(x, y, w) ∼ (ωx, ωy, ωw)$,  $ω ≠ 0$','Scaling every coordinate gives the same point.'),
      ('last row $(0  0  1)$ vs $(e  f  g)$','Affine vs projective. With $(e  f  g)$ the new $w′ = e x + f y + g$ differs per point, so each point is divided by its own amount.')]
y=2.75
for i,(f,c) in enumerate(rows):
    if i: x+=hline(0.9,y-0.07,11.6)
    x+=frow(0.9,y,5.0,6.4,f,c); y+=0.8
x+=bottom(6.25,'How to use them','Multiply by every matrix first. Divide by $w$ once, at the very end.')
add(s,x); new['f1']=s
# ---------- Part 1 key things
new['k1']=keyslide('Key things to remember · Part 1','Dividing by depth, homogeneous coordinates and projective maps.',
 ['Perspective is a division by depth: $y_s = d y / z$.',
  'A matrix only adds and multiplies. The division comes from the homogeneous coordinate $w$.',
  'Put depth into $w$, multiply all the matrices, then divide by $w$ once at the end.',
  'Projective maps keep lines straight but not parallel: railway tracks meet in the image.',
  'Affine is the special case with last row $(0  0  1)$, so $w$ stays 1.'],
 ['Forgetting to divide by $w$, leaving the answer in homogeneous form.',
  'Dividing every point by the same $w$. Each point has its own $w$; that is why a square becomes a trapezoid.',
  'Calling a matrix affine when its last row is not $(0  0  1)$.',
  'Writing $y_s = z y / d$. Farther points must get smaller, so $z$ goes in the denominator.'],
 '“Why can’t a matrix do perspective?”  A matrix product is a linear combination; it cannot divide by $z$. Copying $z$ into $w$ and dividing at the end fixes that.',
 'Summary of Part 1 for revision. Key ideas and the most common errors when answering derivation or explain questions on homogeneous coordinates.')
# ---------- Part 2 formulas
s=new_slide('Formulas you need to know · Part 2','The perspective matrix. Write $P$ from memory, push a point through it, and know where the third row comes from.',
 'Formula sheet for Part 2 (lecture 12, slides 14-19). P = [n 0 0 0; 0 n 0 0; 0 0 n+f −fn; 0 0 1 0]. P(x, y, z, 1) = (nx, ny, (n+f)z − fn, z), which after dividing by w = z is (nx/z, ny/z, n + f − fn/z). The third row comes from requiring z′(n) = n and z′(f) = f for z′ = (Az + B)/z, giving A = n + f, B = −fn. Convention: camera at the origin looking along −z, so n and f are negative and n > f.')
x=ybox(0.6,2.2,12.13,3.85)
x+=mtext(0.9,3.85,0.7,0.5,['$P =$'],sz=2000,algn='l')
mx,right=matrix(1.55,4.1,[['$n$','0','0','0'],['0','$n$','0','0'],['0','0','$n + f$','1'],['0','0','$−f n$','0']],colw=[0.5,0.5,0.85,0.75],rowh=0.42,sz=1900)
x+=mx
rows=[('$P (x, y, z, 1) = (n x, n y, (n + f) z − f n, z)$','Multiply. The last row copies $z$ into $w$.'),
      ('$∼ (n x / z, n y / z, n + f − f n / z)$','Divide by $w = z$. $x$ and $y$ shrink by $n / z$.'),
      ('$z′ = (A z + B) / z$,  $z′(n) = n$,  $z′(f) = f$','Near and far planes stay put…'),
      ('$A = n + f$,   $B = −f n$','…which gives the third row $(0, 0, n + f, −f n)$.')]
y=2.75
for i,(f,c) in enumerate(rows):
    if i: x+=hline(5.2,y-0.07,7.3)
    x+=textbox(5.2,y,7.3,0.4,[para(f,1800,'tx1',after=0)],anchor='ctr')+textbox(5.2,y+0.38,7.3,0.3,[para(c,1250,GRAY,after=0)])
    y+=0.8
x+=bottom(6.25,'Conventions','Camera at the origin looking along $−z$, so $n$, $f$ are negative and $0 > n > f$ (e.g. $n = −1$, $f = −5$). Image plane = near plane: $d = n$.')
add(s,x); new['f2']=s
# ---------- Part 2 key things
new['k2']=keyslide('Key things to remember · Part 2','The perspective matrix $P$.',
 ['The last row $(0  0  1  0)$ copies $z$ into $w$, so dividing by $w$ divides by depth.',
  '$x$ and $y$ are scaled by $n / z$: similar triangles with $d = n$.',
  'The third row keeps the near and far planes fixed and keeps depth order.',
  'Depth after $P$ is non-linear: $z′ = n + f − f n / z$. The $z$-buffer only needs the order.',
  '$P$ turns the frustum into the box $[l, r] × [b, t] × [f, n]$.'],
 ['Using positive $n$ and $f$. The camera looks along $−z$, so both are negative.',
  'Third row $(0, 0, 1, 0)$: then every depth becomes $z / z = 1$.',
  'Sign slips: the entry is $−f n$, not $+f n$.',
  'Expecting the midpoint to stay in the middle: $z = −3$ goes to $−4.33$, near the far plane.',
  'Dividing $x$ and $y$ by $w$ but forgetting the third coordinate.'],
 '“Why not just keep z?”  After dividing by $w = z$ it would become 1 for every point and the depth test would fail.',
 'Summary of Part 2 for revision. Typical exam tasks: write P, push a point through it (Practice 3), derive A and B (Practice 2).')
# ---------- Part 3 formulas
s=new_slide('Formulas you need to know · Part 3','The complete transformation and the camera parameters.',
 'Formula sheet for Part 3 (lecture 12, slides 20-25). M_per = M_orth P. Full pipeline M = M_vp M_orth P M_cam M_model followed by the division by w. Parameters: tan(θ/2) = |b|/|n| and width/height = r/t; symmetric frustum so b = −t and l = −r. M_orth (lecture 09, Marschner and Shirley eq. 7.3) maps the box [l,r]×[b,t]×[f,n] to [−1,1]^3.')
x=ybox(0.6,2.2,12.13,3.85)
rows=[('$M_{per} = M_{orth} · P$','Perspective = orthographic, after $P$.'),
      ('$M = M_{vp} · M_{orth} · P · M_{cam} · M_{model}$','Read right to left. Then divide by $w$.'),
      ('$tan(θ/2) = |b| / |n|$','Half the field of view sets the height.'),
      ('$t = |n| tan(θ/2)$, $b = −t$, $r = t · width/height$, $l = −r$','The aspect ratio sets the width.')]
y=2.75
for i,(f,c) in enumerate(rows):
    if i: x+=hline(0.9,y-0.07,6.3)
    x+=textbox(0.9,y,6.4,0.4,[para(f,1750,'tx1',after=0)],anchor='ctr')+textbox(0.9,y+0.38,6.3,0.3,[para(c,1250,GRAY,after=0)])
    y+=0.8
x+=mtext(7.75,2.62,2.0,0.4,['$M_{orth} =$'],sz=1800,algn='l')
mx,right=matrix(7.65,3.98,[['$2/(r − l)$','0','0','0'],['0','$2/(t − b)$','0','0'],['0','0','$2/(n − f)$','0'],['$−(r + l)/(r − l)$','$−(t + b)/(t − b)$','$−(n + f)/(n − f)$','1']],colw=[0.95,0.95,0.95,1.75],rowh=0.42,sz=1500)
x+=mx+textbox(7.75,5.05,4.8,0.5,[para('From lecture 09: move the box centre to the origin, then scale it to size 2.',1250,GRAY,after=0)])
x+=bottom(6.25,'Only one thing is new','Orthographic and perspective pipelines differ by exactly one matrix, $P$, and one division by $w$.')
add(s,x); new['f3']=s
# ---------- differences slide (table copied from old slide 23)
s=new_slide('Orthographic vs perspective: differences to remember','The same pipeline with one extra matrix. Compare them on the same criteria.',
 'Side-by-side formulas. Orthographic is affine (last row 0 0 0 1, w stays 1); perspective adds P, whose last row (0 0 1 0) puts z into w, followed by the division. Screen x in orthographic is 2x/(r−l) − (r+l)/(r−l), independent of z; in perspective x is first scaled by n/z. The ray row links to lecture 05 (ray tracing): orthographic rays share a direction, perspective rays share an origin (the eye).')
old23=S[22]
tbl=[sh for sh in old23.shapes if sh.has_table][0]
gf=copy.deepcopy(tbl._element)
s.shapes._spTree.append(gf)
rows=[('Criterion','Orthographic','Perspective'),
      ('Projection matrix','$M_{orth}$','$M_{orth} · P$'),
      ('Last row','$(0  0  0  1)$: affine','$(0  0  1  0)$ in $P$: projective'),
      ('Screen $x$','$2x/(r − l) − (r + l)/(r − l)$, no $z$','$n x / z$ first, then $M_{orth}$'),
      ('Divide by $w$?','No, $w$ stays 1','Yes, $w = z$'),
      ('Depth after projection','Linear in $z$','$z′ = n + f − f n / z$, order kept'),
      ('Visible region','Box $[l, r] × [b, t] × [f, n]$','Frustum, set by $θ$ and the aspect ratio'),
      ('Rays (ray tracing view)','Parallel: one direction, many origins','From the eye: one origin, many directions')]
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
trs=gf.findall('.//'+A+'tr'); assert len(trs)==len(rows),len(trs)
for tr,row in zip(trs,rows):
    for tc,txt in zip(tr.findall(A+'tc'),row):
        p=tc.find('.//'+A+'p'); r=p.find(A+'r')
        rpr=etree.tostring(r.find(A+'rPr')).decode() if r is not None and r.find(A+'rPr') is not None else '<a:rPr lang="en-US"/>'
        rpr=re.sub(r'\sxmlns:\w+="[^"]*"','',rpr)
        for rr in p.findall(A+'r'): p.remove(rr)
        end=p.find(A+'endParaRPr')
        for t,st,b,m in parse(txt):
            xml='<a:r %s>%s<a:t>%s</a:t></a:r>'%(NS,mk_rpr(rpr,st,b,m) if m else re.sub(r'\s(i|baseline)="[^"]*"','',rpr).replace('<a:latin typeface="Cambria"/>',''),esc(t))
            el=etree.fromstring(xml)
            if end is not None: end.addprevious(el)
            else: p.append(el)
add(s,rect(0.6,6.55,12.13,0.6,'bg2')+textbox(0.85,6.55,11.6,0.6,[para('One sentence for the exam:  perspective = orthographic after $P$, plus one division by $w$. Far objects shrink by $n / z$; in orthographic nothing shrinks.',1350,'tx1',after=0)],anchor='ctr'))
new['d3']=s
# ---------- Part 3 key things
new['k3']=keyslide('Key things to remember · Part 3','The complete transformation and choosing the camera.',
 ['Order, right to left: model, camera, $P$, orthographic, viewport. Then divide by $w$.',
  'Only $P$ and the division are new; everything else is lecture 09.',
  '$θ$ sets the height $t$ of the near window; the aspect ratio sets $r$.',
  'Larger $θ$: wide angle, objects look smaller. Smaller $θ$: zoomed in.',
  'The divide happens once, after all the matrices.'],
 ['Applying the product left to right ($M_{vp}$ first).',
  'Using $tan θ$ instead of $tan(θ/2)$.',
  'Using height/width: it is $r = t · width/height$.',
  'Forgetting $|n|$: $n$ is negative, but $t$ must be positive.',
  'Forgetting the symmetric frustum: $b = −t$, $l = −r$.'],
 '“Describe perspective viewing”  List the inputs ($n$, $f$, $θ$, image size, camera frame), each matrix in order, the divide by $w$, and the output (pixel and depth).',
 'Summary of Part 3 for revision. Links to Practice 4 (camera parameters), Practice 5 (orthographic vs perspective) and Practice 6 (describe the pipeline).')
# ---------- reorder
ids=prs.slides._sldIdLst
el=list(ids)
old=el[:26]
N=lambda k: new[k]
def sid(s):
    for e in el:
        if prs.part.related_part(e.rId) is s.part: return e
order=old[0:4]+[sid(new['f1'])]+old[4:7]+[sid(new['k1'])]+old[7:10]+[sid(new['f2'])]+old[10:12]+[sid(new['k2'])]+old[12:17]+[sid(new['f3'])]+old[17:19]+[sid(new['d3']),sid(new['k3'])]+old[19:26]
assert len(order)==33
for e in el: ids.remove(e)
for e in order: ids.append(e)
prs.save(dst); print('saved',len(prs.slides))

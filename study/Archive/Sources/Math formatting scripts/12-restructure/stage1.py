import re,sys
sys.path.insert(0,'/root/s')
from lib import *
U=sys.argv[1]
def insert(path,xml):
    d=open(path,encoding='utf-8').read(); i=d.rindex('</p:spTree>')
    open(path,'w',encoding='utf-8').write(d[:i]+xml+d[i:])
# slide 11: real matrix instead of [ d 0 0 ; 0 1 0 ]
p=U+'/ppt/slides/slide11.xml'
d=open(p,encoding='utf-8').read()
m=re.search(r'<p:sp><p:nvSpPr><p:cNvPr id="5" name="Text 2"/>.*?</p:sp>',d,re.S)
assert '[ d' in m.group(0)
d=d[:m.start()]+d[m.end():]; open(p,'w',encoding='utf-8').write(d)
yc=2.56
mx,right=matrix(0.6,yc,[['$d$','0'],['0','1'],['0','0']],colw=0.42,rowh=0.36,sz=2100)
vx,vr=matrix(right+0.45,yc+0.0,[['$y$','$z$','1']],colw=0.42,rowh=0.29,sz=1700)
xml=mx+mtext(right+0.08,yc-0.25,0.3,0.5,['$·$'],sz=2100)+vx
xml+=mtext(vr+0.12,yc-0.25,6.5,0.5,['$= (d y, z) ∼ (d y / z, 1)$'],sz=2100,algn='l')
insert(p,xml)
# slide 12: vertical rules -> brackets
p=U+'/ppt/slides/slide12.xml'
d=open(p,encoding='utf-8').read()
lines=list(re.finditer(r'<a:off x="(\d+)" y="(\d+)"/><a:ext cx="0" cy="(\d+)"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom>',d))
assert len(lines)==2,len(lines)
for k,m in reversed(list(enumerate(lines))):
    x,y,h=map(int,m.groups())
    kind='leftBracket' if k==0 else 'rightBracket'
    if k==1: x-=91440
    rep='<a:off x="%d" y="%d"/><a:ext cx="91440" cy="%d"/></a:xfrm><a:prstGeom prst="%s"><a:avLst><a:gd name="adj" fmla="val 0"/></a:avLst></a:prstGeom>'%(x,y,h,kind)
    d=d[:m.start()]+rep+d[m.end():]
open(p,'w',encoding='utf-8').write(d)
print('ok')

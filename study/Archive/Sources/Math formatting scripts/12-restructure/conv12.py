import re,sys,html
MATHFONT='Cambria'
def tok_math(s):
    """return list of (text, style) style in {'it','bf','up'} with 'base' in {0,'sub','sup'}"""
    out=[]; i=0
    def add(t,st,base):
        if out and out[-1][1]==st and out[-1][2]==base: out[-1]=(out[-1][0]+t,st,base)
        else: out.append((t,st,base))
    def group(i):
        if s[i]=='{':
            j=s.index('}',i); return s[i+1:j], j+1
        if s[i]=='@': return s[i:i+2], i+2
        return s[i], i+1
    def emit(seg,base):
        k=0
        while k<len(seg):
            c=seg[k]
            if c=='@':
                t=seg[k+1]; k+=2
                while k<len(seg) and seg[k]=='′': t+='′'; k+=1
                add(t,'bf',base)
            elif c.isalpha() and base==0 and re.match(r'(tan|width|height|aspect|sin|cos)(?![a-zA-Z])',seg[k:]):
                w=re.match(r'[a-z]+',seg[k:]).group(0); add(w,'up',base); k+=len(w)
            elif c.isalpha():
                if base=='sub' and re.fullmatch(r'[a-z]{2,}',seg): add(seg,'up',base); return
                if base=='sup': add(c,'up',base); k+=1; continue
                add(c,'it',base); k+=1
            else: add(c,'up',base); k+=1
    while i<len(s):
        c=s[i]
        if c in '_^':
            g,i=group(i+1); emit(g,'sub' if c=='_' else 'sup')
        else:
            # take until next _ or ^, but a letter right before _ belongs to base
            j=i
            while j<len(s) and s[j] not in '_^': j+=1
            emit(s[i:j],0); i=j
    return out
def parse(markup):
    parts=re.split(r'(\$[^$]*\$)',markup)
    res=[]
    for p in parts:
        if not p: continue
        if p.startswith('$'):
            q=p[1:-1]
            q=re.sub(r'(?<=[^ ])·(?=[^ ])','\u2009·\u2009',q)
            q=re.sub(r'(?<!,) ','\u00a0',q)
            p='$'+q+'$'
        if p.startswith('$'): res+= [(t,st,b,True) for t,st,b in tok_math(p[1:-1])]
        else: res.append((p,None,0,False))
    return res
def mk_rpr(rpr,st,base,math):
    # rpr: full '<a:rPr ...>...</a:rPr>' or '<a:rPr .../>'
    m=re.match(r'<a:rPr([^>]*?)(/?)>',rpr)
    attrs=m.group(1); selfclose=m.group(2)=='/'
    inner='' if selfclose else rpr[m.end():rpr.rindex('</a:rPr>')]
    attrs=re.sub(r'\s(i|baseline)="[^"]*"','',attrs)
    if st=='it': attrs+=' i="1"'
    if st=='bf': attrs=re.sub(r'\sb="[^"]*"','',attrs)+' b="1" i="0"'
    if st=='up' and math: attrs+=' i="0"'
    if base=='sub': attrs+=' baseline="-25000"'
    if base=='sup': attrs+=' baseline="30000"'
    if math and 'Georgia' not in inner and MATHFONT not in inner:
        mm=re.search(r'\ssz="(\d+)"',attrs)
        if mm: attrs=attrs.replace(mm.group(0),' sz="%d"'%(round(int(mm.group(1))*1.08/50)*50))
    if math:
        lat='<a:latin typeface="%s"/>'%MATHFONT
        if '<a:latin' in inner: inner=re.sub(r'<a:latin [^>]*/>',lat,inner)
        else:
            # insert after fill / effect elements, before ea/cs/sym/hlink
            mm=re.search(r'<a:(ea|cs|sym|hlinkClick|hlinkMouseOver|rtl|extLst)\b',inner)
            pos=mm.start() if mm else len(inner)
            inner=inner[:pos]+lat+inner[pos:]
    return '<a:rPr%s>%s</a:rPr>'%(attrs,inner)
def esc(t): return html.escape(t,quote=False)
def convert(xml,mapping):
    used=set()
    def rep(m):
        run=m.group(0)
        t=html.unescape(m.group(2))
        if t not in mapping: return run
        used.add(t)
        rpr=m.group(1) or '<a:rPr lang="en-US"/>'
        out=''
        for txt,st,b,math in parse(mapping[t]):
            out+='<a:r>%s<a:t>%s</a:t></a:r>'%(mk_rpr(rpr,st,b,math),esc(txt))
        return out
    xml=re.sub(r'<a:r>(<a:rPr[^>]*/>|<a:rPr[^>]*>.*?</a:rPr>)?<a:t>([^<]*)</a:t></a:r>',rep,xml,flags=re.S)
    return xml,used
if __name__=='__main__':
    udir,mfile=sys.argv[1],sys.argv[2]
    maps={}
    for line in open(mfile,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line: continue
        k,v=line.split('\t'); s,o=k.split('|',1)
        maps.setdefault(int(s),{})[o]=v
    for s,mp in maps.items():
        p=f'{udir}/ppt/slides/slide{s}.xml'
        x=open(p,encoding='utf-8').read()
        x,used=convert(x,mp)
        miss=set(mp)-used
        if miss: print('MISSING',s,miss)
        open(p,'w',encoding='utf-8').write(x)

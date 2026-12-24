"""Drawing primitives for the book and the diagrams. Colours come from design-system/tokens.json."""
import base64,html,json,math
from pathlib import Path
BOOK=Path(__file__).resolve().parents[2]
TOKENS=json.loads((BOOK/'design-system/tokens.json').read_text())
_c=TOKENS['color'];MOD=TOKENS['module']
NAVY,OBS,GOLD,CHAMP,IVORY,SLATE,INK=(_c[k] for k in('midnight_navy','deep_obsidian','metallic_gold','champagne_gold','warm_ivory','slate_gray','ink'))
RED=MOD['red']['text']
W,H=794,1123
def fontcss():
    out=[]
    for fam,d,ws in [('Playfair','playfair-display',[(500,'normal'),(700,'normal'),(500,'italic')]),('Manrope','manrope',[(500,'normal'),(600,'normal'),(700,'normal'),(800,'normal')]),('Plex','ibm-plex-mono',[(500,'normal'),(600,'normal')])]:
        for w,s in ws:
            b=base64.b64encode((BOOK/f'assets/fonts/{d}-latin-{w}-{s}.woff2').read_bytes()).decode()
            out.append(f"@font-face{{font-family:{fam};font-weight:{w};font-style:{s};src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return ''.join(out)
def T(x,y,s,z=11.5,w=600,f=INK,fam='Manrope',a='start',ls=0,it=False,op=1,extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{z}" font-weight="{w}" fill="{f}" text-anchor="{a}"'+(f' letter-spacing="{ls}"' if ls else '')+(' font-style="italic"' if it else '')+(f' opacity="{op}"' if op!=1 else '')+f' {extra}>{html.escape(s)}</text>'
def L(x1,y1,x2,y2,c=SLATE,w=1,d='',op=1,arrow=False):
    s=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+(f' opacity="{op}"' if op!=1 else '')+'/>'
    if arrow:s+=head(x1,y1,x2,y2,c)
    return s
def head(x1,y1,x2,y2,c,s=6):
    a=math.atan2(y2-y1,x2-x1);p=[(x2,y2)]+[(x2-s*1.3*math.cos(a+t),y2-s*1.3*math.sin(a+t)) for t in(.45,-.45)]
    return f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u,v in p)}" fill="{c}"/>'
def R(x,y,w,h,f='none',s='none',sw=1,r=0,op=1,d=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"'+(f' opacity="{op}"' if op!=1 else '')+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def C(x,y,r,f='none',s='none',sw=1,op=1,d=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"'+(f' opacity="{op}"' if op!=1 else '')+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def P(d,s=SLATE,w=1,f='none',op=1,da=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'+(f' opacity="{op}"' if op!=1 else '')+(f' stroke-dasharray="{da}"' if da else '')+'/>'
def PL(pts,c,w=1.5,f='none',op=1): return P('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts),c,w,f,op)
def page(n,body,links='',bg=IVORY):
    return f'<section class="page" id="p{n}"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">{R(0,0,W,H,bg)}{body}</svg>{links}</section>'
def A(x,y,w,h,href,label): return f'<a class="lk" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" href="{href}" aria-label="{html.escape(label)}"></a>'
def band(dark,day,title,sub,level,req,motif=True,right='DAY'):
    s=R(0,0,W,166,dark)
    if motif: # quiet structure linework
        pts=[(505,156),(532,122),(556,138),(590,92),(612,112),(652,58)]
        s+=PL(pts,GOLD,1,op=.28)+''.join(C(x,y,2.2,GOLD,op=.4) for x,y in pts[1:-1])
    s+=T(44,30,'XAUUSD  ·  SMART MONEY CONCEPTS',9,600,CHAMP,'Plex',ls=1)
    s+=T(750,30,'BEGINNER TO ADVANCED',9,600,CHAMP,'Plex','end',1)
    s+=L(44,40,750,40,GOLD,.7,op=.7)
    s+=T(44,82,title,30,700,IVORY,'Playfair')
    s+=T(44,107,sub,15,500,CHAMP,'Playfair',it=True)
    x=44
    for k,v in(('LEVEL',level),('BUILDS ON',req)):
        s+=T(x,139,k,8.5,600,GOLD,'Plex',ls=.8);x+=len(k)*6+8
        s+=T(x,139,v,10.5,700,'#fff');x+=len(v)*6.4+26
    s+=T(750,122,day,62,700,GOLD,'Playfair','end')
    s+=T(750,143,right,9.5,600,CHAMP,'Plex','end',2)
    return s+R(0,166,W,3,GOLD)
def footer(n,col,task,done,topics):
    y=1012;s=L(44,y,750,y,GOLD,.8)
    s+=T(44,y+19,"TODAY'S ASSIGNMENT",8.5,600,col,'Plex',ls=.8)
    for i,t in enumerate(task): s+=T(44,y+36+i*15,t,11,600)
    s+=T(438,y+19,'TOPICS COMPLETED',8.5,600,col,'Plex',ls=.8)
    for i,t in enumerate(topics):
        x=438+i*36;s+=R(x,y+30,13,13,'#fff',col,1.3,2)+T(x+17,y+41,f'{t:02d}',10,600,col,'Plex')
    s+=T(750,y+19,f'{done:02d} / 30',11,600,col,'Plex','end')
    s+=T(630,y+19,'PROGRESS',8.5,600,col,'Plex',ls=.8)
    for i in range(30):
        s+=R(630+i*4,y+30,3,13,col if i<done else '#D9D5C8')
    return s+pn(n)
def pn(n,c=SLATE): return L(362,1097,382,1097,GOLD,.8)+T(397,1101,f'{n:02d}',10.5,600,c,'Plex','middle')+L(412,1097,432,1097,GOLD,.8)
EC=TOKENS['evidence']
def ev(x,y,tags):  # right-aligned evidence badges
    s=''
    for i,t in enumerate(reversed(tags)):
        s+=C(x-7-i*16,y,6.6,'#fff',EC[t],1.2)+T(x-7-i*16,y+3.2,t,9,700,EC[t],a='middle')
    return s
def badge(x,y,n,col,r=13): return C(x,y,r,col)+T(x,y+4,f'{n:02d}',11,600,'#fff','Plex','middle')
def tree(x,y,items,col,rh=19.5,z=11.5,f=INK,dot='#fff'):
    s=L(x,y-8,x,y+(len(items)-1)*rh-4,col,1.1,op=.75)
    for i,t in enumerate(items):
        yy=y+i*rh;s+=L(x,yy-4,x+9,yy-4,col,1.1,op=.75)+C(x+9,yy-4,2.4,dot,col,1.2)+T(x+17,yy,t,z,600,f)
    return s
def group(x,y,w,n,lines,tags,pre,items,col,rh=19.5,f=INK,cols=1,cw=None,titlecol=None):
    tc=titlecol or col
    s=badge(x+13,y+13,n,col)
    for i,l in enumerate(lines): s+=T(x+34,y+(17 if len(lines)==1 else 10)+i*16,l,13.5,800,tc)
    yb=y+(32 if len(lines)==1 else 41)
    s+=T(x+34,yb,'after '+' · '.join(pre) if pre else 'start here',8.8,500,SLATE,'Plex')
    s+=ev(x+w,y+12,tags)
    per=math.ceil(len(items)/cols);cw=cw or (w-13)/cols
    for c in range(cols):
        s+=tree(x+13+c*cw,yb+22,items[c*per:(c+1)*per],col,rh,f=f)
    return s
def candle(x,o,h,l,c,w,Y,up='#fff',dn=None,col=INK):
    top,bot=Y(max(o,c)),Y(min(o,c));u=c>=o
    return L(x,Y(h),x,Y(l),col,1.1)+R(x-w/2,top,w,max(bot-top,1.2),up if u else col,col,1.1)
def mini(x,y,w,h,cs,label,col,zones=(),lines=(),note=None,line=None,frame=True,pad=8,lab2=None):
    """price space 0..100"""
    s=R(x,y,w,h,'#fff','#DDD6C4',.8,3) if frame else ''
    Y=lambda p:y+h-6-p*(h-12)/100
    n=len(cs) if cs else 1;st=(w-2*pad)/n;X=lambda i:x+pad+st*(i+.5)
    for i0,i1,p0,p1,zc in zones:
        s+=R(X(i0)-st*.45,Y(p1),(i1-i0+.9)*st,Y(p0)-Y(p1),zc,zc,.8,op=.3)
    for i0,i1,p,lc in lines: s+=L(X(i0)-st*.4,Y(p),X(i1)+st*.4,Y(p),lc,1,'3 2')
    for i,k in enumerate(cs): s+=candle(X(i),*k,min(st*.62,10),Y,col=col)
    if line: s+=PL([(x+w*a/100,Y(b)) for a,b in line],col,1.6)
    s+=T(x+w/2,y+h+12,label,9.5,700,col,a='middle')
    if lab2:s+=T(x+w/2,y+h+23,lab2,8.6,600,SLATE,a='middle')
    return s

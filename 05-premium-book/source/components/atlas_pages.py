"""The ten pages of the Visual Knowledge Atlas. Topic text comes from curriculum.json."""
import math
from primitives import *
from curriculum import D
pages=[]
def G(n,x,y,w,col,**k):
    t,e,p,i=D[n];return group(x,y,w,n,t,e,p,i,col,**k)
# ---------- 1 COVER
s=R(0,0,W,H,NAVY)
for i in range(5): s+=C(397,650,100+i*36,s=GOLD,sw=.6,op=.42-.05*i)
for i in range(24):
    a=i*math.pi/12;s+=L(397+250*math.cos(a),650+250*math.sin(a),397+(262 if i%2 else 272)*math.cos(a),650+(262 if i%2 else 272)*math.sin(a),GOLD,.8,op=.5)
s+=R(0,955,W,168,NAVY)
import random
cs=[(70,884,30,1),(104,862,46,1),(138,880,34,0),(172,832,60,1),(622,742,60,1),(656,706,50,1),(690,718,32,0),(724,664,70,1)]
for x,y,h,u in cs:
    s+=L(x,y-h/2-20,x,y+h/2+20,GOLD,1,op=.75)+R(x-10,y-h/2,20,h,GOLD if u else NAVY,GOLD,1.1)
sp=[(58,905),(158,800),(238,868),(318,716),(397,770)]
s+=PL([(48,930),(104,816),(138,926),(206,770)],CHAMP,1.2,op=.8)+PL([(596,800),(656,655),(690,760),(748,600)],CHAMP,1.2,op=.8)
for x,y in[(104,816),(138,926),(656,655),(690,760)]: s+=C(x,y,3.4,NAVY,CHAMP,1.3)
# ingot (isometric, faceted)
def poly(p,f,st=CHAMP): return f'<polygon points="{" ".join(f"{a},{b}" for a,b in p)}" fill="{f}" stroke="{st}" stroke-width="1" stroke-linejoin="round"/>'
def ingot(cx,cy,k=1):
    q=lambda a:[(cx+x*k,cy+y*k) for x,y in a]
    A1,B1,C1,D1=(-122,18),(18,88),(128,24),(-12,-44) # base
    a,b,c,d=(-88,-34),(16,17),(94,-28),(-8,-78)       # top
    return poly(q([A1,B1,b,a]),'#B8932A')+poly(q([B1,C1,c,b]),'#8C6D1C')+poly(q([a,b,c,d]),'#E3C55A')+poly(q([(-66,-34),(14,6),(74,-29),(-8,-67)]),'#D4AF37','#F4E3B2')
s+=ingot(290,722,.98)+ingot(494,722,.98)+ingot(394,626,1.2)
s+=f'<text transform="matrix(1.1 .53 -1.05 .6 364 602)" font-family="Plex" font-size="19" font-weight="600" fill="#5E4710" letter-spacing="2">XAU</text>'
s+=R(24,24,W-48,H-48,s=GOLD,sw=1.4)+R(31,31,W-62,H-62,s=GOLD,sw=.5,op=.7)
for x,y,a,b in((24,24,1,1),(W-24,24,-1,1),(24,H-24,1,-1),(W-24,H-24,-1,-1)):
    s+=PL([(x+a*44,y+b*16),(x+a*16,y+b*16),(x+a*16,y+b*44)],GOLD,1.2)+R(x+a*22-3,y+b*22-3,6,6,GOLD)
s+=T(397,92,'FIRST EDITION',11,600,GOLD,'Plex','middle',5)
s+=L(337,108,457,108,GOLD,.8)
s+=T(397,216,'XAUUSD',116,700,GOLD,'Playfair','middle',3)
s+=T(397,274,'SMART MONEY CONCEPTS',37,500,IVORY,'Playfair','middle',3.4)
s+=L(150,302,290,302,GOLD,.8)+L(504,302,644,302,GOLD,.8)
s+=T(397,307,'BEGINNER TO ADVANCED',12.5,600,CHAMP,'Plex','middle',1.6)
s+=T(397,356,'The Visual Trading Knowledge Atlas',23,500,CHAMP,'Playfair','middle',it=True)
for i,(a,b) in enumerate((('30','MASTER TOPICS'),('10','LEARNING DAYS'),('2','WEEKS'))):
    x=217+i*180;s+=T(x,968,a,30,700,GOLD,'Playfair','middle')+T(x,986,b,9.5,600,CHAMP,'Plex','middle',1.4)
    if i<2:s+=L(x+90,946,x+90,988,GOLD,.7,op=.7)
s+=T(397,1046,'SATENDER KUMAR',25,500,IVORY,'Playfair','middle',6)
pages.append(page(1,s,bg=NAVY))
# ---------- 2 ROADMAP
M=[('#2563EB','Market Foundations','Day 01',3),('#0F766E','Liquidity Intelligence','Day 02',4),('#7C3AED','Price Zones & Imbalances','Day 03',5),('#B45309','Market Context & Price Delivery','Day 04',6),('#15803D','Execution Models','Day 05',7),('#1E2F4D','Professional Trading Systems','Day 06',8)]
s=band(NAVY,'10','The Journey to Trading Mastery','Your learning architecture','Beginner to Advanced','No prior knowledge',right='DAYS')
for i,(a,b) in enumerate((('30','Master Topics'),('06','Theory Modules'),('04','Practical Days'),('02','Weeks'))):
    x=44+i*180;s+=R(x,188,166,74,'#fff','#DDD6C4',.8,4)+R(x,188,4,74,GOLD)+T(x+20,239,a,42,700,NAVY,'Playfair')+T(x+82,223,b.split()[0],12,700,SLATE)+(T(x+82,239,b.split()[1],12,700,SLATE) if ' ' in b else '')
s+=T(44,295,'VISUAL TABLE OF CONTENTS',10,600,NAVY,'Plex',ls=1.2)+T(424,295,'PAGE',9,600,SLATE,'Plex','end',1)
links=''
y0=326;st=53
rows=[(c,f'{i+1:02d}',t,f'Topics {i*5+1:02d}–{i*5+5:02d}  ·  {d}',p) for i,(c,t,d,p) in enumerate(M)]
rows+=[('#9A7612','07–10','Practical Mastery','Annotate · Test · Simulate · Assess',9),(RED,'Final','The Five Golden Rules','Closing standard',10)]
px=lambda i:72+(26 if i%2 else 0)
for i in range(7):
    a,b=(px(i),y0+i*st),(px(i+1),y0+(i+1)*st)
    s+=P(f'M{a[0]} {a[1]}C{a[0]} {a[1]+30} {b[0]} {b[1]-30} {b[0]} {b[1]}',GOLD,2.4)
for i,(c,n,t,sub,p) in enumerate(rows):
    x,y=px(i),y0+i*st
    s+=C(x,y,20,c,IVORY,3)+T(x,y+3.8,n,11 if len(n)<4 else 8.6,600,'#fff','Plex','middle')
    s+=T(134,y,t,14.5,700,INK)+T(134,y+16,sub,10,500,SLATE,'Plex')
    s+=L(134,y+25,424,y+25,'#DDD6C4',.8)+T(424,y+5,f'{p:02d}',17,700,c,'Playfair','end')
    links+=A(44,y-22,384,46,f'#p{p}',t)
s+=T(462,295,"THE PROFESSIONAL TRADER'S MINDSET",10,600,NAVY,'Plex',ls=.8)
mind=[('Process','before profit'),('Capital preservation','before opportunity'),('Evidence','before belief'),('Discipline','before emotion'),('Consistency','before complexity'),('Competency','before live trading')]
s+=L(480,332,480,332+5*70,GOLD,1.2)
for i,(a,b) in enumerate(mind):
    y=306+i*70;s+=R(498,y,252,56,NAVY,r=4)+C(480,y+28,11,IVORY,GOLD,1.6)+T(480,y+32,str(i+1),11,600,NAVY,'Plex','middle')
    s+=T(516,y+25,a,17,700,GOLD,'Playfair')+T(516,y+43,b,12,600,IVORY)
# cycle
s+=T(44,775,'THE DAILY LEARNING CYCLE',10,600,NAVY,'Plex',ls=1.2)
cx,cy,r=214,893,82
nm=['Study','Identify','Practice','Validate','Review']
for i in range(5):
    a0=-math.pi/2+i*2*math.pi/5+.36;a1=-math.pi/2+(i+1)*2*math.pi/5-.36
    p0=(cx+r*math.cos(a0),cy+r*math.sin(a0));p1=(cx+r*math.cos(a1),cy+r*math.sin(a1))
    s+=P(f'M{p0[0]:.1f} {p0[1]:.1f}A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}',GOLD,2)+head(p1[0]-math.sin(-a1)*0-(-math.sin(a1))*8,p1[1]-math.cos(a1)*8,p1[0],p1[1],GOLD,7)
for i,t in enumerate(nm):
    a=-math.pi/2+i*2*math.pi/5;x,y=cx+r*math.cos(a),cy+r*math.sin(a)
    s+=C(x,y,29,M[i][0],IVORY,2)+T(x,y+4,t,10.5,700,'#fff',a='middle')
s+=T(cx,cy+0,'One day,',14,500,NAVY,'Playfair','middle',it=True)+T(cx,cy+17,'one module',14,500,NAVY,'Playfair','middle',it=True)
s+=T(462,775,'EVIDENCE KEY',10,600,NAVY,'Plex',ls=1.2)
for i,(k,a,b) in enumerate((('A','Established mechanism','Documented market practice'),('B','Practitioner framework','Chart-reading convention'),('C','Hypothesis','Requires your own validation'))):
    y=808+i*44;s+=C(476,y,13,'#fff',EC[k],1.8)+T(476,y+5,k,14,700,EC[k],a='middle')+T(500,y-1,a,13,700)+T(500,y+14,b,11,500,SLATE)
s+=R(462,938,288,62,'#fff',RED,1,4)+T(476,960,'Completing this curriculum does not guarantee',11,600,RED)+T(476,976,'profitability. All practice is replay or simulation.',11,600,RED)+T(476,991,'Education only, not financial advice.',10,500,SLATE)
s+=L(44,1030,750,1030,GOLD,.8)+T(397,1058,'What to learn   ·   In what order   ·   How concepts connect   ·   What to practice',14,500,NAVY,'Playfair','middle',it=True)+pn(2)
pages.append(page(2,s,links))
# ---------- 3 DAY 1 mind map
B,BD=MOD['blue']['text'],MOD['blue']['band']
s=band(BD,'01','The Architecture of the Market','Market Foundations','Beginner','No prior study')
hub=(397,425)
def branch(n,side,yt,shade):
    t,e,p,it=D[n];s='';rh=21;h=(len(it)-1)*rh;cy=yt+h/2
    nx=(236,376) if side=='L' else (418,558)
    edge=nx[0] if side=='L' else nx[1]
    for i,l in enumerate(it):
        y=yt+i*rh
        x=212 if side=='L' else 582
        s+=P(f'M{edge} {cy}C{(edge+x)/2} {cy} {(edge+x)/2} {y} {x} {y}',shade,1.1,op=.8)+C(x,y,2.6,'#fff',shade,1.3)
        s+=T(x+(-7 if side=='L' else 7),y+4,l,11.5,600,INK,a='end' if side=='L' else 'start')
    hx=hub[0]+(-50 if side=='L' else 50);dy=1 if cy>hub[1] else -1
    mx=(nx[0]+nx[1])/2
    c=P(f'M{hub[0]} {hub[1]}C{hub[0]} {hub[1]+dy*40} {mx} {cy-dy*70} {mx} {cy}',shade,3)
    s+=R(nx[0],cy-37,140,74,shade,r=6)+T(nx[0]+12,cy-17,f'{n:02d}',13,600,CHAMP,'Plex')+ev(nx[1]-6,cy-21,e)
    for i,l in enumerate(t): s+=T(nx[0]+10,cy+3+i*14.5,l,10.9,700,'#fff')
    s+=T(nx[0]+12,cy+31,('after '+' · '.join(p)) if p else 'start here',8.6,500,CHAMP,'Plex')
    return c,s
sh={1:'#2563EB',2:'#2B6CB0',3:'#3A5A9B',4:'#274690'}
out=[branch(1,'L',212,sh[1]),branch(2,'R',212,sh[2]),branch(4,'L',470,sh[4]),branch(3,'R',470,sh[3])]
s+=''.join(a for a,_ in out)
s+=P(f'M{hub[0]} {hub[1]}L397 690',B,3)
s+=''.join(b for _,b in out)
s+=C(*hub,58,NAVY,GOLD,2)+C(*hub,52,s=GOLD,sw=.6)+T(397,414,'XAUUSD',17,700,GOLD,'Playfair','middle')+T(397,431,'Market',12,700,IVORY,a='middle')+T(397,446,'Foundations',12,700,IVORY,a='middle')
# sequence arrows between branch nodes
s+=L(377,296,416,296,GOLD,1.8,arrow=True)
s+=P('M548 334C566 390 566 470 548 514',GOLD,1.8)+head(554,500,547,516,GOLD)
s+=L(417,554,378,554,GOLD,1.8,arrow=True)
s+=P('M306 592C306 650 330 676 350 690',GOLD,1.8)+head(338,682,351,691,GOLD)
t,e,p,it=D[5]
s+=R(44,692,706,302,'#fff',B,1.2,6)+R(44,692,706,40,B,r=6)+R(44,720,706,12,B)
s+=T(58,717,'05',14,600,CHAMP,'Plex')+T(86,717,'Structural Transitions: BOS, CHoCH & MSS',14.5,700,'#fff')+ev(738,712,e)+T(690,716,'after 03 · 04',9,500,CHAMP,'Plex','end')
s+=tree(62,764,it,B,26,12)
# schematic
ox,oy=280,748
s+=R(ox,oy,456,232,IVORY,'#DDD6C4',.8,4)+T(ox+446,oy+16,'CONCEPTUAL SCHEMATIC',8.2,500,SLATE,'Plex','end',.6)
pt=[(12,206),(70,130),(104,166),(182,72),(222,122),(268,34),(318,150),(352,108),(430,204)]
q=[(ox+a,oy+b) for a,b in pt]
s+=PL(q,NAVY,2.2)
def lev(x0,x1,y,c,lab,lx,ly,an='start'): return L(ox+x0,oy+y,ox+x1,oy+y,c,1.2,'4 3')+T(ox+lx,oy+ly,lab,10.5,700,c,a=an)
s+=lev(70,134,130,B,'BOS',92,125)+lev(182,248,72,B,'BOS',206,67)+lev(222,306,122,RED,'CHoCH',250,117)+lev(318,386,150,'#7C3AED','MSS*',338,145)
for (a,b),l,d in zip(pt[1:8],['High','Higher low','HH','Higher low','HH','Lower low','Lower high'],[-1,1,-1,1,-1,1,-1]):
    s+=C(ox+a,oy+b,3.4,IVORY,NAVY,1.6)+T(ox+a+(6 if l=='Lower high' else -4 if l in('High','HH') else -30),oy+b+(16 if d>0 else -8),l,9.5,600,SLATE,a='start' if l!='HH' and l!='High' else 'end')
s+=T(ox+10,oy+224,'* MSS = opposing break closed with displacement. Definitions vary by educator.',9,500,SLATE)
s+=footer(3,B,['Mark 30 confirmed swings on H1 and M15 gold charts.','Label each break BOS, CHoCH or MSS by close.'],5,range(1,6))
pages.append(page(3,s))
# ---------- 4 DAY 2
K,KD=MOD['teal']['text'],MOD['teal']['band']
s=band(KD,'02','The Intelligence of Liquidity','Liquidity Architecture','Intermediate','Day 01')
bs,ss='#2563EB','#B45309'
X0,X1,Y0,Y1=276,518,192,690
s+=R(X0,Y0,X1-X0,Y1-Y0,'#fff',K,1.2,6)+T(397,Y0+17,'CONCEPTUAL PRICE RANGE',8.6,600,SLATE,'Plex','middle',.8)
RH,RL=290,590;mid=(RH+RL)/2
s+=R(X0+1,Y0+26,X1-X0-2,RH-Y0-26,bs,op=.10)+R(X0+1,RL,X1-X0-2,Y1-RL-1,ss,op=.12)
s+=T(397,Y0+44,'BUY-SIDE LIQUIDITY',11.5,800,bs,a='middle')+T(397,Y0+58,'inferred buy stops above highs',9.5,600,SLATE,a='middle')
s+=T(397,Y1-32,'SELL-SIDE LIQUIDITY',11.5,800,ss,a='middle')+T(397,Y1-18,'inferred sell stops below lows',9.5,600,SLATE,a='middle')
s+=L(X0+8,RH,X1-8,RH,bs,1.6)+T(X0+12,RH-6,'Range high · ERL',10,700,bs)
s+=L(X0+8,RL,X1-8,RL,ss,1.6)+T(334,RL+14,'Range low · ERL',10,700,ss)
pr=[(284,470),(306,590),(338,400),(360,452),(392,290),(416,372),(440,291),(462,480),(480,420),(500,496)]
s+=R(366,374,50,34,'#7C3AED',op=.2)+T(466,396,'Gap · IRL',9.5,700,'#7C3AED')
s+=PL(pr,NAVY,2.1)
s+=C(392,290,7,s=K,sw=1.6)+C(440,291,7,s=K,sw=1.6)+T(460,RH+16,'EQH',10,700,K)
s+=C(360,452,5,s=K,sw=1.5)+T(352,470,'Internal swing · IRL',9.5,700,K)
s+=L(X0+8,mid,X1-8,mid,SLATE,.8,'2 3')+T(X0+12,mid-4,'50%',9,600,SLATE,'Plex')
s+=T(397,540,'INSIDE THE RANGE',9,600,SLATE,'Plex','middle',.8)
cL=dict(rh=21)
s+=G(6,44,194,214,K,**cL)+G(7,536,194,214,K,**cL)+G(8,44,458,214,K,**cL)+G(9,536,458,214,K,**cL)
# leaders
for n_,x_,y_ in((6,496,232),(7,498,325),(8,296,352),(9,316,612),(6,496,664)): s+=C(x_,y_,9.5,K)+T(x_,y_+3.4,f'{n_:02d}',9,600,'#fff','Plex','middle')
s+=R(44,712,706,286,'#fff',K,1.2,6)
s+=group(58,724,290,10,D[10][0],D[10][1],D[10][2],[],K) if 0 else badge(72,738,10,K)+T(92,743,D[10][0][0],14.5,800,K)+T(92,758,'after 05 · 07 · 09',8.8,500,SLATE,'Plex')+ev(736,738,'C')
s+=tree(72,784,D[10][3],K,21.5,11.5)
def sw(x,title,sub,pts,lv,c,mark,lab):
    y=776;w=150;h=150;z=R(x,y,w,h,IVORY,'#DDD6C4',.8,3)+L(x+8,y+lv,x+w-8,y+lv,bs,1.4,'4 3')+T(x+10,y+lv-5,'Level',9,700,bs)
    z+=PL([(x+a,y+b) for a,b in pts],NAVY,2)+C(x+mark[0],y+mark[1],6,s=c,sw=1.8)+T(x+mark[0]+lab[1],y+mark[1]+lab[2],lab[0],9.5,700,c,a='middle')
    return z+T(x+w/2,y+h+18,title,13,800,c,a='middle')+T(x+w/2,y+h+33,sub,10,600,SLATE,a='middle')
s+=sw(272,'Sweep','crosses, closes back inside',[(10,120),(40,84),(60,102),(92,36),(110,72),(124,62),(142,124)],58,K,(92,36),('Rejected',0,-12))
s+=sw(432,'Run','crosses and holds beyond',[(10,130),(40,88),(60,108),(88,48),(104,54),(140,16)],64,'#15803D',(104,54),('Accepted',8,20))
s+=sw(592,'Trap','late breakout that fails',[(8,126),(34,60),(56,92),(82,58),(96,42),(112,46),(126,86),(144,130)],58,RED,(112,46),('Fails',14,-10))
s+=T(504,770,'SAME LEVEL, THREE OUTCOMES',9,600,SLATE,'Plex','middle',.8)
s+=T(504,988,'Conceptual. The outcome is only known after the candle closes.',10,500,SLATE,a='middle')
s+=footer(4,K,['Map liquidity on ten past sessions before replay.','Log each level crossing as sweep, run or unclear.'],10,range(6,11))
pages.append(page(4,s))
# ---------- 5 DAY 3
V,VD=MOD['purple']['text'],MOD['purple']['band']
s=band(VD,'03','The Geometry of Price Delivery','Imbalances & Institutional-Style Price Zones','Intermediate to Advanced','Days 01–02')
top=186;bh=163
s+=L(57,top+20,57,top+4*bh+20,V,2.4)
Zp,Zg,Zr='#7C3AED','#D4AF37','#B91C1C'
for k,n in enumerate(range(11,16)):
    y=top+k*bh;t,e,p,it=D[n]
    if k:s+=L(44,y-7,750,y-7,'#DDD6C4',.8)
    s+=badge(57,y+16,n,V,14)+T(80,y+20,t[0],14,800,V)+T(80,y+34,'after '+' · '.join(p),8.8,500,SLATE,'Plex')+ev(392,y+15,e)
    s+=tree(80,y+58,it[:5],V,20.5)+tree(251,y+58,it[5:],V,20.5)
    mx,my,mh=404,y+4,122
    if n==11:
        s+=mini(mx+10,my,160,mh,[(20,27,14,24),(24,29,17,19),(19,28,15,25),(25,84,23,82),(82,92,75,88),(88,93,79,84)],'Single candle',V,[(3,3,25,82,Zg)])
        s+=mini(mx+182,my,164,mh,[(14,22,8,18),(18,36,16,34),(34,54,32,52),(52,72,50,70),(70,90,68,88),(88,94,80,85)],'Multi-candle leg',V,[(1,4,16,90,Zg)])
    if n==12:
        s+=mini(mx+10,my,160,mh,[(16,32,10,28),(28,76,24,72),(72,92,52,88)],'Bullish FVG',V,[(0,2,32,52,Zp)],[(0,2,42,Zp)],pad=26)
        s+=mini(mx+182,my,164,mh,[(84,90,68,72),(72,76,24,28),(28,48,8,12)],'Bearish FVG',V,[(0,2,48,68,Zp)],[(0,2,58,Zp)],pad=26)
        s+=T(mx+90,my+54,'50% CE',8.5,700,V) if 0 else ''
    if n==13:
        w=82;g=6
        s+=mini(mx,my,w,mh,[(14,24,8,20),(20,60,18,58),(58,78,40,74),(74,76,8,12),(12,30,6,24),(24,26,4,6)],'IFVG',V,[(0,5,24,40,Zp)],pad=4)
        s+=mini(mx+w+g,my,w,mh,[(90,94,66,70),(70,72,22,24),(24,42,10,16),(16,38,12,36),(36,84,34,82),(82,94,56,90)],'BPR',V,[(0,2,42,66,Zr),(3,5,38,56,Zp),(0,5,42,56,Zg)],pad=4)
        s+=mini(mx+2*(w+g),my,w,mh,[(6,12,3,9),(9,37,8,35),(35,65,34,63),(63,91,62,89),(89,95,84,92)],'Void',V,[(1,3,9,89,Zg)],pad=6)
        s+=mini(mx+3*(w+g),my,w,mh,[(18,52,12,42),(56,88,38,82)],'Vol. imbalance',V,[(0,1,42,56,Zp)],pad=14)
    if n==14:
        s+=mini(mx+10,my,160,mh,[(34,50,30,46),(46,48,28,32),(32,34,14,18),(18,64,16,62),(62,86,60,84),(84,88,58,62),(62,64,30,38),(38,60,34,58)],'Bullish order block',V,[(2,7,14,34,Zp)],[(0,4,50,Zg)],pad=6)
        s+=mini(mx+182,my,164,mh,[(66,70,50,54),(54,72,52,68),(68,86,66,82),(82,84,36,38),(38,40,14,16),(16,42,12,38),(38,70,36,62),(62,66,40,42)],'Bearish order block',V,[(2,7,66,86,Zp)],[(0,4,50,Zg)],pad=6)
    if n==15:
        w=82;g=6
        for j,(lb,l2,ln,z,extra) in enumerate((
          ('Breaker','sweep first',[(4,60),(20,34),(38,62),(56,14),(76,88),(88,60),(97,84)],(26,97,52,64),(56,14)),
          ('Mitigation','no sweep',[(4,60),(20,18),(38,62),(56,34),(76,88),(88,60),(97,84)],(26,97,52,64),(56,34)))):
            x=mx+j*(w+g);s+=mini(x,my-6,w,mh-6,[],lb,V,line=ln,lab2=l2)
            YY=lambda p:my-6+(mh-6)-6-p*(mh-18)/100
            s+=R(x+w*z[0]/100,YY(z[3]),w*(z[1]-z[0])/100-2,YY(z[2])-YY(z[3]),Zp,Zp,.8,op=.3)
            s+=L(x+w*.1,YY(34 if j==0 else 18),x+w*.68,YY(34 if j==0 else 18),Zr,1.1,'3 2')+C(x+w*extra[0]/100,YY(extra[1]),4,s=Zr if j==0 else V,sw=1.4)
        s+=mini(mx+2*(w+g),my-6,w,mh-6,[(74,78,56,60),(60,64,42,46),(46,50,10,40),(40,56,14,52),(52,76,50,74)],'Rejection',V,[(2,4,10,40,Zp)],pad=6,lab2='wick zone')
        s+=mini(mx+3*(w+g),my-6,w,mh-6,[(34,36,14,18),(18,56,16,54),(54,56,40,44),(44,46,28,32),(32,74,30,72),(72,92,70,90)],'Propulsion',V,[(0,5,14,36,Zp),(3,5,28,46,Zg)],pad=5,lab2='taps a prior block')
s+=T(750,1002,'Conceptual geometry. Patterns do not prove institutional orders.',9.5,500,SLATE,a='end')
s+=T(44,1002,'Hollow candle = up close  ·  Filled candle = down close',9.5,500,SLATE)
s+=footer(5,V,['Log 30 FVGs and 20 order blocks, failures included.','Fix every boundary rule before marking the chart.'],15,range(11,16))
pages.append(page(5,s))
# ---------- 6 DAY 4
O,OD=MOD['amber']['text'],MOD['amber']['band']
s=band(OD,'04','The Context Behind Price','Time, Valuation & Market Delivery','Advanced','Days 01–03')
card=lambda x,y,w,h,c:R(x,y,w,h,'#fff',c,1.1,6)
s+=card(44,186,346,250,O)+card(404,186,346,250,O)
s+=T(56,204,'PRICE LOCATION',8.5,600,GOLD if 0 else '#8A6A10','Plex',ls=1)+T(416,204,'TIMEFRAME HIERARCHY',8.5,600,'#8A6A10','Plex',ls=1)
s+=G(16,56,212,322,O,rh=19)+G(17,416,212,322,O,rh=19)
# range gauge
gx,gy,gw,gh=272,262,104,160
s+=R(gx,gy,gw,gh/2,RED,op=.13)+R(gx,gy+gh/2,gw,gh/2,'#15803D',op=.14)+R(gx,gy+gh*.62,gw,gh*.17,GOLD,op=.4)
for f,l in((0,'Range high'),(.5,'Equilibrium 50%'),(1,'Range low')): s+=L(gx,gy+gh*f,gx+gw,gy+gh*f,NAVY,1.3)
s+=T(gx+gw/2,gy+28,'PREMIUM',11,800,RED,a='middle')+T(gx+gw/2,gy+gh/2-5,'50% equilibrium',9,600,NAVY,a='middle')+T(gx+gw/2,gy+gh*.735,'OTE 62–79%',9.5,700,'#6B4E08',a='middle')+T(gx+gw/2,gy+gh-10,'DISCOUNT',11,800,'#15803D',a='middle')+T(gx+gw/2,gy-5,'Up-leg example',8.8,600,SLATE,a='middle')
# TF funnel
for i,(a,b,w) in enumerate((('D1 / H4','Context',114),('H1','Framework',96),('M15','Setup',78),('M5 / M1','Trigger',62))):
    y=258+i*42;x=681-w/2;s+=f'<polygon points="{x},{y} {x+w},{y} {x+w-9},{y+34} {x+9},{y+34}" fill="{["#6B3206","#8F4207","#B45309","#C9741F"][i]}"/>'+T(681,y+15,a,10.5,600,'#fff','Plex','middle')+T(681,y+28,b,9.5,600,CHAMP,a='middle')
# sessions
s+=card(44,448,706,262,O)+T(56,466,'TRADING SESSIONS',8.5,600,'#8A6A10','Plex',ls=1)+T(738,466,'INDIA STANDARD TIME · 24-HOUR CLOCK',8.5,600,SLATE,'Plex','end',.6)
t,e,p,it=D[18];s+=badge(69,488,18,O)+T(90,492,t[0],13.5,800,O)+T(300,492,'after 01 · 02 · 07',8.8,500,SLATE,'Plex')+ev(738,487,e)
tx,tw=132,588
def tm(h): return tx+((h-5)%24)*tw/24
for h in range(5,30,3):
    x=tx+(h-5)*tw/24;s+=L(x,508,x,618,'#DDD6C4',.8)+T(x,518 if 0 else 630,f'{h%24:02d}:00',8.8,500,SLATE,'Plex','middle')
def row(y,lab,sub,lo,ny,am,pm,us,br):
    z=T(56,y+18,lab,11,800,INK)+T(56,y+31,sub,8.8,600,SLATE)
    def bar(a,b,yy,c,n):
        x=tx+(a-5)*tw/24;w=(b-a)*tw/24;return R(x,yy,w,13,c,r=2)+T(x+6,yy+10,n,9.2,700,'#fff')
    z+=bar(5.5,14.5,y,'#64748B','Asia (Tokyo hours)')+bar(lo,lo+9,y+14.5,O,'London')+bar(ny,ny+9,y+29,NAVY,'')+T(tx+(lo+9-5)*tw/24+8,y+39,'New York',9.2,700,'#fff')
    ov=tx+(ny-5)*tw/24;z+=R(ov,y+13,(lo+9-ny)*tw/24,30.5,s=GOLD,sw=1.8,r=2)
    for h,c,l in((am,GOLD,'AM'),(pm,GOLD,'PM'),):
        x=tx+(h-5)*tw/24;z+=f'<polygon points="{x},{y+16} {x+5},{y+21} {x},{y+26} {x-5},{y+21}" fill="{GOLD}" stroke="#fff" stroke-width=".8"/>'
    x=tx+(us-5)*tw/24;z+=C(x,y+35.5,4.2,RED,'#fff',1)
    z+=R(tx+(br-5)*tw/24,y+29,tw/24,13,'#fff',RED,1.2,1)
    return z
s+=row(506,'Winter','UK GMT · US EST',13.5,18.5,16,20.5,19,27.5)+row(562,'Summer','UK BST · US EDT',12.5,17.5,15,19.5,18,26.5)
lx=56;ly=647
s+=f'<polygon points="{lx+5},{ly-9} {lx+10},{ly-4} {lx+5},{ly+1} {lx},{ly-4}" fill="{GOLD}"/>'+T(lx+15,ly,'LBMA auctions',9.2,600,SLATE)+C(lx+100,ly-4,4,RED)+T(lx+108,ly,'08:30 ET US data',9.2,600,SLATE)+R(lx+200,ly-10,11,11,'#fff',RED,1.2)+T(lx+216,ly,'COMEX break',9.2,600,SLATE)+R(lx+292,ly-10,11,11,s=GOLD,sw=1.8)+T(lx+308,ly,'Overlap',9.2,600,SLATE)
s+=T(738,ly,'2027 mixed-clock weeks: 14–28 Mar, 31 Oct–7 Nov',9.2,700,RED,a='end')
for c in range(4): s+=tree(69+c*172,668,it[c*3:c*3+3],O,17.5,11.2)
# 19 / 20
s+=card(44,722,346,278,O)+card(404,722,346,278,O)
s+=T(56,740,'PRACTITIONER DELIVERY MODEL',8.5,600,'#8A6A10','Plex',ls=1)+T(416,740,'MACRO ENVIRONMENT',8.5,600,'#8A6A10','Plex',ls=1)
s+=G(19,56,748,322,O,rh=20.5)+G(20,416,748,322,O,rh=18)
ax,ay,aw,ah=246,806,134,150
s+=R(ax,ay,aw,ah,IVORY,'#DDD6C4',.8,3)
s+=R(ax+4,ay+64,44,30,'#64748B',op=.18)+PL([(ax+a,ay+b) for a,b in[(6,78),(14,68),(22,90),(30,70),(38,88),(46,76),(62,122),(74,96),(82,104),(100,50),(108,62),(126,18)]],NAVY,1.9)
s+=L(ax+4,ay+78,ax+aw-4,ay+78,GOLD,1,'3 2')+T(ax+aw-6,ay+90,'open',8.8,600,'#8A6A10',a='end')
s+=T(ax+26,ay+58,'A',13,800,'#64748B',a='middle')+T(ax+62,ay+138,'M',13,800,RED,a='middle')+T(ax+92,ay+34,'D',13,800,'#15803D',a='middle')
s+=T(ax+aw/2,ay+ah+14,'Bullish AMD, conceptual',9.2,600,SLATE,a='middle')+T(ax+aw/2,ay+ah+27,'Many days do not fit',9.2,600,RED,a='middle')
mx,my=680,898
for i,(a,yy) in enumerate((('Real yields',816),('US dollar',846),('Events',950),('Demand',980))):
    s+=R(mx-42,yy-10.5,84,21,OD,r=10)+T(mx,yy+4,a,10.5,700,'#fff',a='middle')
s+=C(mx,my,23,GOLD,OD,1.4)+T(mx,my+4,'Gold',12.5,700,NAVY,'Playfair','middle')
for yy in(816,846,950,980): s+=L(mx+42,yy,mx+54,yy,OD,1.4)
s+=L(mx+54,816,mx+54,980,OD,1.4)+L(mx+54,my,mx+25,my,OD,1.4,arrow=True)
s+=T(mx-28,my+1,'regime-',8.6,600,RED,a='end')+T(mx-28,my+12,'dependent',8.6,600,RED,a='end')
s+=footer(6,O,['Build ten top-down sheets: range, sessions, events.','Recheck IST times whenever UK or US clocks change.'],20,range(16,21))
pages.append(page(6,s))
# ---------- 7 DAY 5
E_,ED=MOD['green']['text'],MOD['green']['band']
s=band(ED,'05','The Architecture of Execution','From Market Context to Trade Qualification','Advanced','Days 01–04')
st=['Context','Setup','Confirmation','Risk Check','Simulated','Execution']
qs=['Bias clear?','Model fits?','Closed signal?','Limits met?']
s+=T(44,196,'QUALIFICATION PATHWAY',9,600,ED,'Plex',ls=1)
for i,n in enumerate(['Context','Setup','Confirmation','Risk Check']):
    x=44+i*142;s+=f'<polygon points="{x},{206} {x+104},{206} {x+115},{228} {x+104},{250} {x},{250}" fill="{E_}"/>'+T(x+53,225,n,12.5,800,'#fff',a='middle')+T(x+53,240,qs[i],10,600,'#DDF0E2',a='middle')
    s+=T(x+129,220,'yes',8.8,600,E_,'Plex','middle')+L(x+117,228,x+140,228,E_,1.6,arrow=True)
    s+=L(x+58,250,x+58,270,RED,1.4,arrow=True)+T(x+64,264,'no',8.8,600,RED,'Plex')
s+=R(612,206,138,44,NAVY,GOLD,1.4,4)+T(681,225,'Simulated',12.5,800,GOLD,a='middle')+T(681,240,'Execution',12.5,800,GOLD,a='middle')
s+=R(44,271,556,22,RED,r=3)+T(322,286,'NO TRADE   ·   stand aside, log the reason, wait for the next session',11,700,'#fff',a='middle')
def wide(n,y,h,cols,stage,rh=19.5):
    t,e,p,it=D[n];z=card(44,y,706,h,E_)+badge(69,y+22,n,E_)+T(90,y+27,t[0],14,800,E_)+T(90,y+41,'after '+' · '.join(p),8.8,500,SLATE,'Plex')+ev(738,y+20,e)+T(738-len(e)*16-8,y+24,stage,8.8,600,'#8A6A10','Plex','end',.8)
    per=math.ceil(len(it)/cols)
    for c in range(cols): z+=tree(69+c*(676/cols),y+63,it[c*per:(c+1)*per],E_,rh)
    return z
s+=wide(21,306,118,3,'CONTEXT')
s+=P('M397 424V438',E_,2)+P('M217 452V438H577V452',E_,2)+head(217,440,217,456,E_)+head(577,440,577,456,E_)
s+=R(337,428,120,20,IVORY,E_,1.2,10)+T(397,442,'which condition?',10,700,E_,a='middle')
s+=card(44,457,346,248,E_)+card(404,457,346,248,E_)
s+=T(56,475,'SETUP · LEVEL SWEPT',8.6,600,'#8A6A10','Plex',ls=.8)+T(416,475,'SETUP · TREND INTACT',8.6,600,'#8A6A10','Plex',ls=.8)
s+=G(22,56,484,322,E_,rh=19.5)+G(23,416,484,322,E_,rh=19.5)
def sch(x,pts,zone,stop,tgt,marks):
    y=528;w=134;h=150;z=R(x,y,w,h,IVORY,'#DDD6C4',.8,3)
    z+=R(x+zone[0],y+zone[1],zone[2],zone[3],V,V,.7,op=.25)
    z+=L(x+6,y+stop,x+w-6,y+stop,RED,1.3,'4 2')+T(x+w-6,y+stop+11,'Stop',9.2,700,RED,a='end')+L(x+6,y+tgt,x+w-6,y+tgt,E_,1.3,'4 2')+T(x+8,y+tgt-4,'Target pool',9.2,700,E_)
    z+=PL([(x+a,y+b) for a,b in pts],NAVY,1.9)
    for a,b,l,dx,dy in marks: z+=C(x+a,y+b,7,'#fff',NAVY,1.2)+T(x+a,y+b+3.4,l,9,700,NAVY,a='middle')
    return z
s+=sch(248,[(6,48),(22,84),(34,62),(50,128),(62,96),(78,42),(94,80),(128,20)],(68,70,56,18),134,20,[(50,121,'1',0,0),(72,56,'2',0,0),(94,82,'3',0,0)])
s+=sch(608,[(6,132),(30,72),(44,92),(72,36),(94,84),(128,20)],(82,76,44,18),112,20,[(56,64,'1',0,0),(94,86,'2',0,0),(112,50,'3',0,0)])
s+=T(315,692,'1 sweep · 2 shift · 3 retrace',9.4,600,SLATE,a='middle')+T(675,692,'1 BOS · 2 pullback · 3 resume',9.4,600,SLATE,a='middle')
s+=P('M217 705V719H577V705',E_,2)+L(397,719,397,734,E_,2,arrow=True)
s+=wide(24,735,118,3,'OPTIONAL MODEL FILTERS')
s+=L(397,853,397,866,E_,2,arrow=True)
s+=wide(25,867,130,3,'CONFIRMATION, RISK, ORDER',18.5)
s+=footer(7,E_,['Sort 20 past setups: reversal, continuation, no trade.','Write a full order ticket for each one that qualifies.'],25,range(21,26))
pages.append(page(7,s))
# ---------- 8 DAY 6
N='#1E2F4D'
s=band(NAVY,'06','The Professional Trading System','Risk, Validation & Performance Architecture','Advanced Professional Competencies','Days 01–05')
s+=card(44,184,346,284,N)+card(404,184,346,284,N)+card(44,718,346,284,N)+card(404,718,346,284,N)
G4='#8A6A10'
for x,y,l in((56,201,'CAPITAL PROTECTION'),(416,201,'TRADE MANAGEMENT'),(56,735,'STATISTICAL VALIDATION'),(416,735,'BEHAVIORAL DISCIPLINE')): s+=T(x,y,l,8.5,600,G4,'Plex',ls=1)
s+=G(26,56,209,322,N,rh=18.4)+G(27,416,209,322,N,rh=20.4)+G(28,56,743,322,N,rh=18.4)+G(29,416,743,322,N,rh=20.4)
# 26 formula
fx=322
s+=R(264,266,116,30,RED,r=4)+T(fx,285,'Cash at risk',11,700,'#fff',a='middle')+T(fx,313,'divided by',9.5,600,SLATE,a='middle')+R(264,320,116,30,N,r=4)+T(fx,339,'Stop × contract',11,700,'#fff',a='middle')+L(fx,352,fx,366,GOLD,2,arrow=True)+R(264,368,116,30,GOLD,r=4)+T(fx,387,'Position size',11.5,800,NAVY,a='middle')+T(fx,414,'USD account; add costs',9,600,SLATE,a='middle')+T(fx,427,'and round down',9,600,SLATE,a='middle')
# 27 R ladder
rx=628
for i,(l,c) in enumerate((('+3R',E_),('+2R',E_),('+1R',E_),('Entry',N),('–1R',RED))):
    y=274+i*34;s+=L(rx,y,rx+66,y,c,2 if l in('Entry','–1R') else 1.3,'' if l in('Entry','–1R') else '4 3')+T(rx+72,y+4,l,11,600,c,'Plex')
s+=R(rx,274,66,102,E_,op=.12)+R(rx,376,66,34,RED,op=.15)+T(rx+48,434,'R = initial risk',9.4,600,SLATE,a='middle')
# 28 split
for i,(l,a,h,c) in enumerate((('Develop','older data',70,N),('Validate','unseen',38,'#5B7299'),('Final test','untouched',38,GOLD))):
    y=800+[0,74,116][i];s+=R(270,y,106,h,c,r=3)+T(323,y+h/2+(0),l,11,700,NAVY if c==GOLD else '#fff',a='middle')+T(323,y+h/2+12,a,9,600,NAVY if c==GOLD else '#fff',a='middle')
s+=L(260,802,260,952,SLATE,1.4,arrow=True)+T(323,970,'time order kept',9.4,600,SLATE,a='middle')
# 29 matrix (process/outcome)
qx,qy,qc=646,832,46
for i,(a,b,c,tc) in enumerate((('Good','win',E_,'#fff'),('Good','loss','#5E9E73','#fff'),('Lucky','win','#D98A8F',NAVY),('Bad','loss',RED,'#fff'))):
    x=qx+(i%2)*(qc+3);y=qy+(i//2)*(qc+3);s+=R(x,y,qc,qc,c,r=3)+T(x+qc/2,y+21,a,10.5,700,tc,a='middle')+T(x+qc/2,y+34,b,10.5,700,tc,a='middle')
s+=T(qx+47,qy-18,'Rules followed: top',8.8,600,SLATE,a='middle')+T(qx+47,qy-7,'Rules broken: bottom',8.8,600,SLATE,a='middle')
s+=T(qx+47,qy+110,'Judge the process,',9.4,600,SLATE,a='middle')+T(qx+47,qy+122,'then the result',9.4,600,SLATE,a='middle')
# centre 30
for x,y1,y2 in((217,468,480),(577,468,480),(217,718,706),(577,718,706)): s+=L(x,y1,x,y2,GOLD,2.4)
s+=R(44,480,706,226,NAVY,GOLD,1.6,6)
t,e,p,it=D[30]
s+=C(69,502,14,GOLD)+T(69,506,'30',11.5,600,NAVY,'Plex','middle')+T(92,507,t[0],15.5,800,GOLD)+T(738-44,506,'after 01–29',8.8,500,CHAMP,'Plex','end')+ev(738,502,e)
s+=tree(66,546,it[:6],GOLD,27.5,11.5,IVORY,NAVY)+tree(552,546,it[6:],GOLD,34,11.5,IVORY,NAVY)
cx,cy,rx_,ry_=392,612,98,68
lp=[('Trading','Rules'),('Risk','Controls'),('Simulated','Execution'),('Performance','Measurement'),('System','Review')]
ang=[-math.pi/2+i*2*math.pi/5 for i in range(5)]
pt=lambda a:(cx+rx_*math.cos(a),cy+ry_*math.sin(a))
for i in range(5):
    a0,a1=ang[i]+.42,ang[i]+2*math.pi/5-.42
    A_=[pt(a0+(a1-a0)*k/10) for k in range(11)];s+=PL(A_,GOLD,2)+head(*A_[-3],*A_[-1],GOLD,8)
for (a,b),g in zip(lp,ang):
    x,y=pt(g);s+=R(x-41,y-17,82,34,OBS,GOLD,1.2,17)+T(x,y-2,a,10,700,IVORY,a='middle')+T(x,y+10,b,10,700,IVORY,a='middle')
s+=T(cx,cy+2,'Feedback',15,500,CHAMP,'Playfair','middle',it=True)+T(cx,cy+19,'loop',15,500,CHAMP,'Playfair','middle',it=True)
s+=footer(8,N,["Verify your broker's contract size, then size 20 trades.",'Draft version 1.0 of your trading rulebook.'],30,range(26,31))
pages.append(page(8,s))
# ---------- 9
s=band(OBS,'07–10','From Knowledge to Mastery','The Practical Training Laboratory','Applied practice','Days 01–06, all 30 topics',motif=False,right='DAYS')
mods=[('07','Chart Intelligence','Historical Chart Annotation','Recognition',B,['Market structure','Liquidity mapping','Structural transitions','Displacement','FVG and order blocks','Dealing ranges','Session context']),
('08','Strategy Validation','Quantitative Backtesting','Application',V,['Historical data','Objective setup rules','Entry and exit criteria','Transaction costs','Trade observations','Expectancy','Drawdown','Validation planning']),
('09','Execution Discipline','Forward Simulation','Validation',O,['Market preparation','Directional bias','Setup qualification','Position sizing','Simulated execution','Trade management','Rule adherence','Trading journal']),
('10','Competency Assessment','Personal Trading Rulebook','Consistency',E_,['Theory assessment','Unseen-chart identification','Setup classification','Risk calculations','Backtest review','Execution discipline','Personal trading rules'])]
base=746;ch=332
for i,(d,a,b,st,c,it) in enumerate(mods):
    x=44+i*178.5;w=170.5;y=352-i*48
    s+=R(x,y+ch,w,base-y-ch,c,op=1)+R(x,y,w,ch,'#fff',c,1.4)+R(x,y,w,82,c)
    s+=T(x+12,y+32,d,28,700,CHAMP,'Playfair')+T(x+w-12,y+22,'DAY',9,600,CHAMP,'Plex','end',1)
    s+=T(x+12,y+53,a,11.9,800,'#fff')+T(x+12,y+70,b,10.6,600,CHAMP)
    for j,k in enumerate(it): s+=R(x+12,y+97+j*28,13,13,'#fff',c,1.3,2)+(T(x+33,y+108+j*28,k,11.5,600) if k!='Unseen-chart identification' else T(x+33,y+103+j*28,'Unseen-chart',11.5,600)+T(x+33,y+116+j*28,'identification',11.5,600))
    s+=T(x+w/2,base-22,st,17,700,'#fff','Playfair','middle')
    if i<3: s+=P(f'M{x+w/2} {y-8}C{x+w/2} {y-34} {x+w-6} {y-34} {x+w+4} {y-34}',GOLD,2.2)+head(x+w-6,y-34,x+w+7,y-34,GOLD,7)
s+=T(44,204,'Climb one step at a time.',17,500,NAVY,'Playfair',it=True)+T(44,222,'Each day uses the output of the last.',11,600,SLATE)
s+=T(44,780,'FINAL COMPETENCY CHECK',9.5,600,NAVY,'Plex',ls=1)
fc=['Verify any XAUUSD contract','Convert session times to IST','Label structure by written rules','Separate sweep from run','State evidence grade A, B or C','Size a position without error','Test without look-ahead bias','Name every no-trade condition']
for i,k in enumerate(fc):
    x=44+(i//4)*196;y=804+(i%4)*27;s+=R(x,y,13,13,'#fff',NAVY,1.3,2)+T(x+20,y+11,k,11,600)
s+=T(462,780,'30-TOPIC TRACKER',9.5,600,NAVY,'Plex',ls=1)
for i in range(30):
    x=462+(i%10)*29.2;y=802+(i//10)*36;c=M[i//5][0];s+=R(x,y,25,28,'#fff',c,1.4,3)+T(x+12.5,y+18,f'{i+1:02d}',10,600,c,'Plex','middle')
s+=R(44,928,706,66,NAVY,r=5)+R(44,928,5,66,GOLD)
s+=T(64,954,'A pilot test is practice, not proof.',17,700,GOLD,'Playfair')
s+=T(64,976,'Four practical days and a short backtest cannot establish a reliable edge. Keep testing on new data before any live decision.',10.6,600,IVORY)
s+=L(44,1012,750,1012,GOLD,.8)
s+=T(44,1031,'YOUR FOUR DELIVERABLES',8.5,600,NAVY,'Plex',ls=.8)
for i,k in enumerate(('Annotated charts','Pilot backtest report','Simulation journal','Rulebook version 1.0')): s+=R(44+i*180,1044,13,13,'#fff',mods[i][4],1.3,2)+T(64+i*180,1055,k,11.5,700,mods[i][4])
s+=pn(9);pages.append(page(9,s))
# ---------- 10
s=R(24,24,W-48,H-48,s=GOLD,sw=1.2)+R(30,30,W-60,H-60,s=GOLD,sw=.5,op=.6)
for i in range(6): s+=C(397,-40,260+i*46,s=GOLD,sw=.5,op=.22)
s+=T(397,92,'The Golden Code of Trading',40,700,GOLD,'Playfair','middle')+T(397,122,'Five Principles. One Professional Standard.',17,500,CHAMP,'Playfair','middle',it=True)
s+=L(327,142,467,142,GOLD,.8)+R(393.5,138.5,7,7,GOLD)
g5=[('Capital First','Protect your capital before pursuing opportunity.'),('Evidence over Belief','Trade a tested edge, not an attractive pattern.'),('System over Impulse','Follow predefined rules and risk limits.'),('Discipline over Emotion','Never allow fear, greed or revenge to control execution.'),('Progress through Measurement','Record, evaluate and improve through evidence.')]
def icon(i,x,y):
    if i==0:return P(f'M{x} {y-19}L{x+16} {y-12}V{y+2}C{x+16} {y+12} {x+6} {y+18} {x} {y+21}C{x-6} {y+18} {x-16} {y+12} {x-16} {y+2}V{y-12}Z',GOLD,1.6)+L(x,y-10,x,y+12,GOLD,1.4)
    if i==1:return ''.join(R(x-18+k*13,y+16-h,9,h,s=GOLD,sw=1.5) for k,h in enumerate((12,22,34)))
    if i==2:return ''.join(R(x-17,y-17+k*13,8,8,s=GOLD,sw=1.4)+L(x-4,y-13+k*13,x+18,y-13+k*13,GOLD,1.5) for k in range(3))
    if i==3:return L(x,y-17,x,y+18,GOLD,1.5)+L(x-18,y-11,x+18,y-11,GOLD,1.5)+P(f'M{x-25} {y+5}L{x-18} {y-11}L{x-11} {y+5}A7 6 0 0 1 {x-25} {y+5}Z',GOLD,1.4)+P(f'M{x+11} {y+5}L{x+18} {y-11}L{x+25} {y+5}A7 6 0 0 1 {x+11} {y+5}Z',GOLD,1.4)+L(x-9,y+18,x+9,y+18,GOLD,1.5)
    return PL([(x-19,y+14),(x-8,y+1),(x+2,y+8),(x+18,y-14)],GOLD,1.8)+head(x+2,y+8,x+19,y-15,GOLD,7)
s+=L(105,170,105,640,GOLD,1,op=.6)
for i,(a,b) in enumerate(g5):
    y=164+i*98;s+=R(60,y,674,84,OBS,GOLD,.9,5)+R(60,y,90,84,'#16233A',GOLD,.9,5)+T(105,y+56,f'{i+1:02d}',36,700,GOLD,'Playfair','middle')
    s+=T(174,y+38,a,22,700,CHAMP,'Playfair')+T(174,y+61,b,13,500,IVORY)+icon(i,690,y+42)
y=668
s+=T(397,y+16,"THE TRADER'S COMMITMENT",11,600,GOLD,'Plex','middle',2.4)
for i,l in enumerate(('“I commit to protecting capital, respecting risk, following my','trading system and improving through continuous learning','and objective evidence.”')): s+=T(397,y+47+i*24,l,18,500,IVORY,'Playfair','middle',it=True)
s+=L(257,y+146,537,y+146,GOLD,.7)+T(397,y+134,'Satender Kumar',22,500,GOLD,'Playfair','middle',it=True)
s+=T(397,856,'MASTER THE PROCESS.  PROTECT THE CAPITAL.',19,700,GOLD,'Playfair','middle',.6)+T(397,881,'RESPECT THE MARKET.',19,700,GOLD,'Playfair','middle',.6)
s+=L(60,902,734,902,GOLD,.6)+T(60,920,'SOURCES',9,600,GOLD,'Plex',ls=1.4)
src=[('CME Group: COMEX gold futures specifications','https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html'),
('LBMA: LBMA Gold Price auctions','https://www.lbma.org.uk/prices-and-data/lbma-gold-price/lbma-gold-price'),
('World Gold Council: Gold market size and structure','https://www.gold.org/goldhub/research/market-primer/gold-market-primer-market-size-and-structure'),
('CFTC: Commitments of Traders, disaggregated notes','https://www.cftc.gov/MarketReports/CommitmentsofTraders/DisaggregatedExplanatoryNotes/index.htm'),
('Chicago Fed (2021): What Drives Gold Prices?','https://www.chicagofed.org/publications/chicago-fed-letter/2021/464'),
('FRED: 10-year real Treasury yield (DFII10)','https://fred.stlouisfed.org/series/DFII10'),
('Osler (2002): Stop-Loss Orders and Price Cascades','https://www.newyorkfed.org/research/staff_reports/sr150'),
('Bailey et al. (2017): Probability of Backtest Overfitting','https://escholarship.org/uc/item/4w1110bb'),
('Babayans (2026): Is There Timing in Smart Money?','https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7608245'),
('Huddleston (2022): ICT Mentorship, Episode 6','https://www.youtube.com/watch?v=Bkt8B3kLATQ')]
links=''
for i,(a,u) in enumerate(src):
    x=60+(i//5)*346;yy=937+(i%5)*17;s+=C(x+3,yy-3.5,1.8,GOLD)+T(x+11,yy,a,10.4,500,CHAMP);links+=A(x,yy-12,330,16,u,a)
s+=T(60,1024,'Full bibliography: 01-research/verified-sources.md in the project repository',9.6,500,CHAMP);links+=A(60,1013,420,15,'https://github.com/SatenderKumar3024/XAUUSD-SMC-Mastery/blob/main/01-research/verified-sources.md','Full bibliography')
s+=T(397,1043,'Smart Money Concepts are practitioner frameworks, not proof of institutional intent. Education only; no result is guaranteed.',9.2,500,'#B8C0CC',a='middle')
s+=T(397,1066,'10',10.5,600,CHAMP,'Plex','middle')+L(362,1062,382,1062,GOLD,.8)+L(412,1062,432,1062,GOLD,.8)
pages.append(page(10,s,links,bg=NAVY))

"""One teaching diagram per topic (d1 to d30). All prices are invented examples."""
from primitives import *
V='#7C3AED';E_='#15803D';B='#2563EB';O='#B45309';K='#0F766E';N='#1E2F4D'
W2,H2=706,264
t=lambda x,y,s,z=13,c=INK,a='middle',w=700:T(x,y,s,z,w,c,a=a)
def box(x,y,w,h,c,a,b='',tc='#fff',z=14,s='none'):
    return R(x,y,w,h,c,s,1.4,6)+(t(x+w/2,y+h/2-3,a,z,tc)+t(x+w/2,y+h/2+15,b,12,tc,w=600) if b else t(x+w/2,y+h/2+5,a,z,tc))
def panel(x,w,title,c,h=204,y=26): return R(x,y,w,h,IVORY,'#DDD6C4',1,5)+t(x+w/2,y+h+22,title,14,c)
def dash(x0,x1,y,c,w=1.6): return L(x0,y,x1,y,c,w,'6 4')
def cd(x0,st,cs,y0=20,y1=232,w=20,col=INK):
    Y=lambda p:y1-(y1-y0)*p/100
    return ''.join(candle(x0+i*st,*k,w,Y,col=col) for i,k in enumerate(cs)),Y
def num(x,y,n,c=NAVY): return C(x,y,12,c,'#fff',2)+t(x,y+5,str(n),13,'#fff')
def d1(c):
    s=''
    for i,(a,b) in enumerate((('London','dealers trade directly'),('New York','COMEX futures'),('Shanghai','Chinese gold market'))):
        y=22+i*78;s+=box(20,y,190,60,c,a,b)+P(f'M210 {y+30}C250 {y+30} 250 130 288 130',GOLD,2.4)
    s+=head(280,130,291,130,GOLD,8)+C(346,130,54,NAVY,GOLD,2.4)+T(346,127,'Gold',21,700,GOLD,'Playfair','middle')+t(346,147,'price',13,IVORY)
    return s+L(401,130,436,130,GOLD,2.4,arrow=True)+box(438,100,110,60,'#fff','Broker','adds a spread',INK,s=c)+L(549,130,580,130,GOLD,2.4,arrow=True)+box(582,100,110,60,GOLD,'Your chart','XAUUSD',NAVY)
def d2(c):
    s=''
    for i,(p,q) in enumerate((('3000.30',120),('3000.20',170),('3000.10',90))): y=20+i*32;s+=R(180,y,q,25,RED,op=.25)+T(168,y+18,p,13,600,RED,'Plex','end')
    for i,(p,q) in enumerate((('3000.00',110),('2999.90',150),('2999.80',200))): y=152+i*32;s+=R(180,y,q,25,E_,op=.25)+T(168,y+18,p,13,600,E_,'Plex','end')
    s+=R(180,117,200,30,GOLD,r=4)+t(280,137,'Spread = $0.10',13.5,NAVY)
    s+=t(400,53,'People waiting to sell',13.5,RED,'start')+t(400,102,'Lowest seller = the ask',12.5,RED,'start',600)+t(400,170,'Highest buyer = the bid',12.5,E_,'start',600)+t(400,216,'People waiting to buy',13.5,E_,'start')
    s+=box(590,68,106,44,RED,'Buy now','pay ask',z=13)+box(590,152,106,44,E_,'Sell now','get bid',z=13)
    return s+t(280,258,'Example prices only',11.5,SLATE,w=600)
def d3(c):
    s=''
    for i,(n,p,q) in enumerate((('Up',[(10,180),(50,110),(80,145),(125,70),(155,105),(205,30)],E_),('Down',[(10,30),(50,105),(80,70),(125,145),(155,110),(205,185)],RED),('Range',[(10,110),(40,50),(80,160),(118,52),(158,160),(205,95)],O))):
        x=10+i*235;s+=panel(x,215,n,q)
        if i==2:s+=dash(x+12,x+203,77,O)+dash(x+12,x+203,186,O)
        pt=[(x+a,26+b) for a,b in p];s+=PL(pt,NAVY,2.6)+''.join(C(*k,5,GOLD,NAVY,1.4) for k in pt[1:-1])
    return s
def d4(c):
    big=[(40,220),(300,60),(430,140),(660,24)]
    sm=[(40,220),(100,150),(130,180),(200,104),(225,130),(300,60),(330,102),(350,86),(395,142),(408,122),(430,140),(490,86),(515,108),(590,46),(612,66),(660,24)]
    s=PL(big,GOLD,13,op=.45)+PL(sm,NAVY,2.4)
    s+=t(155,84,'Big move up',14,'#8A6A10')+C(430,140,8,s=RED,sw=2.4)+dash(430,690,140,RED)+t(560,160,'Protected low: must hold',13,RED)
    return s+t(372,60,'Small waves',13,NAVY,'start')+t(330,176,'This dip is only a pullback',13.5,c)+L(360,162,372,126,c,1.6,arrow=True)+t(353,250,'Thick gold = big structure     Thin navy = small waves inside it',12.5,SLATE,w=600)
def d5(c):
    p=[(20,220),(110,140),(165,180),(275,80),(335,130),(420,30),(505,166),(560,112),(670,226)]
    s=PL(p,NAVY,2.8)+dash(110,222,140,E_)+dash(275,380,80,E_)+dash(335,484,130,RED)
    s+=t(168,131,'BOS',14,E_)+t(323,71,'BOS',14,E_)+t(428,122,'CHoCH',14,RED)
    return s+''.join(C(*k,5,GOLD,NAVY,1.4) for k in p[1:-1])+t(100,40,'Trend continues',14,E_)+t(600,40,'First warning',14,RED)+t(600,60,'the last higher low broke',12.5,SLATE,w=600)
def d6(c):
    s=R(20,14,666,52,B,op=.13)+R(20,196,666,52,O,op=.15)+t(36,45,'BUY-SIDE: likely buy orders above old highs',13.5,B,'start')+t(36,227,'SELL-SIDE: likely sell orders below old lows',13.5,O,'start')
    p=[(30,130),(120,68),(190,150),(260,110),(340,194),(430,100),(480,140),(570,69),(640,130)]
    return s+PL(p,NAVY,2.6)+''.join(C(*p[i],6,s=q,sw=2.2) for i,q in((1,B),(7,B),(4,O)))+t(655,150,'Price now',12.5,INK,'end')
def d7(c):
    s=PL([(20,150),(70,60),(120,130),(170,62),(230,170),(290,120),(350,206),(420,130),(470,150)],NAVY,2.6)
    for y,l,q in((30,'Previous day high',B),(61,'Equal highs',K),(120,'Round number, such as 3000',SLATE),(212,'Previous day low',O)): s+=dash(20,490,y,q)+t(500,y+5,l,13.5,q,'start')
    return s+t(255,252,'Four useful lines. No more.',14,c)
def d8(c):
    s=R(130,40,400,176,K,K,2,4,op=1).replace(f'fill="{K}"','fill="#E6F2F0"')
    s+=t(330,30,'Top edge: external target',13.5,B)+t(330,238,'Bottom edge: external target',13.5,O)
    p=[(140,214),(220,100),(255,140),(350,42),(420,170),(455,130),(520,160)]
    s+=R(222,112,60,24,V,op=.25)+PL(p,NAVY,2.6)+C(420,170,7,s=K,sw=2.2)+t(420,194,'small swing',12.5,K)+t(300,130,'gap',12.5,V,'start')
    return s+t(618,124,'Inside the box',13.5,c)+t(618,142,'= internal',13.5,c)
def d9(c):
    s=panel(10,335,'Sweep: closes back inside',c)+panel(361,335,'Run: stays outside',E_)
    a,Y=cd(50,42,[(20,42,14,38),(38,58,32,54),(54,62,40,46),(46,90,40,52),(54,58,34,36),(36,40,18,22)],36,222)
    s+=a+dash(22,332,Y(64),B,2)+t(60,Y(64)-7,'Old high',13,B)+t(228,Y(90)+4,'pokes out',12.5,c,'start')
    a,Y=cd(401,42,[(20,42,14,38),(38,58,32,54),(54,62,40,46),(46,80,42,76),(76,86,68,82),(82,96,78,92)],36,222)
    return s+a+dash(373,683,Y(64),B,2)+t(411,Y(64)-7,'Old high',13,B)+t(620,Y(50),'closes above',12.5,E_)
def d10(c):
    s=R(20,180,666,42,V,op=.22)+t(34,207,'Your real zone',13.5,V,'start')
    p=[(20,150),(180,30),(250,120),(320,70),(390,150),(430,130),(500,202),(660,40)]
    s+=PL(p,NAVY,2.8)+dash(250,470,120,RED)+C(250,120,7,s=RED,sw=2.4)+t(205,146,'First small low',13,RED)+C(500,202,7,s=E_,sw=2.4)
    return s+t(400,60,'Early buyers enter here',13,RED)+L(395,66,340,84,RED,1.6,arrow=True)+t(600,168,'Then price turns',13,E_)+t(353,250,'Shown working. Often it does not.',12.5,SLATE,w=600)
def d11(c):
    s=panel(10,335,'Noise: small, overlapping',SLATE)+panel(361,335,'Displacement: big and clean',c)
    a,_=cd(50,42,[(40,56,32,48),(48,58,36,42),(42,60,34,52),(52,58,38,44),(44,62,36,50),(50,56,34,42)],36,222);s+=a
    a,Y=cd(401,42,[(14,24,8,20),(20,26,12,16),(16,54,14,52),(52,80,50,78),(78,92,75,89),(89,94,80,84)],36,222)
    return s+R(464,Y(92),126,Y(14)-Y(92),GOLD,op=.25)+a
def d12(c):
    s=''
    for x,n,cs,z in((10,'Bullish gap',[(12,30,6,26),(26,78,22,74),(74,94,52,88)],(30,52)),(361,'Bearish gap',[(88,94,70,74),(74,78,22,26),(26,48,6,12)],(48,70))):
        s+=panel(x,335,n,c);a,Y=cd(x+75,75,cs,36,222,30)
        s+=R(x+20,Y(z[1]),296,Y(z[0])-Y(z[1]),V,V,1,op=.25)+dash(x+20,x+238,Y(sum(z)/2),V,1.2)+a
        s+=t(x+276,Y(sum(z)/2)-4 if 0 else Y(sum(z)/2)+5,'THE GAP',13,V)
        for i in range(3):
            yy=[Y(cs[i][2])+18,Y(cs[i][2])+18,Y(cs[i][2])+18][i]
            s+=num(x+75+i*75+28,Y((cs[i][0]+cs[i][3])/2) if i==1 else (Y(cs[i][3])+ (0)),i+1) if i!=1 else num(x+150,Y(cs[1][1])-14 if x==10 else Y(cs[1][2])+16,2)
    return s
def d13(c):
    s=''
    for i,(n,cs,z) in enumerate((('Gap flips (IFVG)',[(14,24,8,20),(20,60,18,58),(58,78,40,74),(74,76,8,12),(12,30,6,24),(24,26,4,6)],[(0,24,40,V)]),('Gaps overlap (BPR)',[(90,94,66,70),(70,72,22,24),(24,42,10,16),(16,38,12,36),(36,84,34,82),(82,94,56,90)],[(0,42,66,RED),(1,38,56,E_)]),('Volume imbalance',[(18,52,12,42),(56,88,38,82)],[(0,42,56,V)]))):
        x=10+i*235;s+=panel(x,215,n,c);st=32 if i<2 else 80;a,Y=cd(x+(28 if i<2 else 68),st,cs,36,222,16 if i<2 else 28)
        for k,l,h,q in z:
            w=191 if i!=1 else (112 if k==0 else 100);s+=R(x+12+(91 if k else 0),Y(h),w,Y(l)-Y(h),q,q,1,op=.25)
        if i==1: s+=R(x+12,Y(56),191,Y(42)-Y(56),GOLD,'#8A6A10',1.4,op=.45)
        s+=a
    return s
def d14(c):
    a,Y=cd(60,62,[(34,50,30,46),(46,48,28,32),(32,34,14,18),(18,64,16,62),(62,86,60,84),(84,88,58,62),(62,64,30,38),(38,66,34,62),(62,80,58,78)],16,226,26)
    s=R(164,Y(34),510,Y(14)-Y(34),V,V,1,op=.22)+dash(40,280,Y(50),E_)+a
    return s+t(82,Y(50)-9,'Old high',12.5,E_)+t(184,Y(14)+20,'Last down candle',13,V)+t(222,Y(74),'Strong move',13,INK,'end')+t(400,Y(14)+20,'Price returns',13,V)+t(560,Y(22)+5,'ORDER BLOCK ZONE',12.5,V,'start' if 0 else 'middle')
def d15(c):
    s=''
    for x,n,ln,lv,m in((10,'Breaker: sweeps the low first',[(4,60),(20,34),(38,62),(56,14),(76,90),(88,62),(97,84)],34,(56,14)),(361,'Mitigation: no sweep',[(4,60),(20,18),(38,62),(56,34),(76,90),(88,62),(97,84)],18,(56,34))):
        s+=panel(x,335,n,c);X=lambda a:x+335*a/100;Y=lambda p:222-186*p/100
        s+=R(X(26),Y(66),X(97)-X(26),Y(54)-Y(66),V,V,1,op=.25)+dash(X(12),X(70),Y(lv),RED)+PL([(X(a),Y(b)) for a,b in ln],NAVY,2.6)+C(X(m[0]),Y(m[1]),8,s=RED if x==10 else E_,sw=2.4)
        s+=t(X(61),Y(m[1])+5,'lower low' if x==10 else 'higher low',12.5,RED if x==10 else E_,'start')+t(X(22),Y(71),'old ceiling, new floor?',12,V,'start',600)
    return s
def d16(c):
    s=R(120,24,440,98,RED,op=.13)+R(120,122,440,98,E_,op=.15)+R(120,24+196*.62,440,196*.17,GOLD,op=.4)
    s+=L(120,122,560,122,NAVY,2)+PL([(150,220),(230,130),(262,164),(360,24),(410,90),(436,72),(500,160)],NAVY,2.8)
    s+=t(576,78,'PREMIUM',14.5,RED,'start')+t(576,96,'upper half',12.5,RED,'start',600)+t(576,126,'50%',14,NAVY,'start')+t(576,166,'OTE 62–79%',12.5,'#6B4E08','start')+t(576,204,'DISCOUNT',14.5,E_,'start')+t(576,221,'lower half',12.5,E_,'start',600)
    return s+t(108,30,'High',13,INK,'end')+t(108,222,'Low',13,INK,'end')+t(340,250,'Example: an upward swing, then a pullback',12.5,SLATE,w=600)
def d17(c):
    s=''
    for i,(a,b,q,w,h) in enumerate((('D1 / H4','Which way?','#6B3206',200,170),('H1 / M15','Where?',O,180,130),('M5 / M1','When?','#C9741F',160,92))):
        x=[16,264,500][i];y=122-h/2;s+=R(x,y,w,h,q,r=8)+T(x+w/2,118,b,25 if i==0 else 23,700,'#fff','Playfair','middle')+T(x+w/2,144,a,14,600,CHAMP,'Plex','middle')
        if i<2:s+=L(x+w+6,122,x+w+40,122,GOLD,3,arrow=True)
    return s+t(353,248,'If two charts disagree, wait.',14,RED)
def d18(c):
    tx,tw=100,580;X=lambda h:tx+(h-5)*tw/24;s=''
    for h in range(5,30,3): s+=L(X(h),14,X(h),204,'#DDD6C4',1)+T(X(h),220,f'{h%24:02d}:00',11.5,600,SLATE,'Plex','middle')
    for y,n,sb,lo,ny in((16,'Winter','Nov–Mar',13.5,18.5),(114,'Summer','Mar–Oct',12.5,17.5)):
        s+=t(8,y+38,n,14,INK,'start')+t(8,y+54,sb,12,SLATE,'start',600)
        for a,b,yy,q,l,lx in((5.5,14.5,y,'#64748B','Asia',6),(lo,lo+9,y+28,O,'London',6),(ny,ny+9,y+56,NAVY,'New York',(lo+9-ny)*tw/24+8)): s+=R(X(a),yy,X(b)-X(a),24,q,r=3)+t(X(a)+lx,yy+17,l,12.5,'#fff','start')
        s+=R(X(ny),y+25,X(lo+9)-X(ny),58,s=GOLD,sw=3,r=3)
    return s+R(104,240,16,13,s=GOLD,sw=3)+t(128,251,'Busiest: London and New York together',12.5,INK,'start',600)+t(692,251,'All times in India (IST)',12.5,c,'end')
def d19(c):
    s=R(30,80,200,70,'#64748B',op=.16)+R(230,80,140,150,RED,op=.10)+R(370,14,310,216,E_,op=.10)
    s+=PL([(30,116),(60,92),(95,140),(130,90),(165,138),(200,96),(230,124),(290,216),(320,180),(345,200),(420,96),(455,126),(540,58),(575,80),(670,22)],NAVY,2.8)+dash(30,680,116,GOLD)
    s+=t(130,68,'1  Quiet start',14,'#475569')+t(300,72,'2  False move',14,RED)+t(500,34,'3  Real move',14,E_)+t(676,134,'daily open',12.5,'#8A6A10','end',600)
    return s+t(353,254,'The ideal picture. Many real days look different.',12.5,RED,w=600)
def d20(c):
    s=C(353,126,52,GOLD,c,2.4)+T(353,134,'Gold',24,700,NAVY,'Playfair','middle')
    for x,y,a,b,q in((14,24,'Real yields rise','often weighs on gold',RED),(14,170,'Dollar rises','often weighs on gold',RED),(502,24,'Fear rises','often supports gold',E_),(502,170,'Central banks buy','can support gold',E_)):
        s+=box(x,y,190,58,'#fff',a,b,q,s=q);X=x+190 if x<200 else x;Y=y+29;ex=310 if x<200 else 396;ey=96 if y<100 else 156;s+=L(X+(4 if x<200 else -4),Y,ex,ey,q,2,arrow=True)
    return s+t(353,232,'Often, not always',14.5,c)
def d21(c):
    s=box(253,8,200,44,NAVY,'What is my evidence?',z=14)
    for i,(a,b,d,q) in enumerate((('UP','Trend up, price in discount','Target above, no big news',E_),('NO TRADE','Mixed signals or','big news coming',SLATE),('DOWN','Trend down, price in premium','Target below, no big news',RED))):
        x=10+i*235;s+=L(353,52,x+107,84,GOLD,2.2,arrow=True)+R(x,88,215,104,'#fff',q,2,6)+R(x,88,215,34,q,r=6)+t(x+107,111,a,15,'#fff')+t(x+107,146,b,12.5,INK,w=600)+t(x+107,166,d,12.5,INK,w=600)
    return s+t(353,226,'Then write one price:',14,INK)+t(353,248,'“If gold closes past ____, I am wrong.”',15,RED)
def setup(p,z,st,tg,ms,ls,c):
    s=R(z[0],z[1],z[2],z[3],V,V,1,op=.25)+dash(20,686,tg,E_)+dash(20,686,st,RED)+PL(p,NAVY,2.8)+t(24,tg-7,'Target',13.5,E_,'start')+t(682,st+18,'Stop',13.5,RED,'end')
    for i,(x,y) in enumerate(ms): s+=num(x,y,i+1)
    for x,y,l,a in ls: s+=t(x,y,l,13.5,INK,a)
    return s
def d22(c): return setup([(30,70),(110,140),(160,90),(260,214),(320,150),(400,62),(480,134),(660,30)],(330,112,190,34),230,30,[(260,214),(362,104),(480,134),(640,42)],[(280,219,'Sweep the old low','start'),(390,54,'Strong shift','end' if 0 else 'middle'),(530,138,'Pullback','start'),(652,66,'Plan','middle')],c)+dash(80,240,140,O)+t(60,160,'Old low',12.5,O)
def d23(c): return setup([(30,210),(140,110),(190,150),(320,50),(410,132),(440,118),(680,22)],(330,112,170,34),182,30,[(90,155),(252,102),(410,132),(560,70)],[(106,176,'Trend up','start'),(235,90,'Break','end'),(520,136,'Pullback into zone','start'),(580,86,'Resume','start')],c)+dash(140,250,110,E_)
def d24(c):
    s=''
    rows=(('ICT 2022',['Sweep','Shift','Gap']),('Silver Bullet',['Gap','One set hour']),('Turtle Soup',['Old high or low','Break fails']),('Judas Swing',['Session opens','False move','Turn']))
    for i,(n,g) in enumerate(rows):
        y=12+i*61;s+=t(20,y+28,n,15.5,c,'start');x=170
        for j,k in enumerate(g):
            s+=R(x,y,150,44,'#fff' if j%2 else '#E8F3EB',c,1.6,22)+t(x+75,y+27,k,13.5,INK);x+=150
            if j<len(g)-1:s+=t(x+13,y+29,'+',18,GOLD);x+=26
    return s
def d25(c):
    s=PL([(20,170),(70,100),(110,130),(180,60),(250,136),(330,34)],NAVY,2.8)+R(200,120,90,30,V,op=.25)
    for y,l,q in((34,'Target',E_),(136,'Entry',B),(180,'Stop',RED)): s+=dash(20,350,y,q)+t(358,y+5,l,14,q,'start')
    s+=R(446,10,246,238,'#fff',NAVY,1.6,6)+R(446,10,246,34,NAVY,r=6)+t(569,33,'MY ORDER TICKET',14,GOLD)
    for i,l in enumerate(('Entry','Stop','Target','Size','Cancel if')): y=74+i*36;s+=t(462,y,l,14,INK,'start')+L(545,y+3,676,y+3,SLATE,1)
    return s+t(185,226,'Risk: entry to stop.  Reward: entry to target.',12.5,SLATE,w=600)
def d26(c):
    s=''
    for i,(a,b,q,tc) in enumerate((('$10,000','account',N,'#fff'),('× 0.5%','risk per trade',N,'#fff'),('= $50','most I can lose',RED,'#fff'))): s+=box(20+i*230,10,206,64,q,a,b,tc,20)
    for i,(a,b,q,tc) in enumerate((('$50','most I can lose',RED,'#fff'),('÷ ($5 × 100 oz)','stop × contract size',N,'#fff'),('= 0.10 lot','my trade size',GOLD,NAVY))): s+=box(20+i*230,118,206,64,q,a,b,tc,20 if i!=1 else 18)
    s+=P('M583 76V96H123V114',GOLD,2.4)+head(123,104,123,116,GOLD,8)
    return s+t(353,214,'Example for a US-dollar account and a 100-ounce lot, before costs.',13,INK,w=600)+t(353,236,'Your broker’s lot may be different. Check first, add costs, then round down.',13,RED,w=600)
def d27(c):
    s=''
    for y,l,q in((30,'+2R   (+$100)',E_),(90,'+1R   (+$50)',E_),(150,'Entry',B),(210,'–1R   (–$50)',RED)): s+=dash(20,400,y,q)+t(412,y+5,l,14,q,'start')
    s+=PL([(30,180),(70,150),(120,104),(150,130),(220,60),(262,96),(330,30),(385,74)],NAVY,2.8)+C(330,30,7,s=E_,sw=2.4)
    for i,(a,b) in enumerate((('Fixed','leave at 2R'),('Partial','some at 1R, rest later'),('Trail','stop follows price'))): s+=box(536,16+i*72,160,56,'#fff',a,b,INK,s=c)
    return s+t(210,250,'Example: you risked $50, so 1R = $50',12.5,SLATE,w=600)
def d28(c):
    s=''
    for i,(a,b,w,q,tc) in enumerate((('Build','make the rules',330,N,'#fff'),('Check','small fixes',160,'#5B7299','#fff'),('Final test','look once',160,GOLD,NAVY))): x=[20,358,526][i];s+=box(x,20,w,66,q,a,b,tc,16)
    s+=L(20,106,686,106,SLATE,2,arrow=True)+t(20,126,'Older prices',12.5,SLATE,'start',600)+t(686,126,'Newer prices',12.5,SLATE,'end',600)
    return s+R(20,150,666,84,'#fff',c,1.6,6)+t(353,178,'Example: win 40 of 100 trades at 2R, lose 60 at 1R',14,INK)+t(353,204,'(40 × 2R) – (60 × 1R) = +20R, or +0.2R per trade',15,E_)+t(353,224,'Now take off spread, commission and slippage.',12.5,RED,w=600)
def d29(c):
    s=t(270,20,'Won',14,INK)+t(500,20,'Lost',14,INK)+t(130,84,'Followed',14,INK,'end')+t(130,102,'my rules',14,INK,'end')+t(130,190,'Broke',14,INK,'end')+t(130,208,'my rules',14,INK,'end')
    for x,y,a,b,q,tc in((155,32,'Good trade','keep doing this',E_,'#fff'),(388,32,'Good trade','losses are normal','#4C8C62','#fff'),(155,142,'Dangerous trade','luck teaches bad habits','#E3A0A5',NAVY),(388,142,'Bad trade','stop and review',RED,'#fff')): s+=box(x,y,224,100,q,a,b,tc,17)
    return s
def d30(c):
    s='';n=[('Write','rules'),('Practice','on demo'),('Record','every trade'),('Review','each week'),('Improve','one thing')]
    for i,(a,b) in enumerate(n):
        x=10+i*140;s+=box(x,60,122,74,N if i%2==0 else GOLD,a,b,'#fff' if i%2==0 else NAVY,17)
        if i<4:s+=L(x+123,97,x+138,97,GOLD,2.6,arrow=True)
    return s+P('M631 136V186H71V142',GOLD,2.6)+head(71,152,71,138,GOLD,9)+t(353,178,'and again',14,'#8A6A10')+t(353,30,'Your system is a loop, not a finish line',15,c)+t(353,232,'Real money comes only after long, honest testing, and you never have to use it.',12.5,RED,w=600)

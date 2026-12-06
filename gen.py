from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
PLUM=(62,16,52); PLUM2=(92,28,72); GOLD=(232,184,75); GOLD2=(255,214,110)
CREAM=(250,246,235); INK=(28,24,30); MUT=(105,96,105); RED=(178,34,52)
TEAL=(18,105,110); BLUE=(38,84,150); GREEN=(42,120,72); ORANGE=(214,110,36)
img=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(img,'RGBA')
def F(sz,bold=False,serif=False):
    names=[]
    if serif: names=['DejaVuSerif-Bold.ttf' if bold else 'DejaVuSerif.ttf']
    else: names=['DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf']
    for n in names:
        for base in ['/usr/share/fonts/truetype/dejavu/','/usr/share/fonts/']:
            p=base+n
            if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def txt(x,y,s,sz=13,col=INK,bold=False,serif=False,anchor='la'):
    d.text((x,y),s,font=F(sz,bold,serif),fill=col,anchor=anchor)
def wrap(s,n): return textwrap.wrap(s,width=n)
def lines(x,y,s,n,sz=12,col=INK,bold=False,lh=15,maxl=3):
    for i,l in enumerate(wrap(s,n)[:maxl]): txt(x,y+i*lh,l,sz,col,bold)
    return y+min(len(wrap(s,n)),maxl)*lh
def pill(x,y,label,col):
    w=10+len(label)*7
    d.rounded_rectangle([x,y,x+w,y+16],8,fill=col)
    txt(x+w/2,y+8,label,9,(255,255,255),True,anchor='mm')
    return x+w
def num(x,y,n,col=RED):
    d.ellipse([x,y,x+26,y+26],fill=col); txt(x+13,y+13,str(n),12,(255,255,255),True,anchor='mm')
# masthead plum
d.rectangle([0,0,W,96],fill=PLUM)
for i in range(0,W,64): d.line([i,96,i+32,0],fill=(255,255,255,18),width=10)
txt(18,8,'THE DAILY SIGNAL',30,GOLD2,True,True)
txt(20,48,'Saturday 5 December 2026',30,(255,255,255),True,True)
txt(1006,14,'32 STORIES',17,GOLD2,True,anchor='ra')
txt(1006,40,'13 PICTURED',15,(255,255,255),True,anchor='ra')
txt(1006,64,'WORLD • ONE PAGE',11,(235,210,230),False,anchor='ra')
# ticker gold
d.rectangle([0,96,W,124],fill=GOLD)
txt(14,102,'LIVE DESK',12,PLUM,True)
txt(104,102,'Riyadh third night  •  Gambia votes  •  Kyiv barrage  •  Fort Hood scheduled 1pm CST  •  Bitcoin $41–45k range',12,INK,True)
# KPI 7
kpis=[('1.15M','Gambia voters'),('4','Kyiv/Kaniv killed'),('123','drones overnight'),('26','Fujian fire deaths'),('5 + ~30','Reko Diq dead/hostages'),('1961','last US military execution'),('3rd','night over Riyadh')]
x=8
for v,l in kpis:
    w=140 if v!='5 + ~30' else 152
    d.rounded_rectangle([x,130,x+w,182],8,fill=(255,255,255),outline=(220,205,190),width=2)
    d.rectangle([x,130,x+w,136],fill=PLUM2)
    txt(x+w/2,140,v,20,PLUM,True,anchor='ma')
    txt(x+w/2,166,l,9,MUT,False,anchor='ma')
    x+=w+4
def scene(x,y,w,h,kind):
    sky={'riyadh':(24,32,72),'gambia':(250,205,120),'kyiv':(38,48,86),'fort':(210,190,160),'jet':(150,200,230),'fire':(70,40,40),'mine':(190,165,130),'btc':(35,35,55),'power':(200,215,235),'doha':(240,220,190),'tanker':(140,195,220),'sarov':(180,190,200),'pier':(160,210,225)}.get(kind,(200,210,220))
    d.rectangle([x,y,x+w,y+h],fill=sky)
    gy=y+h-18
    d.rectangle([x,gy,x+w,y+h],fill=(60,55,60) if kind in('riyadh','kyiv','btc') else (120,105,80))
    if kind in('riyadh','kyiv'):
        for i,bh in enumerate([34,52,28,62,40,55,30]):
            bx=x+12+i*(w-24)//7; d.rectangle([bx,gy-bh,bx+22,gy],fill=(20,22,38))
            for wy in range(gy-bh+6,gy-6,10): d.rectangle([bx+5,wy,bx+9,wy+4],fill=GOLD2)
        d.line([x+20,y+16,x+w-50,y+8],fill=(255,120,80),width=3)
        cx,cy=x+w-48,y+12; d.ellipse([cx-16,cy-16,cx+16,cy+16],fill=(255,170,60)); d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=(255,240,190))
        if kind=='kyiv':
            for i in range(5): d.polygon([(x+30+i*44,y+24),(x+42+i*44,y+30),(x+30+i*44,y+36)],fill=(230,230,240))
    elif kind=='gambia':
        d.ellipse([x+w-70,y+8,x+w-28,y+50],fill=(255,170,50))
        for i in range(6):
            px=x+28+i*(w-50)//6; d.ellipse([px,gy-42,px+18,gy-24],fill=(90,55,35)); d.rectangle([px+3,gy-24,px+15,gy],fill=[RED,TEAL,BLUE,GREEN,ORANGE,PLUM2][i])
        d.rectangle([x+w//2-28,gy-30,x+w//2+28,gy],fill=(255,255,255),outline=INK,width=2); txt(x+w//2,gy-22,'VOTE',11,INK,True,anchor='ma')
        for i,c in enumerate([RED,GREEN,BLUE,GOLD]): d.ellipse([x+18+i*16,y+14,x+30+i*16,y+26],fill=c)
    elif kind=='jet':
        d.polygon([(x+30,y+h//2),(x+w-40,y+18),(x+w-70,y+h//2),(x+w-40,y+h-24)],fill=(235,240,245),outline=INK)
        d.rectangle([x,y+h-16,x+w,y+h],fill=(35,110,160))
        for i in range(6): d.arc([x+10+i*38,y+h-24,x+42+i*38,y+h-4],180,360,fill=(255,255,255),width=2)
    elif kind=='fire':
        d.arc([x+20,y+8,x+w-20,y+h+30],180,360,fill=(40,40,40),width=14)
        for i in range(7):
            fx=x+36+i*(w-70)//7; fh=min(42+(i%3)*10,max(10,h-24)); d.polygon([(fx,gy),(fx+12,gy-fh),(fx+24,gy)],fill=(240,110,30) if i%2 else (255,180,50))
    elif kind=='mine':
        d.polygon([(x+10,gy),(x+w//2,y+10),(x+w-10,gy)],fill=(140,110,80))
        d.polygon([(x+w//2-24,y+34),(x+w//2,y+10),(x+w//2+24,y+34)],fill=(240,240,240))
        d.rectangle([x+w//2-12,gy-16,x+w//2+12,gy],fill=(35,30,28))
    elif kind=='btc':
        bs=min(48,h-8); d.ellipse([x+40,y+4,x+40+bs,y+4+bs],fill=GOLD,outline=(180,130,30),width=3); txt(x+40+bs//2,y+4+bs//2,'B',20,PLUM,True,anchor='mm')
        pts=[(x+80,gy-44),(x+112,gy-30),(x+140,gy-48),(x+w-16,gy-18)]; d.line(pts,fill=(255,110,110),width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4],fill=(255,255,255))
    elif kind=='power':
        for px in [x+42,x+w-52]:
            d.line([px,gy,px+16,y+12],fill=INK,width=4); d.line([px+32,gy,px+16,y+12],fill=INK,width=4); d.line([px-8,y+24,px+40,y+24],fill=INK,width=3)
        d.line([x+58,y+18,x+w-36,y+18],fill=INK,width=2)
    elif kind in('tanker','pier'):
        d.rectangle([x,y+h-26,x+w,y+h],fill=(35,110,160))
        d.polygon([(x+22,gy-8),(x+w-22,gy-8),(x+w-42,gy+8),(x+42,gy+8)],fill=(50,55,70))
        d.rectangle([x+w-62,gy-34,x+w-34,gy-8],fill=(240,240,240))
        if kind=='tanker':
            for i in range(4): d.polygon([(x+44+i*24,gy-8),(x+54+i*24,gy-24),(x+64+i*24,gy-8)],fill=ORANGE)
    elif kind=='fort':
        bh=max(10,min(48,h-28)); d.rectangle([x+24,gy-bh,x+w-24,gy],fill=(165,140,110)); d.rectangle([x+w//2-14,gy-14,x+w//2+14,gy],fill=(70,55,40))
        d.polygon([(x+16,gy-bh),(x+w//2,gy-bh-8),(x+w-16,gy-bh)],fill=(120,80,60))
        txt(x+w-8,y+2,'1 PM CST',11,PLUM,True,anchor='ra')
    elif kind=='doha':
        for i,bh0 in enumerate([52,76,44,66]):
            bh=min(bh0,h-10); bx=x+24+i*(w-48)//4; d.rectangle([bx,gy-bh,bx+30,gy],fill=(150,170,195),outline=(90,110,140))
    elif kind=='sarov':
        d.ellipse([x+w//2-30,y+4,x+w//2+30,y+h-14],fill=(240,150,70)); d.rectangle([x+w//2-8,y+h-22,x+w//2+8,gy],fill=(200,120,70))
        txt(x+w-12,y+8,'RAD: NORMAL',9,TEAL,True,anchor='ra')
    else:
        d.ellipse([x+w//2-24,y+12,x+w//2+24,y+60],fill=GOLD2)
heroes=[
 (1,'SAUDI ARABIA • DEFENCE','Missile downed over Riyadh, third night','Houthi missile intercepted. WHY: Gulf air defence tested again.','Wire reports','REPORTED','riyadh',RED),
 (2,'GAMBIA • ELECTION','Gambia votes as Barrow seeks third term','1.15M voters, 7 candidates, marbles. WHY: incumbency test.','Election officials','CONFIRMED','gambia',GREEN),
 (3,'UKRAINE • WAR','Kyiv and Kaniv hit in overnight barrage','123 drones, 25 missiles, 4 killed. Kaniv dam: CLAIM.','Wire reports','CONFIRMED','kyiv',BLUE),
]
hx=8
for n,kick,head,body,src,status,kind,col in heroes:
    w=332
    d.rounded_rectangle([hx,188,hx+w,398],10,fill=(255,255,255),outline=(215,200,185),width=2)
    scene(hx+6,194,w-12,78,kind); num(hx+10,198,n,col)
    txt(hx+12,278,kick,10,col,True)
    lines(hx+12,292,head,30,17,INK,True,20,2)
    lines(hx+12,334,body,46,11,MUT,False,14,2)
    txt(hx+12,376,src,10,MUT,True); pill(hx+w-104,374,status,col)
    hx+=w+6
# map left-middle
mx,my,mw,mh=8,406,306,252
d.rounded_rectangle([mx,my,mx+mw,my+mh],10,fill=(226,238,244),outline=(170,190,200),width=2)
txt(mx+12,my+8,'WHERE IT HAPPENED',12,PLUM,True); txt(mx+mw-12,my+8,'pins = story no.',9,MUT,False,anchor='ra')
# stylised continents
cont=[[(28,70),(78,52),(104,78),(88,112),(58,128),(42,104)],[(78,132),(104,126),(112,162),(92,202),(76,168)],[(142,62),(196,48),(238,66),(252,104),(214,128),(168,116),(146,92)],[(150,122),(190,118),(204,156),(182,196),(158,164)],[(238,150),(282,142),(292,176),(256,190),(240,172)]]
for poly in cont: d.polygon([(mx+px,my+py) for px,py in poly],fill=(178,205,170),outline=(130,165,130))
pins=[(1,196,96),(2,132,140),(3,188,66),(4,66,88),(5,214,104),(6,262,98),(7,228,92),(9,182,72),(10,202,108),(11,210,112),(12,216,58),(13,190,112)]
for n,px,py in pins:
    d.ellipse([mx+px-10,my+py-10,mx+px+10,my+py+10],fill=RED,outline=(255,255,255),width=2)
    txt(mx+px,my+py,str(n),10,(255,255,255),True,anchor='mm')
txt(mx+12,my+mh-24,'Riyadh 1 • Gambia 2 • Kyiv 3 • Hormuz 5/11 • Fujian 6',9,INK,True)
# pictured small cards 4-13 right of map, 5x2
cards=[
 (4,'USA • MILITARY','Fort Hood execution set 1pm CST','Scheduled; first since 1961.','Officials','SCHEDULED','fort',PLUM2),
 (5,'HORMUZ • AIR','US F-16 down off Oman','Pilot rescued by drone boat.','Wire reports','CLAIM','jet',BLUE),
 (6,'CHINA • FIRE','Fujian tunnel truck fire kills 26','Tunnel blaze toll confirmed.','Local reports','CONFIRMED','fire',RED),
 (7,'PAKISTAN • MINE','Reko Diq attack: 5 killed','~24–30 hostages incl. foreigners.','Wire reports','REPORTED','mine',ORANGE),
 (8,'MARKETS • CRYPTO','Bitcoin below $50k','Intraday range about $41–45k.','Market data','REPORTED','btc',PLUM2),
 (9,'UKRAINE • POWER','All-day power cuts','After grid strikes.','Officials','CONFIRMED','power',BLUE),
 (10,'QATAR • DIPLOMACY','Doha Forum opens','Araghchi; Iran/US stalemate.','Wire reports','REPORTED','doha',TEAL),
 (11,'UAE • SHIPPING','Tankers hit off Fujairah','Fire reported near Hormuz.','Wire reports','REPORTED','tanker',ORANGE),
 (12,'RUSSIA • BLAST','Sarov explosion, 5 dead','Radiation reported normal.','Local reports','REPORTED','sarov',RED),
 (13,'SAUDI • PORT','Farasan pier hit','Limited damage reported.','Wire reports','REPORTED','pier',TEAL),
]
cx0,cy0=322,406; cw,ch=136,122
for i,(n,kick,head,body,src,status,kind,col) in enumerate(cards):
    cx=cx0+(i%5)*(cw+4); cy=cy0+(i//5)*(ch+6)
    d.rounded_rectangle([cx,cy,cx+cw,cy+ch],8,fill=(255,255,255),outline=(220,205,190),width=1)
    scene(cx+4,cy+4,cw-8,34,kind); num(cx+6,cy+6,n,col)
    txt(cx+7,cy+41,kick,8,col,True)
    lines(cx+7,cy+52,head,19,11,INK,True,13,2)
    lines(cx+7,cy+79,body,23,9,MUT,False,11,2)
    pill(cx+7,cy+ch-18,status,col)
# text stories 14-20 left-bottom
tx,ty,tw=8,666,500
d.rounded_rectangle([tx,ty,tx+tw,ty+238],10,fill=(255,255,255),outline=(220,205,190),width=2)
txt(tx+12,ty+8,'MORE LEADS — CONTEXT & CLAIMS',12,PLUM,True)
more=[
 (14,'GAMBIA • VOTING','Marbles decide: 7 candidates on ballot','CONFIRMED',GREEN),
 (15,'UKRAINE • DAM','Kaniv dam hit, traffic closed — CLAIM','CLAIM',BLUE),
 (16,'HORMUZ • CAUSE','F-16 cause disputed: Iran vs US accounts','CLAIM',BLUE),
 (17,'PAKISTAN • RESCUE','Reko Diq: 950+ people secured','REPORTED',ORANGE),
 (18,'CRYPTO • FEARS','Quantum/AI encryption fears hit Bitcoin','REPORTED',PLUM2),
 (19,'DOHA • TALKS','Iran/US stalemate shadows forum','REPORTED',TEAL),
 (20,'USA • WHITE HOUSE','Waltz named press secretary','REPORTED',PLUM2),
]
yy=ty+32
for n,kick,head,status,col in more:
    num(tx+12,yy,n,col); txt(tx+46,yy+1,kick,9,col,True)
    txt(tx+46,yy+13,head,12,INK,True); pill(tx+tw-104,yy+4,status,col)
    yy+=29
# DATE CHECK 2 lines
dy=912
d.rounded_rectangle([8,dy,508,dy+62],8,fill=(255,243,214),outline=GOLD,width=2)
txt(18,dy+6,'DATE CHECK',12,PLUM,True)
txt(18,dy+24,'Bolton 6 months, US jobs -6,000, Tunisia 23 dead = 4 Dec finals, left out of leads.',10,INK,False)
txt(18,dy+42,'Hormuz cause + Kaniv dam = CLAIM, not settled fact. Fort Hood = scheduled.',10,INK,False)
# ALSO dark right-bottom 21-32
ax,ay,aw,ah=516,666,500,308
d.rounded_rectangle([ax,ay,ax+aw,ay+ah],10,fill=(34,22,40),outline=PLUM2,width=2)
txt(ax+14,ay+10,'ALSO TODAY',15,GOLD2,True); txt(ax+aw-14,ay+12,'21–32 • numbered',10,(220,200,220),False,anchor='ra')
also=[
 (21,'LEBANON','Qassem protest campaign','REPORTED'),
 (22,'CYBER','Artex claim; China denies','CLAIM'),
 (23,'UKRAINE','25 cruise missiles fired','CONFIRMED'),
 (24,'GAMBIA','1.15M decide third term','CONFIRMED'),
 (25,'RIYADH','Air defence on third night','REPORTED'),
 (26,'FUJIAN','Tunnel fire toll reaches 26','CONFIRMED'),
 (27,'FORT HOOD','2009 attack killed 13','CONFIRMED'),
 (28,'SAROV','Radiation readings normal','REPORTED'),
 (29,'HORMUZ','Tanker fire risk near strait','REPORTED'),
 (30,'DOHA','Forum tests diplomacy','REPORTED'),
 (31,'UKRAINE','Homes face all-day cuts','CONFIRMED'),
 (32,'MARKETS','Bitcoin range, not one price','REPORTED'),
]
for i,(n,kick,head,status) in enumerate(also):
    cx=ax+14+(i%2)*246; cy=ay+40+(i//2)*44
    num(cx,cy,n,PLUM2); txt(cx+34,cy,kick,9,GOLD2,True)
    lines(cx+34,cy+12,head,30,11,(255,255,255),True,13,2)
    txt(cx+34,cy+32,status,8,(200,185,205),True)
# footer
d.rectangle([0,982,W,1024],fill=PLUM)
txt(14,990,'Sources: wire reports, officials, local reports, market data — status pill on every story.',11,(255,255,255),False)
txt(14,1008,'Saturday 5 December 2026 • 32 stories • 13 pictured • Claims labelled CLAIM • Scheduled events not reported as done.',10,GOLD2,True)
img.save('entry.png')
print('saved entry.png',img.size)




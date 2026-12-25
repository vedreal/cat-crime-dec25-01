#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene - wordless PIL illustration v2, supersampled."""
import math, random
from PIL import Image, ImageDraw
S=2; W=1024*S; random.seed(7)
img=Image.new("RGB",(W,W),(247,232,205)); d=ImageDraw.Draw(img,"RGBA")
def sc(v): return v*S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def pts(p): return [(sc(x),sc(y)) for x,y in p]
INK=(74,44,32,255)
def ell(b,fill,outline=None,w=5): d.ellipse(box(*b),fill=fill,outline=outline,width=sc(w) if outline else 1)
def poly(p,fill,outline=None,w=5):
    d.polygon(pts(p),fill=fill)
    if outline: d.line(pts(p+[p[0]]),fill=outline,width=sc(w),joint="curve")
def line(p,fill,w=5): d.line(pts(p),fill=fill,width=sc(w),joint="curve")
def arc(b,a0,a1,fill,w=5): d.arc(box(*b),a0,a1,fill=fill,width=sc(w))
def rrect(b,r,fill,outline=None,w=5): d.rounded_rectangle(box(*b),radius=sc(r),fill=fill,outline=outline,width=sc(w) if outline else 1)
def leaf(x,y,ang,s,col=(74,150,80,255)):
    ca,sa=math.cos(ang),math.sin(ang); p=[]
    for t in [i/10 for i in range(11)]:
        wdt=math.sin(t*math.pi)*s*0.42; p.append((x+t*s*ca-wdt*sa,y+t*s*sa+wdt*ca))
    for t in [i/10 for i in range(10,-1,-1)]:
        wdt=math.sin(t*math.pi)*s*0.42; p.append((x+t*s*ca+wdt*sa,y+t*s*sa-wdt*ca))
    poly(p,col,INK,4); line([(x,y),(x+s*ca,y+s*sa)],(40,95,48,255),3)
def paw(x,y,s,ang,col):
    ca,sa=math.cos(ang),math.sin(ang)
    def tr(dx,dy): return (x+dx*ca-dy*sa,y+dx*sa+dy*ca)
    poly([tr(math.cos(a)*s*1.15,math.sin(a)*s*0.85) for a in [i*math.pi/8 for i in range(16)]],col)
    for dx,dy in [(-1.15,-1.05),(-0.4,-1.35),(0.4,-1.35),(1.15,-1.05)]:
        cx,cy=tr(dx*s,dy*s); ell((cx-s*0.42,cy-s*0.55,cx+s*0.42,cy+s*0.55),col)

# room
for y in range(1024):
    c=(247-int(y*0.02),232-int(y*0.025),205-int(y*0.03)) if y<600 else (198,140,94)
    d.line([(0,sc(y)),(W,sc(y))],fill=c+(255,),width=sc(1))
for x in range(-200,1200,160): line([(x,1024),(x+240,600)],(170,112,72,110),3)
d.rectangle(box(0,572,1024,600),fill=(255,246,226,255)); line([(0,600),(1024,600)],(150,96,60,255),5)
# window left
rrect((70,64,300,330),16,(255,250,226,255),(214,186,150,255),8)
line([(185,64),(185,330)],(214,186,150,255),7); line([(70,197),(300,197)],(214,186,150,255),7)
ell((222,92,272,142),(255,214,110,255))
# crooked picture frame right (knocked askew) with fish silhouette, no text
cx,cy,ang=852,190,0.16; ca,sa=math.cos(ang),math.sin(ang)
def rot(x,y): return (cx+x*ca-y*sa,cy+x*sa+y*ca)
poly([rot(-105,-85),rot(105,-85),rot(105,85),rot(-105,85)],(255,248,232,255),INK,9)
poly([rot(-82,-62),rot(82,-62),rot(82,62),rot(-82,62)],(168,205,214,255))
fx,fy=rot(-8,0)
poly([rot(18,-6),rot(62,-38),rot(62,26),rot(18,6)],(240,140,80,255),INK,4)  # tail fin
ell((fx-66,fy-36,fx+30,fy+36),(240,140,80,255),INK,4)  # fish body
arc((fx-30,fy-30,fx+6,fy+30),110,250,INK,4)  # gill
ell((fx-52,fy-10,fx-36,fy+6),(74,44,32,255))
ell((rot(-52,44)[0]-7,rot(-52,44)[1]-7,rot(-52,44)[0]+7,rot(-52,44)[1]+7),(140,190,205,255),INK,3)
ell((rot(34,48)[0]-6,rot(34,48)[1]-6,rot(34,48)[0]+6,rot(34,48)[1]+6),(140,190,205,255),INK,3)
# rug
ell((36,648,988,1006),(122,158,160,255),INK,6)
ell((82,680,942,976),(150,185,184,255))
ell((150,714,874,944),(242,224,192,255))

# CAT (chubby, centre)
# soft shadow under cat
ell((270,900,760,992),(90,60,40,70))
# tail: low curl peeking left of haunch behind mug, striped tip visible on rug
tailpts=[(370,880),(290,905),(240,945),(300,972),(420,968)]
line(tailpts,INK,50); line(tailpts,(238,152,72,255),38)
for (x,y) in [(268,928),(330,958)]: arc((x-24,y-24,x+24,y+24),160,340,(190,100,44,255),9)
# haunches + body
ell((292,590,540,940),(238,152,72,255),INK,8)
ell((484,590,732,940),(238,152,72,255),INK,8)
poly([(512,400),(652,470),(712,660),(688,905),(600,950),(424,950),(336,905),(314,660),(374,470)],(244,162,80,255),INK,8)
ell((410,565,614,935),(255,236,205,255))
for (x,y,a) in [(352,590,0.5),(342,675,0.4),(672,590,-0.5),(682,675,-0.4),(380,505,0.7),(646,505,-0.7)]:
    line([(x,y),(x+math.sin(a)*48,y+36)],(190,100,44,255),12)
# front legs + paws
rrect((430,735,498,930),30,(244,162,80,255),INK,7)
rrect((526,735,594,930),30,(244,162,80,255),INK,7)
ell((412,902,516,956),(255,236,205,255),INK,7)
ell((508,902,612,956),(255,236,205,255),INK,7)
for x in [448,478,544,574]: line([(x,918),(x,944)],INK,4)
ell((548,910,600,942),(84,55,36,235)); ell((420,916,458,942),(92,52,30,220))
# ears + head
poly([(372,320),(330,150),(492,238)],(244,162,80,255),INK,8)
poly([(652,320),(694,150),(532,238)],(244,162,80,255),INK,8)
poly([(378,288),(360,198),(452,248)],(248,178,168,255))
poly([(646,288),(664,198),(572,248)],(248,178,168,255))
ell((322,218,702,548),(244,162,80,255),INK,8)
for x in [452,512,572]: line([(x,240),(x,294)],(190,100,44,255),12)
ell((412,398,612,532),(255,236,205,255))
for sgn in (-1,1):
    for dy in (0,36): line([(512+sgn*128,402+dy),(512+sgn*166,390+dy)],(190,100,44,255),10)
# smug serene face: closed eyes, raised brows, smirk
arc((388,338,478,412),15,165,INK,11); arc((546,338,636,412),15,165,INK,11)
arc((394,318,472,364),200,330,(150,80,40,255),6); arc((552,318,630,364),210,340,(150,80,40,255),6)
poly([(490,430),(534,430),(512,456)],(214,96,96,255),INK,4)
arc((456,446,514,498),20,150,INK,7); arc((510,442,570,492),30,160,INK,7)
for sgn in (-1,1):
    for dy,tilt in [(-14,-18),(4,0),(22,18)]:
        line([(512+sgn*66,446+dy),(512+sgn*198,446+dy+tilt)],(90,60,45,220),4)
leaf(660,168,-0.65,78)  # leaf stuck on ear
ell((602,436,650,474),(84,55,36,195)); ell((618,424,642,448),(84,55,36,175))  # soil cheek
ell((372,432,432,468),(250,170,150,120)); ell((592,432,652,468),(250,170,150,120))
arc((408,508,616,612),25,155,(196,64,54,255),17)
ell((486,562,540,616),(255,205,80,255),INK,5)
line([(496,596),(530,596)],INK,4); ell((504,576,521,593),(120,85,30,255))
def spark(x,y,s):
    poly([(x,y-s),(x+s*0.28,y-s*0.28),(x+s,y),(x+s*0.28,y+s*0.28),(x,y+s),(x-s*0.28,y+s*0.28),(x-s,y),(x-s*0.28,y-s*0.28)],(255,205,80,235),INK,3)
spark(272,300,34); spark(752,330,28); spark(512,120,30)

# FOREGROUND LEFT: big tipped coffee mug + spill (smooth blob)
blob=[(185+165*math.cos(a),928+52*math.sin(a)+14*math.sin(3*a)) for a in [i*math.pi/14 for i in range(28)]]
poly(blob,(92,52,30,255),INK,6)
blob2=[(185+118*math.cos(a),928+36*math.sin(a)) for a in [i*math.pi/12 for i in range(24)]]
poly(blob2,(124,74,44,255))
ell((118,912,196,932),(196,146,98,190))
arc((196,668,318,772),180,345,INK,14)  # handle loop on top of tipped mug
arc((196,668,318,772),180,345,(196,64,54,255),8)
poly([(148,738),(286,700),(316,822),(180,868)],(196,64,54,255),INK,8)  # tapered mug body
poly([(148,738),(286,700),(294,744),(158,784)],(224,96,82,255))
ell((106,734,192,872),(250,238,220,255),INK,8)  # mouth
ell((122,754,176,852),(92,52,30,255))
line([(186,762),(286,728)],(255,190,170,210),9)
ell((128,876,162,912),(92,52,30,255))  # last drip joining spill

# FOREGROUND RIGHT: big overturned flowerpot + soil + sprawled plant
mound=[(548,952),(596,908),(660,892),(724,884),(796,890),(856,916),(872,950),(800,982),(620,984),(552,974)]
poly(mound,(84,55,36,255),INK,6)
for _ in range(110):
    x=random.uniform(575,845); y=random.uniform(900,968); r=random.uniform(3,8)
    ell((x-r,y-r*0.6,x+r,y+r*0.6),random.choice([(112,76,48,255),(62,40,26,255),(140,100,64,255)]))
poly([(742,690),(928,664),(962,806),(776,868)],(198,102,58,255),INK,9)  # tapered pot, narrow base right
poly([(742,690),(928,664),(940,714),(756,748)],(226,134,82,255))
ell((694,682,796,872),(232,140,88,255),INK,9)  # mouth rim
ell((714,704,776,850),(84,55,36,255))
line([(824,682),(852,834)],(160,74,40,170),8); line([(884,674),(912,818)],(160,74,40,170),8)
line([(866,714),(846,752),(874,778),(858,816)],INK,5)  # crack
# plant sprawled FLAT over soil, clear of cat legs
for (ex,ey) in [(600,902),(640,862),(700,900)]:
    line([(730,800),(680,852),(ex,ey)],(58,120,64,255),8)
leaf(648,892,-2.95,88); leaf(668,852,-2.45,80,(90,168,92,255)); leaf(718,892,-2.8,72)
leaf(690,924,3.0,62,(90,168,92,255))
fx,fy=612,916
for a in range(0,360,60):
    cx,cy=fx+math.cos(math.radians(a))*27,fy+math.sin(math.radians(a))*27
    ell((cx-24,cy-24,cx+24,cy+24),(240,120,150,255),INK,4)
ell((fx-21,fy-21,fx+21,fy+21),(255,205,80,255),INK,4)
# shard in front of cat paw (trophy)
poly([(596,946),(682,930),(698,966),(614,984)],(198,102,58,255),INK,5)
line([(624,950),(668,942)],(160,74,40,255),4)
# paw-print trails: coffee (left) and soil (right) converging on cat
paw(356,966,16,0.5,(92,52,30,225)); paw(402,940,15,-0.4,(92,52,30,225))
paw(716,968,15,-0.3,(84,55,36,235))

img=img.resize((1024,1024),Image.LANCZOS)
img.save("entry.png",optimize=True)
img.resize((256,256),Image.LANCZOS).save("thumb.png")
print("saved v2")

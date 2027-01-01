import inspect, ep1, ep2, ep3, ep4, ep5
from ep5 import *
from ep6 import TR, REST, tipw
G=ep4.G; K=ep4.K
LIME='#b6f34d'
def say(c,s,x,y,z,t,a,b,f='#ffffff',rot=0): a<t<b and text(c,s,x,y,z,f,rot=rot+.02*math.sin(t*12),sc=pop(t,a,b,.12))
def echo(c,s,x,y,z,t,a,b,rot=.05): say(c,s,x,y,z,t,a,b,LIME,rot)
# ---------- the parrot (origin = feet, about 300*s tall)
PAL=[('#43c65a','#dcf88c','#12a5a0','#ff5f8a'),('#ff7a59','#ffe0b0','#c0397a','#ffd23f'),('#4aa3ff','#cfeaff','#3a55c9','#ffd23f'),('#ffce3a','#fff4c0','#f2862e','#3ec9b4'),('#b07bf0','#ecdcff','#6a3fc0','#ff9a4d'),('#ff8fc0','#ffe3ef','#d9487f','#7ee0ff')]
def parrot(c,x,y,s=1,t=0,mo=0,look=(0,0),wing=0,rot=0,ek='',cov=0,p=0,brow=None,sq=0,flap=0,lid=0):
    f,b,w,cr=PAL[p%6]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*(1+sq*.5),s*(1-sq)); sw=.1*math.sin(t*3)
    for q,col in((-1,w),(1,cr),(0,f)): c.save(); c.translate(q*16,-30); c.rotate(-q*.2+sw); rr(c,-15,0,30,118-abs(q)*20,15); fs(c,col,6); c.restore()
    for q in(-1,0,1): c.save(); c.translate(q*16,-272); c.rotate(q*.5+sw); el(c,0,-34,13,42); fs(c,cr,6); c.restore()
    el(c,0,-95,70,90); fs(c,f,7); el(c,0,-78,46,62); rgb(c,b); c.fill()
    for k in range(3): c.new_path(); [c.line_to(-26+13*i,-98+k*24+(7 if i%2 else 0)) for i in range(5)]; rgb(c,f,.6); c.set_line_width(5); c.stroke()
    for q in(-1,1): el(c,q*26,-6,20,11); fs(c,'#ff9a2b',5)
    el(c,0,-212,82,74); fs(c,f,7)
    for q in(-1,1): el(c,q*54,-188,18,12); rgb(c,cr,.75); c.fill(); eye(c,q*37,-230,30,35,look,lid,f,ek,.5,brow,q)
    if mo>.05: el(c,0,-176+20*mo,24,8+26*mo); fs(c,'#8f2440',6); el(c,0,-164+34*mo,13,8*mo+1); rgb(c,'#ff7d93'); c.fill()
    c.new_path(); c.move_to(-34,-200); c.curve_to(-22,-232,22,-232,34,-200); c.curve_to(30,-178,12,-172,0,-154+4*mo); c.curve_to(-12,-172,-30,-178,-34,-200); c.close_path(); fs(c,'#ff9a2b',6)
    for q in(-1,1): el(c,q*9,-205,3.5,4.5); rgb(c,OUT); c.fill()
    for q in(-1,1):
        c.save()
        if cov: c.translate(q*64,-140); c.rotate(q*2.85*cov); c.scale(1.2,1.02)
        else: c.translate(q*58,-142); c.rotate(-q*(.18+2.2*wing+flap*.9*math.sin(t*32)))
        for dy,l in((0,62),(0,46)): el(c,0,50,25 if l>50 else 13,l); fs(c,w,6) if l>50 else (rgb(c,'#ffffff',.25),c.fill())
        c.restore()
    c.restore()
def perch(c,x,y):
    limb(c,x,y,x,1640,18,'#c0763a'); el(c,x,1645,95,20); fs(c,'#8c4a28',7); rr(c,x-120,y-10,240,24,12); fs(c,'#ffcf4a',7)
    for q in(-1,1): el(c,x+q*122,y+2,17,17); fs(c,'#ff5f8a',6)
# ---------- goods
def melon(c,x,y,r,rot=0,face=0,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); el(c,0,0,r*1.12,r); fs(c,'#4fb657',7); c.save(); el(c,0,0,r*1.12-3,r-3); c.clip()
    for k in(-.62,-.2,.22,.64):
        c.new_path(); [c.line_to(k*r*1.12*(1+0*i)+(7 if i%2 else -7)*r/80+k*12*math.sin(PI*i/8),-r+i*r/4) for i in range(9)]; rgb(c,'#2b7d3c'); c.set_line_width(r*.17); c.stroke()
    el(c,-r*.45,-r*.5,r*.25,r*.13,-.5); rgb(c,'#ffffff',.55); c.fill(); c.restore(); c.restore()
def mhat(c,x,y,rot=0,s=1): # half melon worn as a hat, origin = head top centre
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.save(); c.scale(140,112); c.arc(0,0,1,PI,2*PI); c.restore(); c.close_path(); fs(c,'#4fb657',7)
    c.save(); c.new_path(); c.save(); c.scale(136,108); c.arc(0,0,1,PI,2*PI); c.restore(); c.close_path(); c.clip()
    for k in(-.7,-.25,.25,.7): c.move_to(k*138,0); c.curve_to(k*130,-60,k*70,-100,0,-115); rgb(c,'#2b7d3c'); c.set_line_width(17); c.stroke()
    c.restore(); el(c,0,2,140,20); fs(c,'#eafbd0',6); el(c,0,3,118,13); rgb(c,'#ff5f6d'); c.fill(); c.restore()
def orange(c,x,y,r=30,f='#ff9a2b'): el(c,x,y,r,r*.95); fs(c,f,5); el(c,x-r*.3,y-r*.35,r*.25,r*.15,-.5); rgb(c,'#ffffff',.6); c.fill(); el(c,x+5,y-r*.95,10,5,.4); fs(c,'#3f9f4d',3)
POTC=[('#e07a4a','#ffe08a'),('#3a9fc4','#ffffff'),('#d9487f','#ffd23f'),('#6b62d6','#a9f0dc'),('#2fae8c','#fff1b8')]
def pot(c,x,y,s=1,i=0,lid=1,rot=0,lidy=0,lidr=0,front=1): # origin bottom centre, 300*s tall
    f,b=POTC[i%5]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if front!=1: el(c,0,-262,88,22); fs(c,'#5a2c2c',7)
    if front:
        c.new_path(); c.move_to(-70,0); c.curve_to(-190,-60,-170,-200,-76,-226); c.line_to(-88,-262); c.curve_to(-50,-240,50,-240,88,-262); c.line_to(76,-226); c.curve_to(170,-200,190,-60,70,0); c.close_path(); fs(c,f,8)
        c.save(); c.new_path(); c.move_to(-70,0); c.curve_to(-190,-60,-170,-200,-76,-226); c.line_to(76,-226); c.curve_to(170,-200,190,-60,70,0); c.close_path(); c.clip()
        c.new_path(); [c.line_to(-165+i_*30,-142+(26 if i_%2 else 0)) for i_ in range(12)]; rgb(c,b); c.set_line_width(13); c.stroke()
        for y0 in(-172,-84): c.move_to(-180,y0); c.curve_to(-60,y0+20,60,y0+20,180,y0); rgb(c,b); c.set_line_width(9); c.stroke()
        for k in range(-3,4): el(c,k*46,-44,9,9); rgb(c,b); c.fill()
        el(c,-92,-150,14,36,.35); rgb(c,'#ffffff',.45); c.fill(); c.restore()
    if lid: c.translate(0,-264+lidy); c.rotate(lidr); el(c,0,0,104,24); fs(c,f,7); el(c,0,-10,62,18); fs(c,b,6); el(c,0,-32,18,16); fs(c,f,6)
    c.restore()
CPC=[('#d8345f','#ffd23f','#fff1d2'),('#2f6fc4','#ffb14a','#e7f6ff'),('#7a3fb5','#7ee0c8','#ffe3f2'),('#1f9a84','#ffe08a','#ffffff')]
def croll(c,x,y,w,h,i=0,t=0): # standing carpet roll, origin bottom centre
    a,b,d=CPC[i%4]; c.save(); c.translate(x,y)
    c.new_path(); c.move_to(-w,-h); c.line_to(-w,0); c.curve_to(-w*.6,26,w*.6,26,w,0); c.line_to(w,-h); c.close_path(); fs(c,a,8); c.save(); c.new_path(); c.move_to(-w+3,-h); c.line_to(-w+3,0); c.curve_to(-w*.6,24,w*.6,24,w-3,0); c.line_to(w-3,-h); c.close_path(); c.clip()
    for q in(.1,.86): c.move_to(-w,-h*q); c.curve_to(-w*.6,-h*q+26,w*.6,-h*q+26,w,-h*q); rgb(c,b); c.set_line_width(20); c.stroke()
    n=max(1,int(w/42)); 
    for q in(.3,.48,.66):
        for k in range(-n,n+1): u=k/(n+.3); star(c,u*w,-h*q+20*(1-u*u),24,d if (k+int(q*9))%2 else b,0,4,.5)
    rgb(c,'#ffffff',.18); c.rectangle(-w*.75,-h,w*.25,h+30); c.fill(); c.restore()
    c.restore()
def rolltop(c,x,y,w,i=0):
    a,b,d=CPC[i%4]; el(c,x,y,w,26); fs(c,b,7); c.new_path()
    for k in range(40): q=k/39; c.line_to(x+w*(1-q*.85)*math.cos(q*16),y+24*(1-q*.85)*math.sin(q*16))
    rgb(c,a); c.set_line_width(7); c.stroke()
def carpet(c,x,y,w,h,i=0,rot=0,t=0,wave=0): # flat, seen from the side, flying
    a,b,d=CPC[i%4]; c.save(); c.translate(x,y); c.rotate(rot); c.new_path()
    Y=lambda u:wave*math.sin(t*9+u*6)
    for k in range(13): u=k/12; c.line_to(-w+2*w*u+h*.5,-h+Y(u))
    for k in range(12,-1,-1): u=k/12; c.line_to(-w+2*w*u-h*.5,Y(u))
    c.close_path(); fs(c,a,8)
    for v in(.14,.86):
        c.new_path(); [c.line_to(-w+2*w*k/12+h*(.5-v),-h*(1-v)+Y(k/12)) for k in range(13)]; rgb(c,b); c.set_line_width(h*.12); c.stroke()
    for k in range(1,8): u=k/8; c.save(); c.translate(-w+2*w*u,-h*.5+Y(u)); c.scale(1,.55); star(c,0,0,h*.32,d if k%2 else b,0,4,.5); c.restore()
    for k in range(5):
        for e in(-1,1): X=e*w+h*(.5-k/4); q=Y(1 if e>0 else 0)-h*(1-k/4); c.move_to(X,q); c.line_to(X+e*26,q+8)
    rgb(c,b); c.set_line_width(6); c.stroke(); c.restore()
def spice(c,x,y,f,s=1): c.new_path(); c.move_to(x-62*s,y); c.curve_to(x-30*s,y-40*s,x-12*s,y-98*s,x,y-104*s); c.curve_to(x+12*s,y-98*s,x+30*s,y-40*s,x+62*s,y); c.close_path(); fs(c,f,6); el(c,x,y,76*s,17*s); fs(c,'#d98b4a',6)
# ---------- bazaar (floor line 1300). kinds of stall: fruit, rug, pot, spice
AW=dict(fruit=('#ff6b5e','#fff3dc'),rug=('#7a5cd6','#ffe08a'),pot=('#1fa79a','#fff3dc'),spice=('#ff9a2b','#fff3dc'))
VEN=dict(fruit='tort',rug='bunny',pot='mouse',spice='frog')
def stall(c,x,k,t,w=0,m='happy',mess=0,goods=1,hide=0,look=0):
    a,b=AW[k]
    for q in(-1,1): c.rectangle(x+q*290-12,640,24,660); fs(c,'#b0683a',7)
    c.rectangle(x-278,700,556,420); rgb(c,'#8a4a5a'); c.fill()
    if k=='rug':
        for i,X in enumerate((-190,0,190)): a_,b_,d=CPC[(i+1)%4]; rr(c,x+X-78,720,156,330,8); fs(c,a_,6); rr(c,x+X-58,742,116,286,6); rgb(c,b_); c.set_line_width(9); c.stroke(); [star(c,x+X,800+j*82,34,d if j%2 else b_,0,4,.5) for j in range(3)]
    if k=='pot':
        for y in(900,): c.rectangle(x-278,y,556,20); fs(c,'#b0683a',6)
        for i in range(4): pot(c,x-204+i*136,900,.42,i+1)
    if not hide: head(c,VEN[k],x,1000,1.5,m,t); el(c,x,1120,68,60); fs(c,CR[VEN[k]][0],6)
    c.save(); c.translate(x,1100)
    if goods and k=='fruit':
        for r in range(4):
            for j in range(4-r): orange(c,-215+j*52+r*26,-24-r*42,28,'#ff9a2b')
        for r in range(4):
            for j in range(4-r): orange(c,60+j*52+r*26,-24-r*42,28,'#ffd23f' if r%2 else '#9bdb4d')
    if goods and k=='spice':
        for i,f in enumerate(('#ffc928','#e2453c','#c9772e','#7fbf4d')): spice(c,-200+i*133,-4,f)
    if goods and k=='pot': pot(c,-190,4,.5,0); pot(c,190,4,.5,2)
    if goods and k=='rug':
        for i in range(3): rr(c,-240+i*6,-50-i*44,170,44,22); fs(c,CPC[i][0],6); rr(c,-232+i*6,-46-i*44,22,36,10); rgb(c,CPC[i][1]); c.fill()
    c.restore()
    c.rectangle(x-310,1100,620,200); fs(c,'#cf8148',8)
    for j in range(5): c.rectangle(x-292+j*120,1134,104,148); rgb(c,'#e09a5f'); c.fill()
    rr(c,x-326,1084,652,34,12); fs(c,'#a8582f',7)
    c.save(); c.translate(x,650); c.rotate(mess*.1); n=8
    for j in range(n):
        u0,u1=j/n*2-1,(j+1)/n*2-1; fl=w*(30*math.sin(t*26+j)-60)
        c.new_path(); c.move_to(u0*280,-90); c.line_to(u1*280,-90); c.line_to(u1*350,60+fl); c.curve_to(u1*350-8,110+fl,u0*350+8,110+fl,u0*350,60+fl); c.close_path(); fs(c,a if j%2 else b,7)
    rr(c,-296,-108,592,28,12); fs(c,a,7); c.restore()
def house(c,x,w,h,f,dome,t):
    y=1300-h; c.rectangle(x,y,w,h+10); fs(c,f,6)
    if dome: 
        c.new_path(); c.move_to(x+w*.14,y); c.curve_to(x-w*.02,y-w*.42,x+w*.4,y-w*.5,x+w*.5,y-w*.74); c.curve_to(x+w*.6,y-w*.5,x+w*1.02,y-w*.42,x+w*.86,y); c.close_path(); fs(c,dome,6); el(c,x+w/2,y-w*.76,10,14); fs(c,'#ffd23f',5)
    rr(c,x-12,y-12,w+24,30,8); fs(c,'#fff0d6',6)
    for r in range(int(h//260)):
        for q in(.28,.72):
            X,Y=x+w*q,y+120+r*210; c.new_path(); c.arc(X,Y,34,PI,2*PI); c.line_to(X+34,Y+80); c.line_to(X-34,Y+80); c.close_path(); fs(c,'#8a5a78',6); c.rectangle(X-44,Y+78,88,16); fs(c,'#fff0d6',5)
HS=[(0,300,760,'#f7b79a','#4ab5b0'),(300,260,560,'#ffd9a0',None),(560,320,860,'#f3a6a0','#f6c244'),(880,250,620,'#fbcfae',None),(1130,290,720,'#e9b8d6','#7c86e0'),(1420,280,540,'#ffe0ac',None)]
def sky(c,a='#4fb8ee',b='#fff0cc'):
    g=cairo.LinearGradient(0,-400,0,1250); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.rectangle(-1200,-1800,3600,4000); c.set_source(g); c.fill()
def bazaar(c,t,X=0,st=(),w=0,m='happy',mess=0,goods=1):
    "X scrolls the street; st = ((x,kind),...) in screen units"
    sky(c)
    for i in range(6): cloud(c,(i*420-X*.1+t*8)%2500-800,210+(i%3)*120,.9+.2*(i%2))
    for r in(-1,0,1):
        for x,wd,h,f,d in HS: 
            q=r*1700+x-(X*.5)%1700
            if -900<q<1900: house(c,q,wd,h,f,d,t)
    c.rectangle(-1200,1290,3600,1900); rgb(c,'#f3cf98'); c.fill(); c.move_to(-1200,1296); c.line_to(2400,1296); rgb(c,OUT); c.set_line_width(7); c.stroke()
    R=random.Random(5)
    for r,y in enumerate((1345,1420,1515,1630,1770,1940,2150)):
        s=.7+r*.2
        for j in range(-8,20): x=540+(j*190+(r%2)*95-(X%190)-540)*s; el(c,x,y,74*s,24*s); rgb(c,['#e9bd80','#f8dcae','#eec68c'][(j+r)%3]); c.fill()
    for k in range(3):
        for j in range(12):
            x=-700+k*900+j*75-(X*.8)%900; y=250+120*math.sin(PI*j/12)+w*20*math.sin(t*30+j); el(c,x,y,24,24); fs(c,['#ff5f8a','#ffd23f','#3ec9b4'][j%3],5)
    for x,k in st: stall(c,x,k,t,w,m,mess,goods)
def fountain(c,x,t,jets=1,back=1):
    if back:
        el(c,x,1560,430,92); fs(c,'#e8d9c6',9); el(c,x,1552,385,70); fs(c,'#62c9f2',7)
        for i in range(3): u=(t*.5+i/3)%1; el(c,x,1555,150+220*u,26+42*u); rgb(c,'#ffffff',.6*(1-u)); c.set_line_width(5); c.stroke()
        c.new_path(); c.move_to(x-120,1560); c.line_to(x-92,1330); c.line_to(x+92,1330); c.line_to(x+120,1560); c.close_path(); fs(c,'#f3e6d4',8); rr(c,x-205,1290,410,50,16); fs(c,'#e0cdb5',8)
    else:
        c.new_path(); c.move_to(x-430,1560); c.curve_to(x-400,1676,x+400,1676,x+430,1560); c.line_to(x+410,1660); c.curve_to(x+300,1770,x-300,1770,x-410,1660); c.close_path(); fs(c,'#f3e6d4',9)
        for j in range(-3,4): star(c,x+j*108,1700-abs(j)**2*4.4,24,'#4ab5b0',0,4,.5)
def spout(c,x,y,t,k=1,d=1):
    for q in(-1,1):
        for i in range(14): u=(t*1.1+i/14)%1; X=x+q*(40+210*u)*k; Y=y-430*u*k+1150*u*u; (Y<1560) and (el(c,X,Y,13,17),fs(c,'#8fdcff',4))
def kover(c,x,y,s,t,k): # Phudki's hands over her eyes
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1): limb(c,q*60,-135,q*lerp(70,34,k),lerp(-110,-236,k),20,ep1.CB,q*26*k,6); el(c,q*lerp(70,34,k),lerp(-110,-238,k),31,27); fs(c,ep1.CL,6); [ (c.move_to(q*34+d,-256),c.line_to(q*34+d,-240)) for d in(-10,0,10)]; rgb(c,OUT); c.set_line_width(4); c.stroke()
    c.restore()
# ---------- scenes
def talk(t,*iv): return max([.55+.45*abs(math.sin((t-a)*13)) for a,b in iv if a<t<b] or [0])
def s1(c,t): # 0-5.6 hello parrot
    z=kf(t,(0,2.1),(1.45,1.95),(2.1,1.0)); c.save(); cam(c,540,kf(t,(0,1040),(1.45,1040),(2.1,1130)),z); bazaar(c,t,0,((140,'spice'),(940,'fruit')))
    A=(2.45,3.05); B=(3.1,3.7); C_=(3.95,4.5); D_=(4.55,5.2)
    a=back((t-1.6)/.4); b=back((t-1.75)/.4); perch(c,560,1240); m=talk(t,B,D_); toot=ss((t-3.85)/.15)*(1-ss((t-4.5)/.15)); joy=t>5.1
    cock=.12*math.sin(t*2.6) if t<2.4 else(-.22*ss((t-2.5)/.2) if t<3.1 else 0)
    w=(ss((t-3.1)/.1)*(1-ss((t-3.7)/.1)))+ss((t-4.55)/.1)*(1-ss((t-5.3)/.1))
    parrot(c,560,1236,.98,t,m,look=(-.8 if 2.3<t<4.5 else 0,.1),wing=w*.8,rot=cock,ek='happy' if t>5.15 or 1.0<t<1.5 else '',brow=(0,-6))
    hop=30*abs(math.sin(t*10))*joy
    up=((60,-330),(170,-460),(150,-620)); tk=TR(REST,up,toot)
    G(c,lerp(-340,200,a),1640-hop,t,look=(.8,-.5),mk='open' if talk(t,A) else('grin' if t<3.1 or t>3.3 else 'wow' and 'grin'),mo=talk(t,A) or 1,trunk=tk,brow=(0,-14),ear=.5*toot*math.sin(t*25)+.3*joy*math.sin(t*12),ek='happy' if joy else '',tum=.2*toot)
    K(c,lerp(1450,915,b),1690-hop*1.2,t,look=(-.8,-.5),mk='grin' if t>3.2 else 'smile',ek='happy' if joy else '',hl=(-60,-80) if not joy else(-88,-200),hr=(60,-80) if not joy else(88,-200))
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE COPYCAT',540,300,132,'#ffffff',rot=-.04,sc=k); text(c,'PARROT!',540,475,210,LIME,rot=-.04,sc=k)
    say(c,'HELLO!',330,500,160,t,A[0],3.1,rot=-.06); echo(c,'HELLO!',720,655,130,t,B[0],3.85)
    say(c,'TOOT TOOT!',520,440,140,t,C_[0],4.55,'#ffd23f',-.05); echo(c,'TOOT TOOT!',600,655,120,t,D_[0],5.5)
CT=(6.0,7.1,8.2)
def s2(c,t): # 5.6-9.8 counting
    c.save(); cam(c,540,1150,1+.02*(t-5.6)); bazaar(c,t,500,((200,'rug'),(930,'pot')))
    u=cl((t-6.0)/3.0); w_=t*11; st=math.sin(w_)*(0<u<1); gx=lerp(250,1330,u); tip=abs(st)*26
    G(c,gx,1500-tip,t,look=(.8,0) if (t*1.1)%1<.6 else(-.6,.2),mk='teeth',lid=.12,brow=(-.2,-10),legs=(max(0,st)*80,max(0,-st)*80),rot=.06*st)
    kv=ss((t-5.75)/.2)*(1-ss((t-9.0)/.15)); rd=t>9.0
    K(c,360,1830,t,s=1.55,look=(.2,0),mk='open' if talk(t,*[(q,q+.45) for q in CT]) or 9.05<t<9.5 else('smile' if not rd else 'grin'),mo=.7,hl=(-60,-80) if kv<.05 else(-58,-128),hr=(60,-80) if kv<.05 else(58,-128),brow=None if kv>.3 else(0,-12)); kv>.05 and kover(c,360,1830,1.55,t,kv)
    perch(c,850,1330) if 0 else None
    rr(c,730,1440,290,320,18); fs(c,'#c9803f',8); [ (rr(c,748,1462+i*98,254,80,10),rgb(c,'#e0a060'),c.fill()) for i in range(3)]
    parrot(c,875,1436,1.05,t,talk(t,*[(q+.5,q+.95) for q in CT],(9.45,9.8)),look=(-.6,.3),cov=ss((t-5.9)/.2)*(1-ss((t-9.2)/.15)),wing=.0)
    c.restore()
    for i,q in enumerate(CT): say(c,str(i+1),330,800-300*0-240,300,t,q,q+1.0,['#ff7aa8','#ffd23f','#7fe3ff'][i],-.08); echo(c,str(i+1),880,850,200,t,q+.5,q+1.05,.1)
    say(c,'READY!',430,420,190,t,9.02,9.78,rot=-.04)
def walkK(c,x,y,t,mv=1,**k): h=abs(math.sin(t*12))*24*mv; K(c,x,y-h,t,rot=k.pop('rot',0)+.07*math.sin(t*12)*mv,legs=((-30+18*math.sin(t*12)*mv,0),(30-18*math.sin(t*12)*mv,0)),**k)
PILE=[(-250,0,92),(-85,10,98),(85,10,98),(252,0,90),(-170,-142,88),(0,-150,92),(170,-142,88)]
def s3(c,t): # 9.8-15.6 melons
    HA=11.5; HB=12.35; FD=13.5; z=kf(t,(9.8,1.0),(11.3,1.0),(11.9,1.1),(13.3,1.1),(13.6,1.0)); c.save(); cam(c,kf(t,(11.3,540),(11.9,590),(13.3,590),(13.6,540)),kf(t,(11.3,1140),(11.9,1110),(13.3,1110),(13.6,1140)),z,16*max(0,1-(t-FD)*4)*(t>FD),t); bazaar(c,t,1100,((700,'fruit'),(-60,'spice'),(1430,'rug')),m='happy' if t<FD else 'wow')
    gg=HA<t<HA+.6; fu=ss((t-FD)/.25); hp=90*bump(t,FD,FD+.5); gig=6*math.sin(t*50)*gg
    gx,gy=680+gig,1560-hp; G(c,gx,gy,t,look=(-.9,.2) if t<HB else((-.1,-.95) if t<FD-.3 else(-.8,.1)),mk='teeth' if t<HA else('grin' if gg else('flat' if t<HB else('wob' if t<FD else 'open' if t<14.1 else 'grin'))),ek='happy' if gg else '',lid=.25 if t<HA else 0,brow=(.1,-2) if t<HA else(-.3,-14),pup=.5 if t<HB else .38,mo=.9,ear=.5*fu*math.sin(t*20),trunk=((0,-300),(10,-240),(60,-262)))
    hy=gy-548*GS-120*bump(t,FD,FD+.5); mhat(c,gx,hy,.05*math.sin(t*3)+.1*gig/6)
    land=cl((t-10.5)/.5); px,py=lerp(1250,690,land),lerp(500,hy-100,ss(land))
    if t>10.5: parrot(c,px+gig,py,.72,t,talk(t,(HB,13.2),(14.45,15.1)),look=(0,.9) if t<HB else(-.3,0),flap=(land<1)+bump(t,FD,FD+.6),wing=.5*(land<1)+.7*(HB<t<13.2)+.7*(14.45<t<15.2),ek='happy' if HB+.3<t<13.2 else '',rot=.06*math.sin(t*18)*(HB<t<13.2))
    for i,(a,b,r) in enumerate(PILE):
        q=max(0,t-FD-.04*i); v=(a/250+.01) ; X=680+a+v*260*min(q,1.2); Y=1590+b-(620*q-1500*q*q if q<.42 else 0) if i>3 else 1590+b
        if i>3 and q>0: Y=min(1590+b-500*q+1900*q*q,1640+30*(i-4)); X=680+a*(1+1.3*min(q,1))-(120*min(q,1) if i==5 else 0)
        melon(c,X,Y,r,(X-680-a)/r)
    # Phudki searches
    if t<10.9: kx=lerp(-160,190,cl((t-9.9)/1.0)); mv=t<10.9
    else: kx=190; mv=0
    if t<FD: walkK(c,kx,1720,t,mv,look=((-.9 if (t*1.3)%1<.5 else .2),-.1) if t<HB else(.9,-.5),mk='flat' if t<HB else 'open',mo=.6,hl=(-60,-80),hr=(60,-80) if t>HB or t<10.9 else(40,-280),brow=(.1,-4) if t<HB else(-.1,-14))
    else: K(c,210,1720-60*bump(t,FD-.1,FD+.3)-26*abs(math.sin(t*10))*(t>14.2),t,look=(.8,-.3),mk='grin',hl=(-88,-200),hr=(130,-205),ek='happy' if t>14.3 else '',brow=(0,-12))
    c.restore()
    say(c,'hee hee',330,600,105,t,HA,HA+.85,rot=-.06); echo(c,'HEE HEE HEE!',540,380,150,t,HB,13.35,-.04)
    say(c,'FOUND YOU!',540,400,152,t,FD,14.45,'#ffd23f',-.04); echo(c,'FOUND YOU!',560,400,140,t,14.45,15.5,.05)
def s4(c,t): # 15.6-21.4 rug
    GA=17.1; GB_=18.0; PU=19.0; c.save(); cam(c,540,1140,kf(t,(15.6,1.0),(16.9,1.0),(17.3,1.08),(18.8,1.08),(19.0,.97))); bazaar(c,t,1750,((560,'rug'),(-180,'pot'),(1290,'spice')),m='happy' if t<PU else 'wow')
    gx=600; un=cl((t-PU)/1.15); rum=bump(t,GA,GA+.8)+.5*bump(t,GB_,GB_+.9)
    for i,(x,w,h) in enumerate(((80,78,420),(262,70,500),(960,80,450))): croll(c,x,1530,w,h,i+1); rolltop(c,x,1530-h,w,i+1)
    sh=10*math.sin(t*60)*rum
    L=ss(un)*560; kx=lerp(-170,150,cl((t-15.7)/1.1)); kx=lerp(kx,820,ss((t-18.5)/.45)) if t<PU else 820+150*ss(un)
    if un>0: 
        x0,x1=gx-60,gx+lerp(60,420,ss(un)); c.new_path(); c.move_to(x0+40,1560); c.line_to(x1+40,1560); c.line_to(x1-20,1650); c.line_to(x0-20,1650); c.close_path(); fs(c,CPC[0][0],7)
        c.move_to(x0+30,1576); c.line_to(x1+28,1576); c.move_to(x0-8,1634); c.line_to(x1-10,1634); rgb(c,CPC[0][1]); c.set_line_width(11); c.stroke()
        for k in range(8): X=x0+50+k*62; X<x1-20 and star(c,X,1605,20,CPC[0][2],0,4,.5)
    dz=un>=1; sp=math.cos(un**.8*2*PI*3) if 0<un<1 else 1; spx=math.copysign(max(.18,abs(sp)),sp)
    c.save(); c.translate(gx+sh,0); c.scale(spx,1); wd=lerp(178,150,un); 
    eyes=t<PU
    G(c,0,1610,t,look=((-.8,.2) if t<GA else(0,.9)) if eyes else(0,0),mk='open' if not dz else 'wob',ek='' if eyes else('squeeze' if not dz else ''),lid=(.3 if t<GA else 0) if not dz else .35,pup=.5 if t<GA else .38,brow=(0,-8) if t<GA else(-.3,-14),rot=.09*math.sin(t*6)*dz,tum=.2*rum,trunk=REST,ear=-.25*(un<.9))
    c.restore()
    if un<.92: croll(c,gx+sh,1588,wd*abs(1),lerp(300,250,un)*1,0); el(c,gx+sh,1288 if un==0 else 1588-lerp(300,250,un),wd,16); rgb(c,CPC[0][1]); c.set_line_width(12); c.stroke()
    if dz: dizzy(c,gx,1130,t,150)
    land=cl((t-16.2)/.5); top=1610-600*GS
    if t>16.2:
        fx_=ss((t-PU+.1)/.35); px,py=lerp(-200,gx,land)+sh,lerp(560,top+8,ss(land)); px,py=lerp(px,262,fx_),lerp(py,1022,fx_)-120*math.sin(PI*fx_)
        parrot(c,px,py,.72,t,talk(t,(GB_,18.85),(20.75,21.3)),look=(0,.9) if t<GB_ else(.3 if t>PU else -.5,.2),flap=(land<1)+(0<fx_<1),wing=.5*(land<1)+.6*(GB_<t<18.85),rot=.12*math.sin(t*22)*(GB_<t<18.8)+(.12*math.sin(t*6) if t>20.2 else 0),ek='happy' if t>20.5 else '')
    if t<PU: walkK(c,kx,1740,t,t<16.8 or 18.5<t<18.95,look=(-.8,0) if t<16.3 else((.9,-.1) if t<18.95 else(-.9,-.1)),mk='flat' if t<GB_ else('open' if t<18.5 else 'grin'),mo=.7,hl=(-60,-80),hr=(60,-80) if not 16.9<t<GB_ else(40,-280),brow=(.1,-4) if t<GB_ else(0,-14))
    else: K(c,kx,1740-20*abs(math.sin(t*12)),t,look=(-.8,-.2),mk='grin',ek='happy' if t>20.2 else '',hl=(-100,-100) if un<1 else(-88,-200),hr=(-70,-80) if un<1 else(88,-200),rot=.16*(un<1),brow=(0,-12))
    c.restore()
    say(c,'grrrumble',360,620,112,t,GA,GA+.85,'#ffb14a',-.05); echo(c,'GRRRUMBLE!',540,390,150,t,GB_,18.9,.04)
    say(c,'TWIRRRL!',540,390,175,t,PU+.05,20.1,'#7fe3ff',.05*math.sin(t*9)); say(c,'FOUND YOU!',540,400,152,t,20.25,21.35,'#ffd23f',-.04)
SN=25.75
def s5(c,t): # 21.4-26.9 statue
    z=kf(t,(21.4,1.0),(23.0,1.0),(23.6,1.12),(25.6,1.28),(25.75,.92)); fy=kf(t,(23.0,1130),(23.6,1060),(25.6,1010),(25.75,1130)); bl=ss((t-SN)/.1); c.save(); cam(c,540,fy,z,34*max(0,1-(t-SN)*.9)*(t>SN),t)
    bazaar(c,t,2600,((-140,'pot'),(1230,'fruit')),w=bl,m='happy' if t<23.7 else 'wow',goods=t<SN)
    q=t-SN; gy=1296; fountain(c,540,t)
    an=ss((t-23.7)/.25)*(1-ss((t-24.25)/.2))*.5+ss((t-24.65)/.3)*(t<SN); pose=((60,-330),(150,-420),(120,-600))
    if t<SN: tk=TR(pose,((20,-360),(40,-520),(20,-640)),an)
    else: tk=TR(((20,-360),(40,-520),(20,-640)),((60,-380),(190,-300),(330,-330)),ss(q/.08))
    statue=t<23.2; tx,ty=tipw(tk,540,gy); t<23.7 and spout(c,tx,ty-10,t,.8)
    G(c,540,gy,t if not statue else 0,look=(0,-.3) if statue else((.3,-1) if t<SN else(0,0)),lid=.3 if statue else 0,mk='smile' if statue else('wob' if t<23.7 else('open' if an>.1 or t>SN else 'wob')),mo=.5+.6*an if t<SN else 1.2,ek='' if t<25.3 else 'squeeze',brow=(0,-6) if statue else(-.3,-16),hrot=-.16*an if t<SN else .12*math.exp(-q*3),trunk=tk,tum=.5*an,legs=(0,0),sq=-.05*an,ear=.9*an if t<SN else -.3,wt=1+.25*an)
    fountain(c,540,t,back=0)
    # parrot sits on his brow and its tail tickles the trunk
    land=cl((t-22.5)/.5); px,py=lerp(1300,540,land),lerp(420,gy-596*GS,ss(land)); bk=0
    if t>SN: px,py=540-30*q,py-900*q; 
    an2=ss((t-24.2)/.2)*(1-ss((t-24.65)/.15))*.5+ss((t-25.15)/.3)*(t<SN)
    if t>22.5: parrot(c,px,py-10*an,.74*(1+.15*an2),t,(.9*an2 if t<SN else 1),look=(0,.8) if t<24.2 else(0,-.8),flap=(land<1)+(t>SN),wing=.5*(land<1)+.8*an2+(t>SN),rot=(.1*math.sin(t*9) if 23.0<t<23.8 else -.2*an2)+(-5*q if t>SN else 0),ek='squeeze' if t>25.4 else '',brow=(0,-8))
    if 23.0<t<23.9: [star(c,600+60*math.cos(i*2+t*5),950+40*math.sin(i*2+t*5),20,'#ffffff',t*3) for i in range(3)]
    # Phudki passes
    if t<23.3: walkK(c,lerp(-150,170,cl((t-21.5)/1.0)),1790,t,t<22.5,look=(-.7,0) if t<22.3 else(.7,-.9),mk='flat',hr=(60,-80) if t<22.5 else(40,-280),brow=(.1,-4))
    elif t<SN: K(c,170,1790,t,look=(.7,-1),mk='smile' if t<23.7 else 'open',mo=.5+.5*an,pup=.5 if t<23.7 else .38,brow=(-.2,-14),hl=(-60,-80) if t<25 else(-50,-205),hr=(60,-80) if t<25 else(50,-205))
    else: K(c,170-200*q,1790-1500*q,t,shadow=False,rot=-9*q,mk='open',mo=1,pup=.34,hl=(-92,-200),hr=(92,-200),brow=(-.3,-16))
    if t>SN:
        R=random.Random(2)
        for i in range(26):
            a=R.uniform(0,2*PI); v=R.uniform(700,1700); X=540+math.cos(a)*(120+v*q); Y=1150+math.sin(a)*(90+v*q)*.9-100*q; s=.6+q*.9; r=q*R.uniform(-9,9); k=i%4; 
            if k==0: melon(c,X,Y,52*s,r)
            elif k==1: orange(c,X,Y,36*s,['#ff9a2b','#ffd23f','#9bdb4d'][i%3])
            elif k==2: pot(c,X,Y,.42*s,i,1,r)
            else: el(c,X,Y,18*s,24*s); fs(c,'#8fdcff',5)
        for i in range(30): a=i*2*PI/30+.1*math.sin(i*7); r0=300+900*((t*2.4+i*.37)%1); c.move_to(540+r0*math.cos(a),1000+r0*math.sin(a)); c.line_to(540+(r0+230)*math.cos(a),1000+(r0+230)*math.sin(a))
        rgb(c,'#ffffff',.85); c.set_line_width(11); c.stroke()
    c.restore()
    say(c,'AAH...',290,360,140,t,23.7,24.3,rot=-.06); echo(c,'AAH...',790,360,120,t,24.2,24.75)
    say(c,'AAAAH...',390,320,150,t,24.65,25.3,rot=-.06); echo(c,'AAAAH...',835,560,86,t,25.15,25.7)
    say(c,'ACHOOOO!!',540,400,150,t,SN,26.9,'#ffd23f',.06*math.sin(t*30))
FL=[(.0,'tort',200,560,1.5),(.3,'bunny',880,480,1.5),(.15,'mouse',230,1560,1.5),(.5,'frog',900,1640,1.5)]
def s6(c,t): # 26.9-31 up in the sky, then PLOP
    PL=30.15
    if t<29.3:
        q=t-26.9; sky(c,'#2f9ae6','#bfeaff'); R=random.Random(9)
        for i in range(9): cloud(c,1500-((q*R.uniform(500,900)+R.uniform(0,2000))%2100),R.uniform(150,1850),R.uniform(.9,1.6))
        speed(c,t,12,.6)
        for i in range(16):
            x=540+(R.uniform(-560,560)); y=(R.uniform(0,2200)-q*R.uniform(120,420))%2200-100; r=q*R.uniform(-4,4)+i; k=i%4
            if k==0: melon(c,x,y,58,r)
            elif k==1: orange(c,x,y,38,['#ff9a2b','#ffd23f','#9bdb4d'][i%3])
            elif k==2: pot(c,x,y,.42,i,1,r)
            else: carpet(c,x,y,120,60,i//4,.3*math.sin(r),t,8)
        for d,k,x,y,s in FL: c.save(); c.translate(x+40*math.sin(t*2+d*9),y+60*math.sin(t*3+d*7)); c.rotate(.35*math.sin(t*3+d*5)); critter(c,k,0,90,s,t,'happy',1); c.restore()
        x=540+70*math.sin(q*2.6); y=1120+80*math.sin(q*4); r=.12*math.sin(q*3.2); c.save(); c.translate(x,y); c.rotate(r); carpet(c,0,0,300,130,0,0,t,16); K(c,0,-50,t,s=1.5,shadow=False,look=(0,0),mk='grin' if q>.5 else 'open',ek='happy' if q>.7 else '',hl=(-92,-200),hr=(92,-200),brow=(0,-14),tail=20*math.sin(t*12)); c.restore()
        say(c,'WHEEEEE!',540,330,190,t,27.1,29.2,'#ffd23f'); return
    c.save(); cam(c,540,1180,1.02,16*max(0,1-(t-PL)*3)*(t>PL),t); potyard(c,t); q=t-29.3; X=POTX[3]
    for i in range(5):
        if i==3: continue
        pot(c,POTX[i],1560+(i%2)*70,PS[i],i)
    i=3; y0=1630; fall=cl((t-29.4)/(PL-29.4)); s=.9
    c.save(); pot(c,X,y0,PS[3],3,0,front=0)
    if t<PL+.02: K(c,X,lerp(-100,y0+60,fall**1.6),t,s=s,shadow=False,rot=6*(1-fall),mk='open',mo=1,pup=.34,hl=(-60,-215),hr=(60,-215))
    ht=.5; lf=cl((t-PL-.02)/.36); sq=.12*math.exp(-max(0,t-PL)*8)*math.sin(max(0,t-PL)*40)*(t>PL); c.save(); c.translate(X,y0); c.scale(1+sq,1-sq); c.translate(-X,-y0); pot(c,X,y0,PS[3],3,lid=t>29.9,lidy=-900*(1-lf*lf) if lf<1 else 0,lidr=2*(1-lf)); c.restore(); c.restore()
    c.restore(); say(c,'PLOP!',640,620,200,t,PL,30.95,'#7fe3ff',.05)
POTX=[-20,245,500,775,1060]; PS=[1,.95,1,1.06,1]
def potyard(c,t): 
    bazaar(c,t,3500,((560,'pot'),(-200,'fruit'),(1320,'rug')),mess=1,goods=0,m='happy')
    for x,y,f in((90,1420,'#ff9a2b'),(390,1400,'#ffd23f'),(930,1425,'#9bdb4d')): orange(c,x,y,32,f)
    melon(c,640,1410,56,.5)
def s7(c,t): # 31-37.4 where is Phudki?
    P1,P2,H1,H2,LF,F1,F2=31.5,32.2,33.0,33.95,34.95,35.35,36.2
    c.save(); cam(c,540,1150,kf(t,(31,1.0),(33.0,1.0),(33.4,1.08),(34.9,1.08),(35.1,1.0))); potyard(c,t); X=POTX[3]; y0=1630
    op=t>LF; 
    for i in range(5):
        if i!=3: pot(c,POTX[i],1560+(i%2)*70,PS[i],i)
    w=.05*math.sin(t*34)*((H1<t<H1+.7)+(H2<t<H2+.0)); jy=abs(math.sin(t*9))*24*(t>LF+.5)
    pot(c,X,y0,PS[3],3,0,front=0,rot=w)
    if op: u=back((t-LF)/.35); K(c,X,y0+40-u*140-jy,t,s=.98,shadow=False,look=(-.7,-.2),mk='grin',ek='happy' if t>LF+.35 else '',hl=(-88,-205),hr=(88,-205),tstretch=((30,-50),(90,-20),(150,-200),(120,-330)),brow=(0,-12))
    pot(c,X,y0,PS[3],3,lid=not op,rot=w,lidy=-14*abs(math.sin(t*30))*(H1<t<H1+.7))
    gx,gy=270,1790; joy=t>LF+.4; gh_=abs(math.sin(t*9+1))*26*joy
    reach=ss((t-34.55)/.3); off=ss((t-LF)/.25); HD=((X-10-gx)/GS,(y0-330-gy)/GS); tk=TR(TR(REST,((70,-380),(230,-560),HD),reach),((70,-360),(190,-520),(170+20*math.sin(t*9),-690)),off)
    look=((-.9 if (t*.9)%1<.5 else .9),-.1) if t<H1 else((.9,.1) if t<H1+.9 and (t*1.6)%1<.5 else((-.3,.1) if t<H2 else(.9,-.3)))
    G(c,gx,gy-gh_,t,look=look,mk='open' if P1<t<P1+.5 or F1<t<F1+.6 else('wob' if t<H1 else('flat' if t<H2+.3 else 'grin')),mo=.9,brow=(-.35,-12) if t<H2 else(0,-14),pup=.45,ek='happy' if t>F1+.6 else '',trunk=tk,ear=.3*math.sin(t*12)*joy)
    if op: tx,ty=tipw(tk,gx,gy-gh_); c.save(); c.translate(tx+10,ty-10); c.rotate(.15*math.sin(t*7)); f,b=POTC[3]; el(c,0,0,108,25); fs(c,f,7); el(c,0,-10,64,18); fs(c,b,6); el(c,0,-32,18,16); fs(c,f,6); c.restore()
    hx_,hy_=gx,gy-596*GS; u=ss((t-33.5)/.4); px,py=lerp(hx_,505,u),lerp(hy_-gh_*(u<.1),y0-70-290,u)-190*math.sin(PI*u)
    parrot(c,px,py,.78,t,talk(t,(P2,P2+.6),(H2,H2+.9),(F2,F2+.7)),look=(.9 if t>33.1 else(-.8 if (t*.9)%1<.5 else .8),.2),flap=0<u<1,wing=.75*(H2<t<H2+.9 or F2<t<F2+.9),ek='happy' if H2+.4<t<H2+.9 or t>F2 else '',rot=.08*math.sin(t*16)*(H2<t<H2+.9),brow=(-.2,-8) if t<33 else(0,-8))
    c.restore()
    say(c,'PHUDKI?',400,620,150,t,P1,P2+.0,rot=-.05); echo(c,'PHUDKI?',640,480,140,t,P2,32.95)
    say(c,'hee hee',800,950,100,t,H1,H1+.85,'#ffffff',.06); echo(c,'HEE HEE HEE!',540,420,150,t,H2,34.9,-.04)
    say(c,'FOUND YOU!',540,400,152,t,F1,36.2,'#ffd23f',-.04); echo(c,'FOUND YOU!',560,420,145,t,F2,37.3,.05)
CR_=[(560,1236,.98,0,39.75),(200,1092,.72,1,40.15),(930,1092,.72,2,40.4),(420,1092,.6,3,40.62),(730,1092,.6,4,40.8),(70,560,.8,5,40.95),(330,545,.75,2,41.08),(800,545,.75,1,41.2),(1010,560,.8,3,41.3),(905,1285,.62,5,41.42),(545,800,.8,4,41.5)]
def s8(c,t): # 37.4-44.6 too many copycats
    HO=37.6; HL=39.05; ZI=42.7; party=t>41.9; hop=abs(math.sin(t*9.4))*40*(party or HO<t<38.3)
    c.save(); cam(c,540,1130,1.0); bazaar(c,t,0,((140,'spice'),(940,'fruit')),goods=1); perch(c,560,1240)
    pops=[p for p in CR_ if t>p[4]]
    here=t<37.75
    def P(x,y,s,p,a,i):
        u=back((t-a)/.25); b=abs(math.sin(t*9.4+i*.8))*26*party; parrot(c,x,y-b,s*u,t,talk(t,(a,a+.55),(42.0+(i%3)*.15,42.5)) if t<42.6 else 0,look=(0,.2),wing=.8*(t<a+.6)+(.5+.4*math.sin(t*9.4+i))*party,ek='happy' if party or t>a+.5 else '',p=p,rot=.12*math.sin(t*9.4+i)*party)
    for i,(x,y,s,p,a) in enumerate(CR_):
        if t>a and i not in(9,): P(x,y,s,p,a,i)
    if here or t<38.05: u=ss((t-37.75)/.3); parrot(c,560+900*u,1236-500*u,.98,t,0,look=(.8,-.1),flap=u>0,wing=.4*(u>0),ek='happy' if t<37.7 else '')
    lost=38.35<t<39.75; say_=HL<t<HL+.6
    n=len(pops); lk=(.7,-.5) if t<39.7 else((.5*math.sin(t*9),-.5) if not party else(0,0))
    G(c,210,1700-hop,t,look=lk,mk='open' if say_ or 39.8<t<41.8 else('grin' if not lost else 'flat'),mo=.9 if say_ else .7,pup=.5 if t<39.75 or party else .38,ek='happy' if party or t<38.2 else '',brow=(-.2,-14),ear=.4*math.sin(t*12)*party,trunk=REST if not party else((60,-310),(150,-430),(190+30*math.sin(t*9.4),-560)))
    K(c,900,1750-hop*1.1,t,look=(-lk[0],lk[1]),mk='open' if 39.8<t<41.8 else('grin' if not lost else 'flat'),mo=.7,pup=.55 if t<39.75 or party else .38,ek='happy' if party or t<38.2 else '',hl=(-88,-200) if party or t<38.3 else(-60,-80),hr=(88,-200) if party or t<38.3 else((40,-280) if lost else(60,-80)),brow=(-.1,-12))
    if t>40.95: u=back((t-40.95)/.25); parrot(c,210,1700-hop-592*GS,.62*u,t,talk(t,(40.95,41.5)) ,look=(0,.3),wing=.7*(t<41.5)+.5*party,ek='happy' if party else '',p=3)
    if t>41.25: u=back((t-41.25)/.25); parrot(c,900,1750-hop*1.1-318*CS,.5*u,t,talk(t,(41.25,41.8)),look=(0,.3),wing=.7*(t<41.8)+.5*party,ek='happy' if party else '',p=5)
    party and conf(c,t); c.restore()
    say(c,'HOORAY!',540,420,185,t,HO,38.35,'#ffd23f',-.04); say(c,'?',300,1000,190,t,38.5,39.05,'#ffffff',-.1); say(c,'?',860,1180,160,t,38.6,39.05,'#ffffff',.1)
    say(c,'HELLO?',360,640,160,t,HL,39.75,rot=-.05)
    HE=[(39.75,620,560,170,0),(40.15,260,330,130,1),(40.4,800,350,130,2),(40.62,330,540,110,3),(40.8,770,690,110,4),(40.95,300,1700,135,5),(41.2,780,1770,135,1)]
    for a,x,y,z,p in HE: say(c,'HELLO!',x,y,z,t,a,min(a+1.1,41.95),[LIME,'#ff9a7a','#8fd0ff','#ffe066','#d6b0ff','#ffb3d6'][p],.08*math.sin(a*9))
    say(c,'HELLO!!!',540,1730,200,t,42.0,42.95,LIME,-.04)
    if t>ZI:
        q=ss((t-ZI)/.5); r=lerp(1700,500,q); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path(); c.arc(540,1120,r,0,2*PI); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#1d5f63'); c.fill(); c.restore()
        text(c,'LADDOO GANG',540,480,126,'#ffd23f',sc=back((t-43.0)/.25)) if t>43.0 else None
        if t>43.45: u=back((t-43.45)/.25); parrot(c,880,2010-330*u+0,1.25,t,talk(t,(43.6,44.3)),look=(-.3,0),wing=.5,ek='happy' if t>44.2 else ''); text(c,'LADDOO GANG!',420,1750,92,LIME,rot=-.05,sc=back((t-43.6)/.2)) if t>43.6 else None
ep1.BREAKS=[0,5.6,9.8,15.6,21.4,26.9,31.0,37.4,45.0]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7,s8]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

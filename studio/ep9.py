import inspect, ep1, ep2, ep3, ep4, ep5
from ep5 import *
from ep6 import TR, REST, tipw
G=ep4.G; K=ep4.K
# ---------- wobble helpers
def shear(c,x,y,k): c.translate(x,y); c.transform(cairo.Matrix(1,0,-k,1,0,0)); c.translate(-x,-y)
def GW(c,x,y,t,w=0,ph=0,**k): # Laddoo who wobbles like jelly
    c.save(); shear(c,x,y,.17*w*math.sin(t*15+ph)); k['sq']=k.get('sq',0)+.07*w*math.sin(t*30+ph); k['tw']=16*w*math.sin(t*15+ph+1); k['ear']=k.get('ear',0)+.35*w*math.sin(t*15+ph); G(c,x,y,t,**k); c.restore()
def KW(c,x,y,t,w=0,ph=0,**k):
    c.save(); shear(c,x,y,.24*w*math.sin(t*15+ph)); k['sq']=k.get('sq',0)+.08*w*math.sin(t*30+ph); K(c,x,y,t,**k); c.restore()
JC=('#19c3a6','#ffc928','#ff5f6d'); GOLD=('#f2b632','#ffc94a','#f2b632')
TI=((0,-135,190,168),(-135,-258,150,128),(-258,-372,108,66))
def mp(x,y,s,t,a,lean,sq,H=400,fr=15):
    def M(px,py):
        h=max(0,-py/H); d=(a*60*math.sin(t*fr-h*2.1)+lean*190)*h**1.3
        return x+s*(px*(1+sq*.75)+d), y+s*(py*(1-sq)+abs(lean)*70*h*h)
    return M
def jelly(c,x,y,s,t,a=0,lean=0,sq=0,m='smile',look=(0,0),ek='',ins=None,f=JC,cherry=1,al=.93,mo=.8,brow=None,lw=7):
    "origin = bottom centre, 400*s tall. a = wobble size, lean -1..1, sq = squash"
    M=mp(x,y,s,t,a,lean,sq); al=.3 if ins else al
    if ins: ins(M)
    for i,(y0,y1,r0,r1) in enumerate(TI):
        c.new_path()
        for k in range(13): u=k/12; c.line_to(*M(-lerp(r0,r1,u**2)+7*math.sin(PI*u)*-1,lerp(y0,y1,u)))
        for k in range(1,12): q=-1+2*k/12; c.line_to(*M(q*r1,y1-(34 if i==2 else 15)*math.sqrt(1-q*q)))
        for k in range(12,-1,-1): u=k/12; c.line_to(*M(lerp(r0,r1,u**2)+7*math.sin(PI*u),lerp(y0,y1,u)))
        for k in range(1,16): q=1-2*k/16; c.line_to(*M(q*r0,y0+17*math.sqrt(1-q*q)))
        c.close_path(); rgb(c,f[i],al); c.fill_preserve(); rgb(c,OUT); c.set_line_width(lw*min(1,s+.25)); c.stroke()
        for q in(-.52,-.17,.17,.52):
            c.new_path()
            for k in range(7): u=.12+.76*k/6; c.line_to(*M(q*lerp(r0,r1,u*u),lerp(y0,y1,u)+8*(1-u)))
            rgb(c,'#ffffff',.2); c.set_line_width(20*s); c.stroke()
        c.new_path()
        for k in range(7): u=.2+.6*k/6; c.line_to(*M(-.82*lerp(r0,r1,u*u),lerp(y0,y1,u)))
        rgb(c,'#ffffff',.8); c.set_line_width(12*s); c.stroke()
    if cherry:
        p=M(0,-425); q=M(24,-480); limb(c,p[0],p[1]-12*s,q[0],q[1],6*s,'#3f9f4d',6*s,4*s); el(c,p[0],p[1],33*s,32*s); fs(c,'#e0245e',6*min(1,s+.2)); el(c,p[0]-10*s,p[1]-11*s,8*s,6*s); rgb(c,'#ffffff',.9); c.fill()
    if m:
        for q in(-1,1):
            e=M(q*50,-206); eye(c,e[0],e[1],27*s,33*s*(1-max(0,sq)*.5),look,0,f[1],ek,.55,brow,q)
            e=M(q*92,-168); el(c,*e,18*s,12*s); rgb(c,'#ff8f8f',.8); c.fill()
        e=M(0,-160); mouth(c,e[0],e[1],27*s,m,t,mo)
    return M
def mould(c,x,y,s,t,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); jelly(c,0,0,s*1.07,0,m=None,f=GOLD,cherry=0,al=1); c.new_path(); c.arc(0,-424*s,30*s,PI*.85,PI*2.15); rgb(c,OUT); c.set_line_width(30*s); c.stroke_preserve(); rgb(c,'#ffc94a'); c.set_line_width(16*s); c.stroke(); c.restore()
def tray(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); el(c,0,9,205,30); fs(c,'#8fa2b5',7); el(c,0,0,205,28); fs(c,'#dfe9f2',7); el(c,0,-1,172,19); rgb(c,'#b9c9d8'); c.fill(); c.restore()
def trophy(c,x,y,s,t,a=0,lv=1):
    M=mp(x,y,s,t,a,0,0,260); g='#ffc928'
    def poly(P,f,w=7):
        c.new_path(); [c.line_to(*M(*p)) for p in P]; c.close_path(); rgb(c,f,.95); c.fill_preserve(); rgb(c,OUT); c.set_line_width(w); c.stroke()
    poly([(-62,0),(62,0),(54,-34),(-54,-34)],'#a35be0'); poly([(-16,-34),(16,-34),(12,-88),(-12,-88)],g)
    for q in(-1,1):
        P=[bez(((q*82,-215),(q*165,-225),(q*140,-120),(q*52,-125)),k/14) for k in range(15)]
        for w,f in((30,OUT),(16,g)): c.new_path(); [c.line_to(*M(*p)) for p in P]; rgb(c,f); c.set_line_width(w*s); c.stroke()
    B=[bez(((-94,-240),(-90,-120),(-50,-84),(0,-84)),k/12) for k in range(13)]; poly(B+[(-px,py) for px,py in B[::-1]],g)
    T_=[(96*math.cos(k*2*PI/24),-240+17*math.sin(k*2*PI/24)) for k in range(24)]; poly(T_,'#ffe58a',6)
    p=M(0,-168); star(c,p[0],p[1],36*s,'#ffffff',0,5,.5)
    c.new_path(); [c.line_to(*M(-66+6*k,-214+17*k)) for k in range(5)]; rgb(c,'#ffffff',.85); c.set_line_width(11*s); c.stroke()
def feather(c,x,y,r,s=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.new_path(); c.move_to(-58,8); c.curve_to(-30,-34,30,-34,62,-10); c.curve_to(36,24,-20,26,-58,8); c.close_path(); fs(c,'#ffffff',5); c.move_to(-76,14); c.curve_to(-30,2,10,-6,50,-8); rgb(c,'#8fb4d8'); c.set_line_width(5); c.stroke(); c.restore()
# ---------- the contest hall (floor line y=1300, one unit = 1300 wide)
def lantern(c,x,y,f,sw):
    c.save(); c.translate(x,y-420); c.rotate(sw); c.move_to(0,-700); c.line_to(0,330); rgb(c,OUT); c.set_line_width(6); c.stroke(); el(c,0,400,92,78); fs(c,f,7)
    for r in(30,64): el(c,0,400,r,78); rgb(c,'#ffffff',.55); c.set_line_width(5); c.stroke()
    rr(c,-34,316,68,18,6); fs(c,'#ffd23f',5); rr(c,-34,468,68,18,6); fs(c,'#ffd23f',5); [limb(c,k*16,488,k*18,524,5,'#ffd23f',0,3) for k in(-1,0,1)]; c.restore()
def windo(c,x,t):
    c.new_path(); c.arc(x,800,120,PI,2*PI); c.line_to(x+120,1090); c.line_to(x-120,1090); c.close_path(); fs(c,'#fff6e0',7)
    c.save(); c.new_path(); c.arc(x,800,98,PI,2*PI); c.line_to(x+98,1068); c.line_to(x-98,1068); c.close_path(); c.clip_preserve(); rgb(c,'#93dcff'); c.fill(); cloud(c,x-20+20*math.sin(t*.3),860,.5); el(c,x-60,1090,100,70); rgb(c,'#7ccf7a'); c.fill(); el(c,x+70,1090,90,54); rgb(c,'#5cbb62'); c.fill(); c.restore()
    c.move_to(x,702); c.line_to(x,1068); c.move_to(x-98,900); c.line_to(x+98,900); rgb(c,'#fff6e0'); c.set_line_width(12); c.stroke()
RV=[('chick',('#a35be0','#c58bff','#e3c4ff')),('frog',('#2f8fe0','#5fb4ff','#a9dcff')),('mouse',('#ff8a2b','#ffb14a','#ffd98a'))]
def rival(c,x,t,i,w=0,hop=0,m='happy'):
    k,f=RV[i%3]; y=1430; c.save(); shear(c,x,y,.2*w*math.sin(t*15+i)); critter(c,k,x-74,y-hop,1.25,t,m,1 if hop else 0); c.restore()
    c.rectangle(x+20,y-112,130,112); fs(c,'#fff6e0',6); c.rectangle(x+20,y-70,130,18); rgb(c,'#ff7aa8'); c.fill(); rr(c,x+8,y-128,154,24,10); fs(c,'#c07040',6)
    jelly(c,x+85,y-134-hop*.8,.2+.03*(i%3),t,.12+w*1.3,m='smile',f=f,lw=9)
def hall(c,t,scr=0,w=0,riv=1,hop=0,m='happy',carp=1):
    x0,x1=-900,2100; g=cairo.LinearGradient(0,-300,0,1300); g.add_color_stop_rgb(0,*hx('#8f7be8')); g.add_color_stop_rgb(1,*hx('#d9b8ff')); c.rectangle(x0,-1600,x1-x0,2920); c.set_source(g); c.fill()
    for i in range(-2,3):
        for j in range(9):
            x=(j*325-scr)%2925-850; y=80+i*230+(j%2)*115; star(c,x,y,20,'#b9a4f7',.2,5,.5)
    c.rectangle(x0,1110,x1-x0,190); fs(c,'#7a5cc4',7); c.rectangle(x0,1096,x1-x0,24); fs(c,'#ffd23f',6)
    for j in range(24): x=(j*130-scr)%3120-950; rr(c,x,1146,104,118,14); rgb(c,'#8d6fd6'); c.fill()
    n=int(scr//1300)
    for j in range(n-1,n+3):
        X=j*1300-scr; windo(c,X+300,t); windo(c,X+980,t)
        for px in(X+640,): c.rectangle(px-46,-1600,92,2900); fs(c,'#fff0d6',7); c.rectangle(px-26,-1600,16,2880); c.rectangle(px+8,-1600,16,2880); rgb(c,'#f0d5ab'); c.fill(); rr(c,px-66,1238,132,66,10); fs(c,'#ffd23f',7)
    for j in range(-1,40):
        x=(j*110-scr*1.0)%3300-1000; y=330+46*math.sin(PI*((j%4)+.5)/4); c.new_path(); c.move_to(x-46,y); c.line_to(x+46,y); c.line_to(x,y+92); c.close_path(); fs(c,['#ff6b8a','#ffd23f','#3ec9b4','#ffffff'][j%4],5)
        if j>28: break
    for j in range(n-1,n+3):
        for q,(px,py) in enumerate(((90,560),(560,470),(1080,590))): lantern(c,j*1300+px-scr,py,['#ff7aa8','#3ec9b4','#ff9a4d'][q],.03*math.sin(t*1.6+q+j)+.16*w*math.sin(t*15+q))
    # floor
    c.rectangle(x0,1300,x1-x0,2200); rgb(c,'#fff1d2'); c.fill()
    for r,(a,b) in enumerate(((1300,1350),(1350,1420),(1420,1510),(1510,1630),(1630,1790),(1790,2000),(2000,2280),(2280,2700))):
        for j in range(-6,14):
            if (j+r)%2==0: continue
            cx=540; off=(scr%440)-0; f0=lambda q,y:cx+((q*220-off)-cx+100)*(1+(y-1300)/1500)
            c.new_path(); c.move_to(f0(j,a),a); c.line_to(f0(j+1,a),a); c.line_to(f0(j+1,b),b); c.line_to(f0(j,b),b); c.close_path(); rgb(c,'#ffd3dd'); c.fill()
    c.move_to(x0,1300); c.line_to(x1,1300); rgb(c,OUT); c.set_line_width(7); c.stroke()
    if riv:
        for j in range(n*2-2,n*2+5): X=j*650-scr+330; rival(c,X,t,j,w,hop*abs(math.sin(t*8.4+j)),m)
    if carp:
        c.rectangle(x0,1500,x1-x0,290); fs(c,'#e2436b',7)
        for y in(1518,1760): c.rectangle(x0,y,x1-x0,12); rgb(c,'#ffd23f'); c.fill()
        for j in range(20): x=(j*160-scr)%3200-1000; star(c,x,1645,24,'#f27a97',0,4,.45)
JU=['bunny','tort','frog']
def specs(c,x,y,s):
    for q in(-1,1): el(c,x+q*19*s,y-7*s,18*s,17*s); rgb(c,OUT); c.set_line_width(5*s); c.stroke()
def judges(c,x,y,t,m='happy',up=(0,0,0),hop=0,w=0,cards=(0,0,0),banner=1,at=1):
    "table front bottom at y"
    if banner:
        for q in(-1,1): c.rectangle(x+q*420-13,y-900,26,900); fs(c,'#ffd23f',6); el(c,x+q*420,y-906,26,26); fs(c,'#ff7aa8',6)
        c.new_path(); c.move_to(x-440,y-880); c.curve_to(x-200,y-846,x+200,y-846,x+440,y-880); c.line_to(x+440,y-740); c.curve_to(x+200,y-706,x-200,y-706,x-440,y-740); c.close_path(); fs(c,'#ff5f8a',8); text(c,'JELLY CONTEST',x,y-790,88,'#ffffff')
    for i,k in enumerate(JU):
        X=x-250+i*250; Y=y-170-up[i]-hop*abs(math.sin(t*8.4+i*.9)); c.save(); shear(c,X,Y+60,.25*w*math.sin(t*15+i))
        el(c,X,Y,72,84); fs(c,CR[k][0],7)
        for q in(-1,1): limb(c,X+q*58,Y-14,X+q*(92 if not cards[i] else 60),Y+(26 if not hop else -80) if not cards[i] else Y-10,20,CR[k][0],0,6)
        if at: head(c,k,X,Y-106,1.65,m,t); k=='tort' and specs(c,X,Y-106,1.65)
        for q in(-1,1): c.new_path(); c.move_to(X,Y-34); c.line_to(X+q*36,Y-54); c.line_to(X+q*36,Y-14); c.close_path(); fs(c,'#ff5f6d',5)
        c.restore()
    c.new_path(); c.move_to(x-390,y-150); c.line_to(x+390,y-150); c.line_to(x+410,y); c.line_to(x-410,y); c.close_path(); fs(c,'#ffffff',8)
    for j in range(-3,4): c.new_path(); c.arc(x+j*112,y-138,54,0,PI); c.close_path(); fs(c,['#3ec9b4','#ffd23f'][j%2],6)
    rr(c,x-410,y-172,820,36,14); fs(c,'#c07040',7)
    for i in range(3):
        k=cards[i]
        if k>.02: X=x-250+i*250; c.save(); c.translate(X,y-205); c.rotate(.05*(i-1)+.03*math.sin(t*6+i)); c.scale(k,k); rr(c,-84,-150,168,160,20); fs(c,'#ffffff',8); text(c,'10',0,-70,108,'#ff5f6d',lw=.14); c.restore()
def stand(c,x,y):
    limb(c,x-120,y-150,x-150,y,24,'#a9552b'); limb(c,x+120,y-150,x+150,y,24,'#a9552b'); rr(c,x-240,y-176,480,46,20); fs(c,'#cf7440',8)
LX,LY,PX,PY=230,1650,935,1690
TKC=((60,-300),(200,-120),(470,-170)) # trunk under the tray
JX,JY=LX+410,LY-205; JS=.86
def carry(c,x,y,t,tk=TKC,a=0,lean=0,sq=0,dy=0,rot=0,w=0,ph=0,tr_=1,j={},g={},ins=None,jj=1):
    "Laddoo with the jelly on his trunk"
    GW(c,x,y,t,w,ph,trunk=tk,**g); tx,ty=x+tk[2][0]*GS+34,y+tk[2][1]*GS-34+dy
    if tr_: tray(c,tx,ty,rot)
    if jj: jelly(c,tx,ty-6,JS,t,a,lean,sq,ins=ins,**j)
# ---------- scenes
def s1(c,t): # 0-4.8
    if t>=3.85:
        u=t-3.85; c.save(); cam(c,540,1130,1.02+.05*u); hall(c,t,800,riv=0); judges(c,540,1560,t,'happy' if u>.35 else 'wow',hop=26*(u>.35)); c.restore()
        text(c,'YUM YUM!',540,1790,150,'#ffd23f',rot=.03*math.sin(t*14),sc=pop(t,4.0,4.85)); return
    z=kf(t,(0,1.75),(1.4,1.65),(2.0,1.0)); c.save(); cam(c,540,kf(t,(0,1330),(1.4,1330),(2,1150)),z); hall(c,t,0,riv=0)
    a=back((t-1.55)/.4); b=back((t-1.7)/.4); LP=2.75; h=t-LP; lift=ss(h/.4) if h>0 else 0; joy=h>.35; hop=abs(math.sin(t*9))*34*joy
    stand(c,540,1700); tray(c,540,1520)
    if h>0: jelly(c,540,1514,1,t,1.1*math.exp(-h*1.6)+.12,sq=-.12*math.exp(-h*4),m='grin' if joy else 'open',ek='happy' if joy and t>3.3 else '',look=(0,-.2))
    x=lerp(-330,165,a); my=lerp(1514,980,lift)
    gt=((60,-330),(190,-560+(-260)*lift*.6),((525-165)/GS,(my-440-LY)/GS)); tk=TR(REST,gt,ss((t-2.1)/.4)) if h<.5 else gt
    K(c,lerp(1420,925,b),PY-hop,t,look=(-.7,-.1),mk='grin' if joy or t<2.6 else 'open',mo=.6,ek='happy' if t>3.2 else '',hl=(-60,-80) if not joy else(-88,-200),hr=(60,-80) if not joy else(88,-200),brow=(0,-10))
    c.save(); 
    if h<=0: mould(c,540+(7*math.sin(t*60) if .9<t<1.3 or 2.45<t<LP else 0),1514,1,t)
    G(c,x,LY-hop,t,look=(.8,-.2 if h<.1 else -.1),mk='grin',brow=(0,-12),trunk=tk,ear=.4*math.sin(t*12)*joy)
    if h>0: mould(c,540,my-hop,.92,t,.1*math.sin(t*7))
    c.restore()
    if h<0: sparkles(c,540,1330,250,t,8,34)
    elif joy: sparkles(c,540,1340,300,t,10,40)
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE WOBBLY',540,330,138,'#ffffff',rot=-.04,sc=k); text(c,'JELLY!',540,510,220,'#3ee0c4',rot=-.04,sc=k)
    if h>.1: text(c,'TA-DAAA!',540,400,185,'#ffd23f',rot=-.04+.02*math.sin(t*12),sc=pop(t,LP+.1,3.95))
def s2(c,t): # 4.8-10.8
    go=5.0<t<9.3; SH=9.3; q=min(t,8.6); scr=150*max(0,q-5.0); w_=t*8.2; st=math.sin(w_)*(5.0<t<8.6)
    a=kf(t,(5,.12),(6.4,.45),(7.6,1.0),(9.2,1.25)) if t<SH else 0; wg=ss((t-6.9)/.5)*(t<SH); wk=ss((t-7.6)/.4)*(t<SH-.35); wh=ss((t-8.2)/.4)*(t<SH)
    z=kf(t,(4.8,.94),(9.2,.94),(9.4,1.0),(10.8,1.03)); c.save(); cam(c,560,1150,z); hall(c,t,scr,wh,m='wow' if wh>.3 else 'happy')
    stop=t>=SH
    if not stop: g=dict(look=(.9,-.1),mk='smile' if t<6.2 else('wob' if t<7.4 else 'open'),mo=.7,brow=(-.2,-10),pup=.5 if t<6.5 else .4,legs=(max(0,st)*42,max(0,-st)*42)); j=dict(look=(.5,0),m='smile' if t<6.4 else 'open')
    else: g=dict(look=(.9,.0) if t<10.2 else(.8,-.1),mk='flat' if t<10.2 else 'smile',pup=.36 if t<10.2 else .5,brow=(-.3,-14)); j=dict(look=(.9 if t<10 else 0,0),m='flat' if t<10.2 else 'smile')
    carry(c,LX,LY-abs(st)*10,t,a=a,lean=.12*math.sin(w_)*(not stop),w=wg,g=g,j=j)
    if t<7.6: k=dict(look=(-.8,-.1),mk='smile',hl=(-92,-150-40*math.sin(t*9)),hr=(92,-150+40*math.sin(t*9)),brow=(0,-8))
    elif t<8.95: k=dict(look=(-.4,0),mk='open',mo=.8,pup=.4,brow=(-.3,-12),hl=(-92,-150),hr=(92,-150))
    elif t<9.9: k=dict(look=(-.7,0),mk='teeth',lid=.15,brow=(.4,6),hl=(-8,-160),hr=(60,-80))
    else: k=dict(look=(-.7,0),mk='smile',lid=.0,brow=(0,-6))
    KW(c,PX,PY-10*abs(math.sin(w_))*(t<8.6),t,wk,1.5,**k)
    if 9.35<t<10.2: drips(c,LX,1230,150,170,t,5)
    c.restore()
    if 5.35<t<6.4: text(c,'WIBBLE...',540,430,150,'#ffffff',rot=.03*math.sin(t*12),sc=pop(t,5.35,6.4))
    if 6.6<t<7.7: text(c,'WOBBLE...',540,430,170,'#ffd23f',rot=.05*math.sin(t*14),sc=pop(t,6.6,7.75))
    if 8.0<t<9.0: c.save(); shear(c,540,480,.25*math.sin(t*15)); text(c,'WOBBLE!!',540,430,178,'#ff7aa8',sc=pop(t,8.0,9.0)); c.restore()
    if 9.1<t<10.0: text(c,'SHHHH!',560,430,190,'#7fe3ff',rot=-.04,sc=pop(t,9.1,10.05,.1))
def s3(c,t): # 10.8-17
    LA=12.5; WB=13.15; IN=14.35; UP=15.9; scr=540; TX=LX+TKC[2][0]*GS+34; TY=LY+TKC[2][1]*GS-40
    z=kf(t,(10.8,1.0),(11.6,1.1),(13.1,1.2),(13.4,.96),(17,.96)); cx=kf(t,(10.8,560),(13.1,575),(13.4,560)); cy=kf(t,(10.8,1150),(11.6,1090),(13.1,1150),(13.4,1150))
    c.save(); cam(c,cx,cy,z,10*(WB<t<WB+.5),t); hall(c,t,scr,.0,m='wow' if WB<t<IN+.6 else 'happy')
    u=cl((t-10.8)/(LA-10.8)); fx_=TX+(1-u)*170*math.sin(t*3.6); fy=lerp(560,TY-JS*462,u)
    lean=0; a=0; sq=0
    if WB<t<IN: q=t-WB; lean=-.5*bump(t,WB,WB+.4)+1.05*ss((t-WB-.4)/.45); a=1.0*ss(q/.15)*(1-ss((t-WB-.5)/.4))
    elif IN<=t<UP: lean=1.05*(1-ss((t-IN)/.2)); a=.5*math.exp(-(t-IN)*2)+.18+.6*ss((t-15.5)/.4); sq=.13*ss((t-15.5)/.35)
    elif t>=UP: q=t-UP; a=.9*math.exp(-q*2.2); sq=-.14*math.exp(-q*5)*math.cos(q*20)
    look=((fx_-LX)/600,cl((fy-1200)/400,-1,1)) if t<LA else (.8,-.3)
    if t<WB: g=dict(look=look,mk='flat' if t<LA else 'wob',pup=.4,brow=(-.3,-12)); j=dict(look=(0,-1),m='flat' if t<LA else 'wob')
    elif t<UP: g=dict(look=(.9,-.1),mk='open',mo=.9 if t<IN else .7,pup=.36,brow=(-.3,-16),ear=.5*math.sin(t*20)*(t<IN)); j=dict(look=(.8,.2) if t<IN else(0,.9),m='open')
    else: g=dict(look=(.8,-.7) if t<16.5 else(.8,0),mk='open' if t<16.5 else 'grin',mo=.7,brow=(0,-14)); j=dict(look=(0,-1) if t<16.4 else(.3,0),m='grin',ek='happy' if t>16.4 else '')
    ins=None
    if IN+.12<t<UP:
        yum=t>14.95
        ins=lambda M: K(c,TX+10*math.sin(t*3),TY-20-10*math.sin(t*4),t,s=.78,tstretch=((30,-50),(100,-20),(118,-130),(74,-200)),shadow=False,rot=.12*math.sin(t*3),look=(math.sin(t*5)*.5,0),mk='chew' if yum else 'open',ek='happy' if yum else '',mo=.5,brow=(0,-10),hl=(-80,-150+16*math.sin(t*8)),hr=(80,-150-16*math.sin(t*8)))
    if ins: j=dict(m=None); 
    GW(c,LX,LY,t,0,trunk=TKC,**g); tray(c,TX,TY+6,.05*lean); jelly(c,TX,TY,JS,t,a,lean,sq,ins=ins,**j)
    if t<WB: feather(c,fx_,fy,.5*math.cos(t*3.6)*(1-u),.8)
    elif t<WB+1.6: q=t-WB; feather(c,TX-130*q-60,TY-440-160*q+260*q*q,q*3,.8)
    if t<IN+.12:
        if t<LA: k=dict(look=(-.4,-.9*(1-u)-.1),mk='flat',brow=(-.2,-8))
        elif t<WB+.35: k=dict(look=(-.8,-.5),mk='wob',brow=(-.3,-10),pup=.4)
        else: k=dict(look=(-.7,-.6),mk='open' if t<IN-.3 else 'teeth',mo=1,pup=.36,brow=(-.3,-14) if t<IN-.3 else(.3,3),hl=(-92,-215),hr=(20,-235))
        kq=ss((t-IN+.12)/.24); K(c,lerp(PX-20*ss((t-WB-.3)/.3),TX+90,kq),PY-150*kq,t,s=lerp(CS,.72,kq),**k)
    elif t>=UP:
        v=cl((t-UP)/.62); K(c,lerp(TX,PX,v),lerp(TY-300,PY,v)-430*math.sin(PI*v*.86)*(v<1),t,rot=2*PI*ss(v),look=(-.5,-.2),mk='open' if v<1 else 'grin',mo=.8,ek='happy' if t>16.75 else '',hl=(-88,-200),hr=(88,-200),brow=(0,-12))
        q=t-UP
        for i in range(12): R=random.Random(i); an=R.uniform(-2.8,-.3); e=q*R.uniform(.7,1.3); yy=TY-330+math.sin(an)*700*e+1500*e*e; yy<1800 and (el(c,TX+math.cos(an)*600*e,yy,15,17),fs(c,JC[i%3],4))
    c.restore()
    if 12.55<t<13.1: text(c,'tik.',540,430,110,'#ffffff',sc=pop(t,12.55,13.15,.08))
    if WB<t<14.3: text(c,'WHOOOAAA!',540,390,142,'#ffd23f',rot=.05*math.sin(t*16),sc=pop(t,WB,14.3,.12))
    if IN<t<15.1: text(c,'SCHLOOP!',540,400,185,'#3ee0c4',rot=-.05,sc=pop(t,IN,15.1,.12))
    if 15.15<t<15.9: text(c,'YUMMY!',540,400,180,'#ff7aa8',rot=.04*math.sin(t*12),sc=pop(t,15.15,15.95))
    if UP<t<16.9: text(c,'POP!',540,400,250,'#ffd23f',rot=.05,sc=pop(t,UP,16.95,.1))
TRP=18.0; BN=[19.15,19.95,20.75,21.55,22.35]
def bj(t,B,h=520): # bounce height
    for a,b in zip(B,B[1:]):
        if a<=t<b: u=(t-a)/(b-a); return h*4*u*(1-u)
    return 0
def bsq(t,B): return sum(.42*math.exp(-abs(t-b)*13)*(1 if t<b else math.cos((t-b)*22)) for b in B if abs(t-b)<.5)
def s4(c,t): # 17-22.6
    if t<TRP+.75:
        scr=540+260*(min(t,TRP)-17); w_=t*13; st=math.sin(w_)*(t<TRP); q=t-TRP; hx_=640+scr-(540+260)  # wrinkle position
        c.save(); cam(c,560,kf(t,(17,1150),(TRP,1150),(TRP+.4,1040)),kf(t,(17,.96),(TRP+.3,.9)),14*max(0,1-abs(q)*3)*(q>0),t); hall(c,t,scr,m='happy' if q<0 else 'wow')
        X=(540+260)-scr+LX+110; c.new_path(); c.move_to(X-95,1688); c.curve_to(X-50,1690,X-45,1625,X,1625); c.curve_to(X+45,1625,X+50,1690,X+95,1688); c.close_path(); fs(c,'#f0587f',7)
        if q<0: 
            carry(c,LX,LY-abs(st)*16,t,a=.35,lean=.1*math.sin(w_),g=dict(look=(.8,0),mk='grin',ek='happy' if t<17.8 else '',brow=(0,-12),legs=(max(0,st)*50,max(0,-st)*50)),j=dict(m='grin',ek='happy'))
            K(c,PX+6,PY-16*abs(math.sin(w_)),t,look=(.7,0),mk='grin',brow=(0,-8),hl=(-80,-150),hr=(92,-150+30*math.sin(w_)))
        else:
            r=.38*ss(q/.25); tk=TR(TKC,((90,-360),(280,-420),(400,-560)),ss(q/.2))
            K(c,PX+10,PY,t,look=(-.5,-1),mk='open',mo=1,pup=.34,brow=(-.3,-16),hl=(-90,-200),hr=(90,-200))
            G(c,LX+70*ss(q/.3),LY,t,rot=r,look=(.5,-1),mk='open',mo=1,pup=.34,brow=(-.3,-18),ear=.8,trunk=tk,legs=(60*ss(q/.2),0)); tray(c,650,1330-90*bump(q,0,.8),-.35)
            c.save(); c.translate(650+60*q,1400-1500*q+500*q*q); c.rotate(.5*q); jelly(c,0,0,JS,t,.5,sq=-.18*math.exp(-q*3),m='open',look=(.3,.8)); c.restore()
        c.restore()
        if 0<=q<.75: text(c,'OOPS!',540,1840 if 0 else 330,210,'#ff7aa8',rot=-.05,sc=pop(t,TRP,TRP+.78,.1))
        return
    q=t-18.75; scr=560+620*q; c.save(); cam(c,540,1090,.86); hall(c,t,scr,.25,hop=70,m='happy')
    B=[18.35]+BN+[23.15]; h=bj(t,B,620) if t>=BN[0] else 1050*(1-cl((t-18.75)/.4)**2); sq=bsq(t,BN); jx=560+90*math.sin(q*1.4); jy=1700-h
    el(c,jx,1712,190*(1-h/1100),24*(1-h/1100)); rgb(c,'#5b1f2f',.3); c.fill()
    w_=t*17; st=math.sin(w_)
    gx=205+60*math.sin(q*1.7); tk=((90,-360),(230,-430),(330+20*math.sin(t*9),-560)); G(c,gx,1610-abs(st)*26,t,look=(.7,-.8+1.2*(h<250)),mk='open',mo=.8,pup=.4,brow=(-.2,-14),ear=.5*math.sin(w_),rot=.1,trunk=tk,legs=(max(0,st)*60,max(0,-st)*60)); tx,ty=tipw(tk,gx,1610); tray(c,tx+24,ty-34-abs(st)*26,.12*math.sin(t*9),.8)
    K(c,955+20*math.sin(q*2),1770-30*abs(math.sin(w_+1)),t,look=(-.6,-.8+1.4*(h<250)),mk='open',mo=.9,pup=.4,brow=(-.2,-14),hl=(-90,-195-20*st),hr=(90,-195+20*st),rot=.1*math.sin(w_*.5))
    c.save(); c.translate(jx,jy); c.rotate(.13*math.sin(t*7.85/1.0)); jelly(c,0,0,.95,t,.35,sq=sq-.1*(h>60),m='grin' if t>19.6 else 'open',ek='happy' if t>19.9 else '',look=(0,.6)); c.restore()
    speed(c,t,12,.5); c.restore()
    for i,b in enumerate(BN[:4]):
        if b<t<b+.72: text(c,'BOING!',[330,740,350,720][i],[380,330,360,340][i],[150,165,180,200][i],['#ffffff','#ffd23f','#3ee0c4','#ff7aa8'][i],rot=[-.08,.07,-.06,.06][i],sc=pop(t,b,b+.72,.1))
FL=23.25; SPR=24.35; PB=[25.05,25.8,26.55,27.3,28.05,28.8]
def s5(c,t): # 22.6-28.6
    c.save(); cam(c,540,kf(t,(24.9,1130),(25.6,1010)),kf(t,(22.6,.95),(24.9,.95),(25.6,.8)),24*max(0,1-(t-FL)*3)*(t>FL),t)
    party=t>25.05; pre=t<FL; u=cl((t-22.6)/(FL-22.6)); hh=bj(t,PB,1); 
    hall(c,t,800,.8*(party)*.35,riv=0,carp=1)
    jm='wow' if t<24.9 else 'happy'; flyj=party and t>25.8
    judges(c,540,1470,t,jm,hop=0,w=.4*party,at=not flyj) if not flyj else judges_empty(c)
    if pre: jx=lerp(-150,540,u); jy=1720-900*4*u*(1-u)*.8-0; sq=-.1; a=.3; m='grin'
    elif t<SPR: jx,jy=540,1720; q=t-FL; sq=.72-.1*math.exp(-q*9)*math.sin(q*40); a=0; m='flat'
    else: jx,jy=540,1720; q=t-SPR; sq=.72*math.exp(-q*7)*math.cos(q*17); a=.9*math.exp(-q*1.5)+.15; m='grin'
    if party: sq=bsq(t,PB)*1.1; a=.35
    el(c,jx,1732,230,26); rgb(c,'#5b1f2f',.3); c.fill()
    S=.95 if not party else lerp(.95,1.55,back((t-25.05)/.4))
    # friends
    if not party:
        ar=ss((t-22.9)/.5); gx=lerp(-420,55,ar); sad=FL+.2<t<SPR
        G(c,gx+20,1600,t,look=(.9,.6),mk='grin' if t>SPR+.15 else 'open',mo=.8,pup=.36 if t<SPR+.15 else .5,brow=(-.4,-14) if t<SPR+.15 else(0,-14),ear=.5 if sad else .2)
        K(c,lerp(1500,935,ar),1690,t,look=(-.8,.5),mk='grin' if t>SPR+.15 else 'open',mo=.8,pup=.36 if t<SPR+.15 else .55,brow=(-.4,-12) if t<SPR+.15 else(0,-10),hl=(-60,-190),hr=(60,-190))
    jelly(c,jx,jy,S,t,a,0,sq,m=m if not(FL<t<SPR) else 'flat',ek='happy' if party else('shut' if FL<t<24.0 else ''),look=(0,-.5 if t<SPR else 0))
    if party:
        top=1720-S*420*(1-max(0,sq)); fu=ss((t-25.05)/.3)
        def fly_(x,ph,H,x0,y0,fn): 
            tt=t-ph; h=bj(tt,PB,H) if tt>=PB[0] else 0; e=ss((t-25.05-ph*.0)/.55); X=lerp(x0,x,e); Y=lerp(y0,top+150,e)-h; fn(X,Y)
        fly_(350,0,430,75,1600,lambda X,Y: G(c,X,Y,t,shadow=False,look=(.3,-.2),mk='grin',ek='happy',brow=(0,-16),ear=.8*math.sin(t*9),rot=.22*math.sin(t*4.2),trunk=((80,-330),(190,-450),(230+30*math.sin(t*9),-580)),legs=(26,10)))
        fly_(745,.25,560,935,1690,lambda X,Y: K(c,X,Y,t,shadow=False,mk='grin',ek='happy',rot=(2*PI*ss(((t-.25-25.8)%.75)/.75) if t>26.05 else 0),hl=(-92,-200),hr=(92,-200)))
        if flyj:
            for i,k in enumerate(JU): 
                d=.12+i*.22; x=[95,560,985][i]; h=bj(t-d,PB,520+i*90) if t-d>=PB[1] else 0; X=lerp(290+i*250,x,ss((t-25.8)/.5)); Y=[1840,1330,1850][i]-h; c.save(); c.translate(X,Y); c.rotate(.3*math.sin(t*5+i)); critter(c,k,0,0,1.6,t,'happy',1); k=='tort' and specs(c,0,-112*1.6,1.6); c.restore()
    c.restore()
    if FL<t<24.2: text(c,'SPLAT!',540,330,220,'#ff7aa8',rot=-.05,sc=pop(t,FL,24.25,.1))
    if SPR<t<25.3: text(c,'BOIOIOING!',540,330,165,'#3ee0c4',rot=.05*math.sin(t*22),sc=pop(t,SPR,25.3,.1))
    if 25.6<t<28.4: text(c,'WHEEEEE!',540,290,185,'#ffd23f',rot=.05*math.sin(t*8.4),sc=pop(t,25.6,28.45))
def judges_empty(c): 
    o=JU[:]; JU[:]=[]
    try: judges(c,540,1470,0)
    finally: JU[:]=o
def ros(c,x,y,k):
    c.save(); c.translate(x,y); c.scale(k,k); [limb(c,q*10,20,q*26,82,20,'#2f7fd1',0,5) for q in(-1,1)]; star(c,0,0,62,OUT,0,12,.82); star(c,0,0,55,'#4a9be8',0,12,.82); el(c,0,0,32,32); fs(c,'#ffffff',5); text(c,'1',0,0,44,'#ff5f6d',lw=.12); c.restore()
def s6(c,t): # 28.6-32.8
    CT=(29.2,29.6,30.0); joy=t>30.4; hop=abs(math.sin(t*8.6))*46*joy
    c.save(); cam(c,540,1130,kf(t,(28.6,1.0),(30.3,1.05),(30.6,.94))); hall(c,t,800,riv=0); judges(c,540,1430,t,'happy',cards=[back((t-q)/.25) if t>q else 0 for q in CT],w=0)
    G(c,205,1700-hop,t,look=(.6,-.6) if not joy else(.2,0),mk='open' if not joy else 'grin',mo=.6,ek='heart' if joy else '',brow=(0,-14),ear=.5*math.sin(t*14)*joy,trunk=REST if not joy else((60,-300),(170,-420),(210+20*math.sin(t*12),-540)))
    K(c,900,1760-hop*1.2,t,look=(-.5,-.8) if not joy else(-.2,0),mk='open' if not joy else 'grin',mo=.6,ek='heart' if joy else '',hl=(-60,-80) if not joy else(-88,-200),hr=(60,-80) if not joy else(88,-200),brow=(0,-10))
    jelly(c,565,1800,.88,t,.25+.4*joy,sq=.08*math.sin(t*17)*joy,m='grin',ek='happy' if joy else '',look=(0,-1))
    if joy: # rosette
        ros(c,565,1740,back((t-30.4)/.3)); conf(c,t)
    c.restore()
    if joy: text(c,'WINNERS!',540,300,190,'#ffd23f',rot=-.04+.02*math.sin(t*12),sc=pop(t,30.45,32.75))
def s7(c,t): # 32.8-43.4
    WT=34.7; SL=36.15; GU=37.0; TB=38.0
    wl=1.1*ss((t-TB)/.35); wk=ss((t-39.2)/.4); wa=ss((t-39.9)/.5); wz=ss((t-40.5)/.5)
    c.save(); sc_=.045*wz*math.sin(t*15)*(1-ss((t-42)/.5)); shear(c,540,1920,sc_)
    cam(c,kf(t,(32.8,540),(34.6,540),(34.9,545),(38.8,545),(39.2,540)),kf(t,(32.8,1150),(34.9,1200),(39.2,1140)),kf(t,(32.8,1.0),(34.5,1.0),(34.9,1.05),(38.8,1.05),(39.3,.94)),0,t); hall(c,t,800,wa,riv=0)
    judges(c,560,1400,t,'happy',w=wa,hop=30*(t<34.5)); jelly(c,600,1890,.66,t,.2+.8*wa,m='grin',ek='happy' if t<34.6 or t>39.9 else '',look=(-.4,-.6)); ros(c,600,1843,.8)
    tx,ty=LX+300,1560
    HT=((70,-330),(220,-250),((tx-LX-10)/GS,(ty+30-1680)/GS)); MO=((70,-280),(190,-200),(235,-300))
    sip=ss((t-SL)/.7)
    if t<34.6: g=dict(look=(.8,-.1),mk='grin',ek='happy' if t<34.0 else '',brow=(0,-14),ear=.4*math.sin(t*12))
    elif t<35.6: g=dict(look=(.9,.1),mk='open',mo=.5,pup=.4,brow=(-.2,-14))
    elif t<SL: g=dict(look=(.9,.2) if t<35.9 else(.0,.0),mk='grin',lid=.25,brow=(.2,-2))
    elif t<GU: g=dict(look=(.8,.1),mk='chew',ek='happy',brow=(0,-12))
    elif t<TB: g=dict(look=(0,0),mk='smile',ek='happy' if t<37.6 else '',brow=(0,-10),tum=.35)
    elif t<39.2: g=dict(look=(0,.9),mk='open',mo=.6,pup=.4,brow=(-.2,-14),tum=.35)
    else: g=dict(look=(0,0),mk='grin',ek='happy',brow=(0,-14),tum=.35)
    tk=HT if t<GU else TR(HT,REST,ss((t-GU)/.3)); wt=1.5*ss((t-WT)/.2) if t<SL+.1 else 1.2
    held=t<SL+.7
    if t<33.3: v=back((t-32.8)/.5); tk=TR(REST,HT,v)
    bul=None
    if SL+.1<t<GU+.1: bul=1-((t*2.6)%1)
    GW(c,LX,1680,t,wl,0,trunk=tk,bulge=bul,**g)
    if wl>.1:
        for k in range(2): q=((t*1.6+k/2)%1); 
        for sx in(-1,1): 
            for k in(0,1): c.new_path(); c.arc(LX,1525,(172+26*k),(-.35 if sx>0 else PI-.35),(.35 if sx>0 else PI+.35)); rgb(c,'#ffffff',.85); c.set_line_width(9); c.stroke()
    if held:
        X,Y=tipw(tk,LX,1680); s=(1-sip)*.95
        if sip<.98: c.save(); trophy(c,X+22+(0 if sip==0 else 0),Y-22+0*sip,max(.02,s),t,wt if t>WT else 0); c.restore()
        if t<34.4: sparkles(c,X+20,Y-140,170,t,7,34)
    if t<34.6: k=dict(look=(-.7,0),mk='grin',ek='happy',hl=(-88,-200),hr=(88,-200),brow=(0,-10))
    elif t<GU: k=dict(look=(-.9,.0),mk='open',mo=.6 if t<SL else 1,pup=.4,brow=(-.2,-12))
    elif t<39.0: k=dict(look=(0,0) if t<TB else(-.9,.2),mk='flat',lid=.35 if t<TB else 0,brow=(.1,0) if t<TB else(-.2,-10))
    else: k=dict(look=(0,0),mk='grin' if t>39.7 else 'open',ek='happy' if t>39.7 else '',mo=.7,brow=(0,-12),hl=(-88,-150),hr=(88,-150))
    KW(c,890,1740-abs(math.sin(t*9))*36*(t<34.4),t,wk,1.2,**k)
    c.restore()
    if 33.0<t<34.4: text(c,'HOORAY!',540,640,180,'#ffd23f',rot=-.04+.02*math.sin(t*12),sc=pop(t,33.0,34.45))
    if 34.8<t<35.9: text(c,'JELLY?!',540,640,185,'#3ee0c4',rot=.05*math.sin(t*15),sc=pop(t,34.8,35.95))
    if SL<t<GU-.05: text(c,'SLUUURP!',540,640,175,'#ff7aa8',rot=.02*math.sin(t*30),sc=pop(t,SL,GU))
    if GU<t<37.8: text(c,'GULP!',540,640,190,'#ffffff',rot=-.05,sc=pop(t,GU,37.85,.1))
    if TB+.1<t<39.2: text(c,'WIBBLE...',540,640,150,'#ffffff',rot=.05*math.sin(t*15),sc=pop(t,TB+.1,39.25))
    if 39.7<t<41.7: c.save(); shear(c,540,380,.25*math.sin(t*15)); text(c,'WOBBLE!!',540,640,178,'#ffd23f',sc=pop(t,39.7,41.75)); c.restore()
    if t>41.9:
        q=ss((t-41.9)/.55); r=lerp(1700,560,q); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path()
        for i in range(80): an=i*2*PI/80; rr_=r*(1+.025*math.sin(an*5+t*13)); c.line_to(540+rr_*math.cos(an),1370+rr_*math.sin(an))
        c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>42.2: c.save(); shear(c,540,560,.12*math.sin(t*13)); text(c,'LADDOO GANG',540,540,122,'#ffd23f',sc=back((t-42.2)/.25)); c.restore()
ep1.BREAKS=[0,4.8,10.8,17.0,22.6,28.6,32.8,43.6]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

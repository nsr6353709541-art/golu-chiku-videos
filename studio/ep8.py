import inspect, ep1, ep2, ep3, ep4, ep5
from ep5 import *
from ep6 import TR, REST, tipw
G=ep4.G; K=ep4.K
JAM,JAMD,JAML='#ff3f7f','#c91f5c','#ff9dbf'
# ---------- beach
def sail(c,x,y,s,f):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,0); c.line_to(0,-130); rgb(c,OUT); c.set_line_width(8); c.stroke()
    c.new_path(); c.move_to(8,-126); c.curve_to(70,-90,74,-50,70,-22); c.line_to(8,-22); c.close_path(); fs(c,f,5); c.new_path(); c.move_to(-8,-110); c.line_to(-8,-22); c.line_to(-50,-22); c.close_path(); fs(c,'#ffffff',5)
    c.new_path(); c.move_to(-66,-10); c.line_to(76,-10); c.line_to(50,22); c.line_to(-44,22); c.close_path(); fs(c,'#c8543f',5); c.restore()
def cpalm(c,x,y,s,t,lean=1):
    c.save(); c.translate(x,y); c.scale(s*lean,s); P=((0,0),(30,-200),(50,-380),(140,-520)); tube(c,P,lambda u:30-12*u,'#b97a45',6)
    for i in range(1,8): q=bez(tuple(P),i/8); w=26-10*i/8; c.move_to(q[0]-w,q[1]+4); c.line_to(q[0]+w,q[1]-4)
    rgb(c,'#8a5328'); c.set_line_width(5); c.stroke(); sw=.05*math.sin(t*1.5+x)
    for a,f in((-2.75,'#2f9e5b'),(-.4,'#2f9e5b'),(-2.1,'#43b86c'),(-1.05,'#43b86c'),(.25,'#3aab62'),(2.9,'#3aab62')):
        c.save(); c.translate(140,-520); c.rotate(a+sw); c.new_path(); c.move_to(0,0); c.curve_to(80,-70,180,-50,250,40); c.curve_to(170,20,90,30,0,0); c.close_path(); fs(c,f,6); c.restore()
    for a,b in((118,-498),(158,-492),(138,-478)): el(c,a,b,21,21); fs(c,'#8a5328',5)
    c.restore()
def beach(c,t,scr=0,palms=1,x0=-1800,x1=3000):
    g=cairo.LinearGradient(0,-500,0,1150); g.add_color_stop_rgb(0,*hx('#2fa8ea')); g.add_color_stop_rgb(1,*hx('#d3f6ff')); c.rectangle(x0,-2600,x1-x0,3800); c.set_source(g); c.fill()
    for r,a in((150,.3),(118,.5)): el(c,870,300,r,r); rgb(c,'#fff2a0',a); c.fill()
    el(c,870,300,86,86); fs(c,'#ffdf4d',7)
    for i in range(8): cloud(c,(i*470-scr*.05+t*6)%3760-1300,330+(i*173%3)*170,.75+.15*(i%3))
    for x,w,h_ in((-200,300,120),(330,220,80),(1500,340,130)): el(c,x-scr*.08,1112,w,h_); fs(c,'#7fc9a0',6)
    c.rectangle(x0,1100,x1-x0,400); rgb(c,'#1fb3cf'); c.fill(); c.move_to(x0,1100); c.line_to(x1,1100); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for i,(x,s,f) in enumerate(((160,.75,'#ffd23f'),(760,.55,'#ff7aa8'),(1700,.8,'#ffd23f'))): sail(c,(x+t*9-scr*.15+900)%3600-900,1128+5*math.sin(t*2+i),s,f)
    for j,(y,f) in enumerate(((1165,'#48cde0'),(1222,'#7fe3ee'))):
        c.new_path(); c.move_to(x0,1500); 
        for i in range(int((x1-x0)/60)+1): x=x0+i*60; c.line_to(x,y+9*math.sin(x*.018+t*(1.8+.5*j)+j+scr*.012))
        c.line_to(x1,1500); c.close_path(); rgb(c,f); c.fill()
    e=16*math.sin(t*1.4)
    for d,f in((0,'#ffffff'),(24,'#f0d08a'),(46,'#ffe3a3')):
        c.new_path(); c.move_to(x0,4600)
        for i in range(int((x1-x0)/40)+1): x=x0+i*40; c.line_to(x,1282+e*(d<30)+d+10*abs(math.sin((x+scr)*.013+(d<30)*t*.4)))
        c.line_to(x1,4600); c.close_path(); rgb(c,f); c.fill()
    if palms:
        for i in range(6): x=(i*930-scr*.8+300)%5580-1500; cpalm(c,x-370,1400,1.25+.15*(i%2),t+i,1 if i%2 else -1)
    R=random.Random(5)
    for i in range(46): x=(R.uniform(0,4600)-scr)%4600-1700; y=R.uniform(1380,2300); el(c,x,y,R.uniform(8,26),5); rgb(c,'#efc877'); c.fill()
    for i in range(9): x=(i*511-scr)%4600-1700; y=1440+(i*197%5)*95; c.new_path(); c.arc(x,y,20,PI,2*PI); c.close_path(); fs(c,['#ffb3c6','#ffffff','#c9b6f2'][i%3],4); [ (c.move_to(x,y-2),c.line_to(x+k*10,y-16)) for k in(-1,0,1)]; rgb(c,OUT,.5); c.set_line_width(3); c.stroke()
# ---------- props (origin bottom centre)
def goo(c,x,y,r,t=0,dr=1):
    for d in(6,0):
        rgb(c,OUT if d else JAM)
        for k,(a,b,q) in enumerate(((0,0,1),(-.75,.1,.6),(.75,.15,.62),(.1,-.4,.7))): el(c,x+a*r,y+b*r,r*q+d,r*q*.85+d); c.fill()
        if dr:
            for k,q in enumerate((-.6,.1,.7)): L_=r*(.9+.35*math.sin(t*2.2+k*2)); limb(c,x+q*r,y,x+q*r,y+L_,r*.22+(d*2),OUT if d else JAM,0,0)
    el(c,x-r*.35,y-r*.35,r*.24,r*.14,-.5); rgb(c,'#ffffff',.8); c.fill()
def strand(c,x0,y0,x1,y1,w=20):
    m=((x0+x1)/2,(y0+y1)/2); d=math.hypot(x1-x0,y1-y0); w=w*(1-min(.65,d/600)); sg=min(60,20+d*.1)
    for ww,f in((w+12,OUT),(w,JAM)): c.new_path(); c.move_to(x0,y0); c.curve_to(m[0],m[1]+sg,m[0],m[1]+sg,x1,y1); rgb(c,f); c.set_line_width(ww); c.stroke()
def jar(c,x,y,s=1,rot=0,lv=1):
    "mouth at y-184*s"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    rr(c,-82,-160,164,160,34); fs(c,'#e6f7ff',7); hh=132*lv
    if lv>.05: c.save(); rr(c,-74,-152,148,146,28); c.clip(); c.rectangle(-90,-6-hh,180,hh+10); rgb(c,JAM); c.fill(); el(c,0,-6-hh,78,9); rgb(c,JAML); c.fill(); c.restore()
    rr(c,-70,-186,140,34,12); fs(c,'#ffffff',6); el(c,0,-184,64,13); fs(c,JAM if lv>.6 else JAMD,5)
    rr(c,-56,-112,112,74,14); fs(c,'#fff6dc',5); c.new_path(); c.move_to(0,-46); c.curve_to(-40,-66,-34,-98,0,-90); c.curve_to(34,-98,40,-66,0,-46); c.close_path(); fs(c,'#ff4458',5)
    for a in(-.7,0,.7): el(c,14*math.sin(a),-92-4*math.cos(a),5,10,a); rgb(c,'#3f9f4d'); c.fill()
    for a,b in((-13,-76),(12,-78),(0,-64)): el(c,a,b,2.5,4); rgb(c,'#ffe08a'); c.fill()
    c.new_path(); c.move_to(-62,-136); c.line_to(-62,-116); rgb(c,'#ffffff'); c.set_line_width(9); c.stroke(); c.restore()
def jar_on(c,x,y,a,s=1): c.save(); c.translate(x,y); c.rotate(a-PI/2); jar(c,0,150*s,s,0,.55); c.restore()
def cloth_(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s*.42); q=lambda: (c.new_path(),c.move_to(-300,-170),c.line_to(300,-170),c.line_to(380,170),c.line_to(-380,170),c.close_path()); q(); fs(c,'#ffffff',0); c.save(); q(); c.clip()
    for i in range(-4,5):
        if i%2: c.move_to(i*86-34,-170); c.line_to(i*86+34,-170); c.line_to(i*109+43,170); c.line_to(i*109-43,170); c.close_path(); rgb(c,'#4a9be8',.75); c.fill()
    for y_ in(-130,0,120): c.rectangle(-400,y_-28,800,56); rgb(c,'#4a9be8',.5); c.fill()
    c.restore(); q(); c.restore(); rgb(c,OUT); c.set_line_width(7); c.stroke()
def bread(c,x,y,s=1,rot=0,jam=0,bite=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.push_group(); c.new_path(); c.move_to(-44,0); c.line_to(-44,-48); c.curve_to(-78,-96,-26,-108,0,-98); c.curve_to(26,-108,78,-96,44,-48); c.line_to(44,0); c.close_path(); fs(c,'#ffe6b0',8,'#c9803a')
    if jam: el(c,0,-50,34,32); el(c,-14,-68,18,16); rgb(c,JAM); c.fill()
    if bite: c.set_operator(cairo.OPERATOR_CLEAR); [ (el(c,40-14*k,-96+26*k*(k<2),25,25),c.fill()) for k in range(3)]; c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint(); c.restore()
def bball(c,r=66,a=0):
    c.save(); c.translate(0,-r); c.rotate(a); el(c,0,0,r,r); fs(c,'#ffffff',7)
    for i in range(3): q=i*2*PI/3; c.new_path(); c.move_to(0,0); c.arc(0,0,r-3,q,q+PI/3); c.close_path(); rgb(c,['#ff4458','#ffd23f','#2f7fd1'][i]); c.fill()
    el(c,0,0,12,12); fs(c,'#ffffff',4); el(c,0,0,r,r); rgb(c,OUT); c.set_line_width(7); c.stroke(); c.restore()
def bucket(c):
    c.new_path(); c.arc(0,-104,70,PI,2*PI); rgb(c,OUT); c.set_line_width(15); c.stroke_preserve(); rgb(c,'#ffffff'); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-88,-112); c.line_to(-62,0); c.line_to(62,0); c.line_to(88,-112); c.close_path(); fs(c,'#ffd23f',7); rr(c,-97,-126,194,26,12); fs(c,'#ff8a2b',6); el(c,-24,-62,9,9); el(c,24,-62,9,9); rgb(c,'#ff8a2b'); c.fill(); c.new_path(); c.arc(0,-52,20,.3,PI-.3); c.set_line_width(7); c.stroke()
def sstar(c,t=0):
    c.save(); c.translate(0,-50); c.new_path()
    for i in range(10): a=i*PI/5; q=62 if i%2==0 else 30; c.line_to(q*math.sin(a),-q*math.cos(a))
    c.close_path(); rgb(c,OUT); c.set_line_width(26); c.stroke_preserve(); rgb(c,'#ff9a4d'); c.set_line_width(13); c.stroke_preserve(); c.fill()
    for q in(-1,1): el(c,q*13,-5,6,8); rgb(c,OUT); c.fill()
    c.new_path(); c.arc(0,6,10,.2,PI-.2); c.set_line_width(5); c.stroke(); c.restore()
def crab(c,x,y,s,t,up=0,walk=0,m=0):
    c.save(); c.translate(x,y); c.scale(s,s); f='#ff5a4a'
    for q in(-1,1):
        for k in range(3): o=8*math.sin(t*18+k*2)*walk; limb(c,q*40,-28,q*(70+k*8-14*k+o),-2,9,f,q*8,5)
        hy=-60-46*up+6*math.sin(t*12+q)*up; limb(c,q*48,-44,q*78,hy,11,f,0,5); el(c,q*84,hy-16,24,22); fs(c,f,6); c.new_path(); c.move_to(q*84,hy-16); c.line_to(q*78,hy-42); c.line_to(q*98,hy-38); c.close_path(); rgb(c,OUT); c.fill()
        limb(c,q*18,-70,q*20,-88,7,f,0,4)
    el(c,0,-42,62,40); fs(c,f,6)
    for q in(-1,1): el(c,q*20,-98,16,16); fs(c,'#ffffff',5); el(c,q*20+3,-96,7,8); rgb(c,OUT); c.fill()
    if m!=2: # sunglasses
        for q in(-1,1): rr(c,q*20-19,-108,38,24,9); fs(c,'#2b1740',4)
        c.move_to(-8,-100); c.line_to(8,-100); rgb(c,OUT); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(0,-44,16,.2,PI-.2); rgb(c,OUT); c.set_line_width(6); c.stroke(); c.restore()
def chair(c,t,cr=1):
    limb(c,-70,0,60,-110,14,'#c98a4a',0,6); limb(c,70,0,-50,-110,14,'#c98a4a',0,6)
    c.new_path(); c.move_to(-120,-230); c.curve_to(-70,-120,-40,-70,110,-84); c.line_to(112,-56); c.curve_to(-60,-40,-100,-90,-146,-216); c.close_path(); fs(c,'#8f6cd6',7)
    for u in(.25,.5,.75): q=bez(((-133,-222),(-85,-105),(-50,-55),(111,-70)),u); el(c,q[0],q[1],10,14,-.6); rgb(c,'#ffffff'); c.fill()
    if cr: crab(c,-4,-84,.95,t)
def parasol(c,t=0,sw=0):
    limb(c,0,0,0,-420,15,'#ffffff',0,6); c.save(); c.translate(0,-370); c.rotate(sw); w,h_=250,170
    c.new_path(); c.move_to(-w,0); c.curve_to(-w*.9,-h_*1.35,w*.9,-h_*1.35,w,0)
    for i in range(5): u=w-i*w*.4; c.curve_to(u-w*.1,28,u-w*.3,28,u-w*.4,0)
    c.close_path(); fs(c,'#ffffff',8); c.save(); c.new_path(); c.move_to(-w,0); c.curve_to(-w*.9,-h_*1.35,w*.9,-h_*1.35,w,0); c.curve_to(w*.5,30,-w*.5,30,-w,0); c.clip()
    for a,b in((-w,-.6*w),(-.2*w,.2*w),(.6*w,w)): c.new_path(); c.move_to(a,22); c.curve_to(a*.95,-h_*.7,a*.3,-h_*.98,0,-h_-6); c.curve_to(b*.3,-h_*.98,b*.95,-h_*.7,b,22); c.close_path(); rgb(c,'#ff5d7e'); c.fill()
    c.restore(); el(c,0,-h_,15,15); fs(c,'#ffd23f',5); c.restore()
def ring_(c,part='all',rx=170,ry=62):
    for a0,a1 in(((0,PI),) if part=='front' else ((PI,2*PI),) if part=='back' else ((0,2*PI),)):
        for w,f in((68,OUT),(54,'#ffffff')): c.save(); c.scale(rx,ry); c.new_sub_path(); c.arc(0,0,1,a0,a1); c.restore(); rgb(c,f); c.set_line_width(w); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        for i in range(8):
            q=i*PI/4+.12
            if a0<=q+.2<=a1: c.save(); c.scale(rx,ry); c.new_sub_path(); c.arc(0,0,1,q,min(a1,q+.4)); c.restore(); rgb(c,'#2fbfa8'); c.set_line_width(54); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
def boat(c,t=0,ins=None):
    c.new_path(); el(c,0,-104,236,20); fs(c,'#8a4b25',6)
    if ins: ins()
    c.new_path(); c.move_to(-290,-138); c.curve_to(-170,-92,170,-92,290,-138); c.curve_to(240,-20,180,0,120,0); c.line_to(-120,0); c.curve_to(-180,0,-240,-20,-290,-138); c.close_path(); fs(c,'#e2694f',8)
    c.new_path(); c.move_to(-272,-104); c.curve_to(-160,-58,160,-58,272,-104); rgb(c,'#ffffff'); c.set_line_width(16); c.stroke(); el(c,-150,-36,15,15); el(c,150,-36,15,15); fs(c,'#ffd23f',5)
def itm(c,n,x,y,rot=0,t=0,s=1,ins=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if n=='ball': bball(c)
    elif n=='bucket': bucket(c)
    elif n=='star': sstar(c,t)
    elif n=='slip': slipper(c,0,-14)
    elif n=='ring': c.translate(0,-40); ring_(c)
    elif n=='chair': chair(c,t)
    elif n=='para': parasol(c,t)
    elif n=='boat': boat(c,t,ins)
    c.restore()
# where things stick on Laddoo (offset from his feet)
AT=dict(ball=(262,-196,0),bucket=(0,-578,PI+.06),star=(-196,-318,-.3),slip=(196,-372,.9),chair=(-215,-190,-.45),para=(165,-250,.55),boat=(0,-590,-.03),ring=(0,-118,0))
HOLD=((45,-300),(130,-335),(205,-325))
def jit(t,ta): u=t-ta; return .16*math.exp(-u*6)*math.sin(u*34) if u>0 else 0
def pile(c,x,y,t,T_,rot=0,kk=None,hop=0,legs=(0,0),lift=0,**g):
    "T_: name -> stick time. kk: Phudki pose if she is stuck on top"
    on=lambda n: n in T_ and t>=T_[n]
    el(c,x,y+4,210,26); rgb(c,'#8a5328',.28); c.fill()
    c.save(); c.translate(x,y-hop); c.rotate(rot)
    for n in('chair','para'):
        if on(n): a,b,r=AT[n]; goo(c,a*.62,b-20 if n=='chair' else b,38,t,0); itm(c,n,a,b,r+jit(t,T_[n]),t)
    if on('ring'): c.save(); c.translate(0,-118); ring_(c,'back'); c.restore()
    tk=g.pop('trunk',HOLD if on('ball') else REST); G(c,0,0,t,shadow=False,legs=legs,trunk=tk,**g)
    if on('ring'): c.save(); c.translate(0,-118); ring_(c,'front'); c.restore(); goo(c,-70,-60,24,t)
    if on('star'): a,b,r=AT['star']; goo(c,a+8,b-46,40,t); itm(c,'star',a,b,r+jit(t,T_['star']),t)
    if on('slip'): a,b,r=AT['slip']; goo(c,a+10,b,34,t); itm(c,'slip',a,b,r+jit(t,T_['slip']),t)
    if on('ball'): a,b,r=AT['ball']; a+=(tk[2][0]-HOLD[2][0])*GS; b+=(tk[2][1]-HOLD[2][1])*GS; goo(c,a-72,b-62,42,t); itm(c,'ball',a,b,jit(t,T_['ball']),t)
    if on('bucket'): a,b,r=AT['bucket']; goo(c,a,-462,34,t,0); itm(c,'bucket',a,b-lift,r+jit(t,T_['bucket']),t); lift>8 and [strand(c,q*62,-462,q*62,-462-lift,26) for q in(-1,0,1)]
    kp=lambda dy: K(c,0,dy,t,s=.92,shadow=False,**kk)
    if on('boat'): a,b,r=AT['boat']; goo(c,0,-588,40,t); itm(c,'boat',a,b,r+jit(t,T_['boat']),t,1,(lambda: kp(-66)) if kk is not None else None)
    elif kk is not None: goo(c,0,-582-lift,38,t); kp(-588-lift)
    c.restore()
def fly(c,n,t,ta,x0,y0,x,y,d=.4,h_=260):
    "item waits at x0,y0 then hops to Laddoo at x,y"
    a,b,r=AT[n]; u=cl((t-ta+d)/d)
    if t<ta: itm(c,n,lerp(x0,x+a,u),lerp(y0,y+b,u)-h_*math.sin(PI*u),r*u+(6.28*u if n in('star','slip','ball') else 0),t)
def stick(c,t,ta,x,y,s=150,rot=-.06): 
    if ta<t<ta+.8: text(c,'STICK!',x,y,s,'#ff7aa8',rot=rot,sc=pop(t,ta,ta+.8,.1))
LX,LY,PX,PY=255,1560,850,1590; JX,JY=545,1700
def picnic(c,j=1,b=1): cloth_(c,545,1716); b and (bread(c,408,1722,.8,-.1),bread(c,690,1724,.8,.12)); j and jar(c,JX,JY)
def s1(c,t): # 0-4.6
    z=kf(t,(0,1.95),(1.4,1.85),(2.0,1.04)); c.save(); cam(c,kf(t,(0,JX),(1.4,JX),(2,540)),kf(t,(0,1470),(1.4,1470),(2,1140)),z); beach(c,t)
    a=back((t-1.55)/.45); b=back((t-1.7)/.45); hop=abs(math.sin(t*9))*40*(t<2.9)
    K(c,lerp(1400,PX,b),PY-hop,t,look=(-.8,.5) if t<3.6 else(-.9,-.1),mk='grin' if t<3.6 else 'flat',ek='happy' if t<2.8 else '',hl=(-88,-200) if t<2.8 else(-60,-80),hr=(88,-200) if t<2.8 else(60,-80),brow=(0,-8) if t<3.6 else(.3,4))
    picnic(c)
    G(c,lerp(-320,LX,a),LY-hop,t,look=(.8,.8),ek='heart' if 2.9<t<4.1 else '',mk='grin',brow=(0,-12),ear=.4*math.sin(t*10)*(t<4),trunk=TR(REST,((40,-300),(150,-330),(200+20*math.sin(t*8),-330)),ss((t-3)/.5)))
    sparkles(c,JX,1600,150,t,7,30)
    if 2.9<t<4.4:
        for i in range(3): u=((t-2.9)*.8+i/3)%1; heart(c,LX+110+30*i,1120-u*190,24*math.sin(PI*u)+1,lw=4)
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE STICKY',540,370,140,'#ffffff',rot=-.04,sc=k); text(c,'JAM JAR!',540,545,190,'#ff7aa8',rot=-.04,sc=k)
DIP=((60,-340),(345,-470),(362,-90)); UPJ=((50,-320),(150,-360),(230,-330))
def s2(c,t): # 4.6-10.4
    P0=9.0; pull=7.6<t<P0; st=(.5+.5*math.sin(t*9-1.2))*ss((t-7.6)/.4)*pull; h=t-P0
    c.save(); cam(c,kf(t,(4.6,540),(5.3,500),(6.4,500),(7,540)),kf(t,(4.6,1140),(5.3,1240),(6.4,1240),(7,1160)),kf(t,(4.6,1.04),(5.3,1.3),(6.4,1.3),(7,1.08)),24*max(0,1-h*2.5) if h>0 else 0,t); beach(c,t)
    if t<5.3: tk=TR(REST,DIP,ss((t-4.65)/.6))
    elif t<6.25: tk=DIP
    elif t<P0: 
        tk=TR(DIP,UPJ,ss((t-6.25)/.4)); sh=30*math.sin(t*38)*(6.9<t<7.55)
        tk=(tk[0],(tk[1][0]+st*40,tk[1][1]-sh*.5),(tk[2][0]+st*110,tk[2][1]+sh))
    else: tk=TR(((50,-320),(80,-420),(60,-520)),((40,-300),(130,-330),(190+8*math.sin(t*6),-345)),back((t-P0)/.5))
    drink=5.35<t<6.25; bul=1-((t*2.2)%1) if drink else None
    if t<6.2: d=dict(look=(.8,.8),mk='smile',ek='happy' if drink else '',brow=(0,-12),tum=.2*ss((t-5.4)/.8))
    elif t<6.75: d=dict(look=(.8,.4),mk='grin',brow=(0,-12))
    elif t<P0: d=dict(look=(.8,.1),mk='wob' if not pull else 'teeth',ek='squeeze' if pull and st>.5 else '',pup=.38,brow=(-.35,-12),ear=.4*math.sin(t*40)*(t<7.55))
    elif t<9.5: d=dict(look=(.3,-.5),mk='open',mo=.9,pup=.34,brow=(-.2,-16),ear=.8*math.exp(-h*3))
    else: d=dict(look=(.8,.1),mk='wob',brow=(-.2,-8),pup=.45)
    cloth_(c,545,1716); bread(c,408,1722,.8,-.1); bread(c,690,1724,.8,.12)
    # Phudki
    kx=PX; k=dict(look=(-.8,.3),mk='flat',brow=(.3,2)) if t<6.3 else dict(look=(-.8,.1),mk='open',mo=.6,brow=(0,-12)); ky=PY; hl=(-60,-80); rot=0
    tx,ty=tipw(tk,LX,LY); a=.12*math.sin(t*38)*(6.9<t<7.55)
    if 7.3<t<P0: kx=lerp(PX,735+st*82,ss((t-7.3)/.3)); hl=((tx+125-kx)/CS,(ty-PY)/CS); rot=.16*st; k=dict(look=(-.8,.2),mk='teeth',ek='squeeze' if st>.5 else '',brow=(.35,4)); 
    if h>0:
        u=cl(h/.6); kx=lerp(810,900,u); ky=PY-150*math.sin(PI*u); rot=2*PI*ss(u); k=dict(look=(-.7,-.4),mk='open' if h<.9 else 'flat',mo=.8,brow=(-.2,-12)); hl=(-88,-190) if u<1 else(-60,-80)
    if not pull: K(c,kx,ky,t,rot=rot,hl=hl,hr=(88,-190) if 0<h<.6 else(60,-80),**k)
    G(c,LX,LY,t,trunk=tk,bulge=bul,rot=-.05*st,**d)
    if t<5.25: jar(c,JX,JY)
    elif t<6.25: jar(c,JX+4*math.sin(t*50)*drink,JY,1,0,1-.45*ss((t-5.4)/.8)); goo(c,JX,JY-182,20,t,0)
    elif t<P0: jar_on(c,tx+4,ty,lerp(PI/2,.05,ss((t-6.25)/.35))+a,1)
    else:
        u=cl(h/.85); jar(c,lerp(640,JX,u),lerp(ty+60,JY,u)-520*math.sin(PI*u*.9)*(u<1),1,(1-u)*7,.5); goo(c,tx+12,ty+4,40,t)
        goo(c,LX-112,1272,18,t,0); 
        for i in range(16): R=random.Random(i); an=R.uniform(-2.9,-.2); q=h*R.uniform(.7,1.4); yy=1290+math.sin(an)*800*q+1500*q*q; yy<1800 and (el(c,560+math.cos(an)*700*q,yy,15,18),fs(c,JAM,4))
    if pull: K(c,kx,ky,t,rot=rot,hl=hl,**k)
    c.restore()
    if 5.4<t<6.25: text(c,'SLUUURP!',560,430,160,'#ff7aa8',rot=-.04+.02*math.sin(t*30),sc=pop(t,5.4,6.35))
    if 6.75<t<7.55: text(c,'STUCK!',560,470,180,'#ffffff',rot=.05*math.sin(t*36),sc=pop(t,6.75,7.6))
    if 7.75<t<P0: text(c,'HNNNNG!',560,470,160,'#7fe3ff',rot=-.04+.02*math.sin(t*40),sc=back((t-7.75)/.15))
    if 0<h<.9: text(c,'POP!',560,480,240,'#ffd23f',rot=.05,sc=pop(t,P0,P0+.9,.1))
T3=dict(ball=11.25,bucket=12.6,star=13.1,slip=13.6)
G3=dict(ball=(585,1650),bucket=(95,1760),star=(430,1800),slip=(730,1800))
def s3(c,t): # 10.4-17.6
    X=330; ks=16.1; c.save(); cam(c,kf(t,(14.2,540),(15,470),(16.2,470),(17.4,420)),kf(t,(10.4,1140),(14.2,1140),(15,1090)),kf(t,(10.4,1.06),(14.2,1.06),(15,1.12),(17.4,1.22)),22*max(0,1-(t-ks)*3)*(t>ks),t); beach(c,t)
    if t<T3['ball']: tk=TR(((40,-300),(130,-330),(190,-345)),((50,-300),(170,-330),((585-66-X-24)/GS,(1575-LY)/GS)),ss((t-10.75)/.45))
    else: tk=TR(((50,-300),(170,-330),((585-66-X-24)/GS,(1575-LY)/GS)),HOLD,ss((t-T3['ball'])/.25))
    sh=11.6<t<12.15; spin=12.2<t<13.7; up=14.35; pl=14.9<t<ks; lift=0
    if pl: lift=70*(.5+.5*math.sin(t*10-1))*ss((t-14.9)/.4)
    if t<11.25: d=dict(look=(.8,.6),mk='grin',brow=(0,-12))
    elif sh: d=dict(ek='squeeze',mk='teeth',hrot=.09*math.sin(t*36),brow=(.2,0),ear=.5*math.sin(t*36))
    elif spin: d=dict(look=(math.sin(t*13),.0),mk='open',mo=.7,pup=.38,brow=(-.3,-12),ear=.6*math.sin(t*20))
    elif t<ks: d=dict(look=(.5,-.5) if t<14.7 else(0,-1),mk='flat' if not pl else 'wob',brow=(-.3,-8),ek='squeeze' if pl and lift>45 else '')
    else: d=dict(look=(0,-1) if t<17.1 else(.0,.0),mk='flat',lid=.3*(t>17.1),brow=(-.2,-6))
    for n in('bucket','star','slip'): 
        if t<T3[n]: el(c,G3[n][0],G3[n][1]+2,70,10); rgb(c,'#8a5328',.25*(t<T3[n]-.4)); c.fill(); t<T3[n]-.4 and itm(c,n,*G3[n],0,t)
    kk=None; ku=cl((t-up)/.45)
    if t<up: K(c,800,PY,t,look=(-.8,-.1),mk='open' if t<14 else 'teeth',mo=.6,brow=(-.2,-10) if t<14 else(.35,4),sq=.15*ss((t-14.1)/.2)); 
    if ku>=1: kk=dict(look=(0,1),mk='teeth',ek='squeeze' if lift>45 else '',hl=(-50,-14),hr=(50,-14),sq=.12-.002*lift,brow=(.35,4)) if t<ks else dict(look=(0,.95) if t<17.1 else(0,0),mk='open' if t<16.5 else('wob' if t<17.1 else 'flat'),lid=.3*(t>17.1),mo=.7,pup=.4,hl=(-50,-14),hr=(50,-14),brow=(-.3,-10),sq=.2*math.exp(-(t-ks)*5)*math.cos((t-ks)*24))
    pile(c,X,LY,t,T3,rot=.07*math.sin(t*13)*spin,trunk=tk,kk=kk,lift=lift,hop=30*abs(math.sin(t*9))*spin,**d)
    if t<T3['ball']: goo(c,X+tk[2][0]*GS+8,LY+tk[2][1]*GS,40,t); el(c,585,1652,70,10); rgb(c,'#8a5328',.25); c.fill(); itm(c,'ball',*G3['ball'],0,t)
    for n in('bucket','star','slip'): T3[n]-.4<=t<T3[n] and fly(c,n,t,T3[n],*G3[n],X,LY)
    if 0<ku<1: K(c,lerp(800,X,ku),lerp(PY,LY-588,ku)-200*math.sin(PI*ku),t,look=(-.5,.8),mk='open',hl=(-88,-200),hr=(88,-200),shadow=False)
    c.restore()
    stick(c,t,11.25,650,480,190); stick(c,t,12.6,620,400,160,.05); stick(c,t,13.1,265,690,120,-.1); stick(c,t,13.6,790,620,140,.08); stick(c,t,ks,560,300,190,-.04)
    if 14.95<t<ks: text(c,'PULLLL!',560,270,150,'#7fe3ff',rot=.03*math.sin(t*20),sc=pop(t,14.95,16.15))
T4={**{k:0 for k in T3},'ring':18.7,'chair':19.7,'para':20.7,'boat':21.9}
def scr4(t): return 330*(t-17.6)
def s4(c,t): # 17.6-23.6
    X,Y=440,1640; go=t<22.4; q=min(t,22.4); sc_=scr4(q)
    c.save(); cam(c,540,kf(t,(17.6,1120),(21.6,1120),(22.2,1060)),kf(t,(17.6,1.0),(18.4,.86),(21.6,.84),(22.3,.8)),20*max(0,1-(t-21.9)*2.5)*(t>21.9),t); beach(c,t,sc_)
    # watching friends pass by
    for i,(k_,x) in enumerate((('bunny',900),('chick',1330),('mouse',1900),('frog',2200))): critter(c,k_,x-sc_*.95,1500,1.35,t,'wow',.0)
    for n in('ring','chair','para','boat'):
        ta=T4[n]; d=.4
        if t<ta:
            gx=X+300+330*(ta-d-t) if t<ta-d else X+300; gy=1760 if n!='boat' else 1720
            t<ta-d and (el(c,gx,gy+3,130,14),rgb(c,'#8a5328',.25),c.fill()); fly(c,n,t,ta,gx,gy,X,Y,d,330)
    w=t*11*go; st=math.sin(w); sag=ss((t-22.0)/.3)
    big=t>22.0; d=dict(look=(.9,.1),mk='smile' if t<18.3 else 'wob',brow=(-.2,-8),pup=.46) if not big else dict(look=(0,-.9) if t<22.7 else(0,0),mk='wob',pup=.36,brow=(-.4,-14))
    for n in('ring','chair','para'): 
        if T4[n]<=t<T4[n]+.45: d=dict(look=(-.5 if n=='chair' else .4,-.2),mk='open',mo=.8,pup=.34,brow=(-.3,-16),ear=.6*math.exp(-(t-T4[n])*5))
    kk=dict(look=(.7,.4),mk='open' if big or (t*1.0)%1<.4 else 'flat',mo=.6,pup=.42,hl=(-50,-14) if not big else(-88,-195),hr=(50,-14) if not big else(88,-195),brow=(-.3,-10),rot=.05*math.sin(w))
    pile(c,X+18*math.sin(t*5)*sag,Y,t,T4,rot=.035*math.sin(w)*go+.06*math.sin(t*5)*sag,kk=kk,hop=16*abs(st)*go,legs=(max(0,st)*44,max(0,-st)*44) if go else(0,0),sq=.07*sag,**d); c.restore()
    for n,x,y,s_,r in(('ring',300,420,150,-.06),('chair',760,520,150,.05),('para',320,350,160,-.05)): stick(c,t,T4[n],x,y,s_,r)
    if 21.95<t<23.4: text(c,'SO HEAVYYY!',540,300,140,'#ffd23f',rot=.04*math.sin(t*9),sc=pop(t,21.95,23.45))
def wave_(c,h_,t,y=1290):
    if h_<20: return
    c.save(); c.rectangle(-2000,-3000,5000,3000+y); c.clip(); c.translate(560,y+30); k=h_/900
    def shp(o=0):
        c.new_path(); c.move_to(-1500,40); c.curve_to(-900,20,-640,-h_*.35,-430-o,-h_*.86); c.curve_to(-300,-h_*1.08-o,250,-h_*1.12-o,420+o,-h_*.84); c.curve_to(620,-h_*.35,900,20,1500,40); c.close_path()
    shp(); fs(c,'#37c3dc',9); c.save(); shp(); c.clip()
    for i in range(4): c.new_path(); c.move_to(-1200+i*40,60); c.curve_to(-700,-h_*.1,-420+i*60,-h_*.5,-250+i*80,-h_*.8); rgb(c,'#8be6f1',.65); c.set_line_width(20); c.stroke()
    c.restore()
    for d in(8,0):
        for i in range(9): u=i/8; x=lerp(-470,460,u); yy=-h_*(.84+.2*math.sin(PI*u))+10*math.sin(t*6+i); el(c,x,yy,82*k+20*min(1,k*4)+d,64*k+18*min(1,k*4)+d); rgb(c,OUT if d else '#ffffff'); c.fill()
    for q in(-1,1): el(c,q*110*k,-h_*.6,34*k,44*k); rgb(c,OUT); c.fill(); el(c,q*110*k-10*k,-h_*.6-14*k,12*k,14*k); rgb(c,'#ffffff'); c.fill(); el(c,q*200*k,-h_*.5,40*k,24*k); rgb(c,'#ff9db4',.9); c.fill()
    c.new_path(); c.arc(0,-h_*.54,70*k+1,.2,PI-.2); c.close_path(); fs(c,'#8f2440',7); c.restore()
OR=[('ball',0),('bucket',1),('star',2),('slip',3),('ring',4),('chair',5),('para',6),('boat',7)]
def s5(c,t): # 23.6-29
    if t<26.0:
        X,Y=540,1700; hh=lerp(0,1330,ss((t-24.0)/1.5)); fin=ss((t-25.6)/.4); see=t>24.5
        c.save(); cam(c,540,1090,.86,8*see,t); beach(c,t,scr4(22.4),palms=0); wave_(c,hh,t); [ (el(c,-900+i*90,1292+7*math.sin(t*5+i),62,17),rgb(c,'#ffffff'),c.fill()) for i in range(34)]
        kk=dict(look=(.2,-.3),mk='wob',brow=(-.3,-8),hl=(-60,-80)) if not see else dict(look=(0,-1),mk='open',mo=1,pup=.34,brow=(-.3,-16),hl=(-88,-195),hr=(88,-195))
        pile(c,X,Y,t,{k:0 for k in T4},rot=.04*math.sin(t*5),kk=kk,sq=.05,look=(0,0) if not see else(0,-1),mk='wob' if not see else 'open',mo=.8,pup=.4,brow=(-.35,-12))
        if fin>0:
            for i in range(11): x=-160+i*140; el(c,x,lerp(-500,1000,fin)+60*math.sin(i*2),220,240); rgb(c,'#ffffff'); c.fill()
            c.rectangle(-400,-1400,1900,lerp(900,2400,fin)); rgb(c,'#ffffff'); c.fill()
        c.restore()
        if 24.7<t<25.75: text(c,'HELLO!',540,1730,190,'#7fe3ff',rot=.04*math.sin(t*12),sc=pop(t,24.7,25.8))
        return
    q=t-26; c.save(); g=cairo.RadialGradient(540,1000,80,540,1000,1300); g.add_color_stop_rgb(0,*hx('#a9f3f7')); g.add_color_stop_rgb(1,*hx('#1f9fc9')); c.set_source(g); c.paint()
    for a in range(5):
        c.new_path()
        for i in range(50): r=60+i*27; an=a*2*PI/5+i*.09-t*4; c.line_to(540+r*math.cos(an),1000+r*math.sin(an))
        rgb(c,'#ffffff',.4); c.set_line_width(34); c.stroke()
    un=ss(q/1.6)
    for n,i in OR:
        if n in('boat','para','chair'): an=i*PI/4+t*2.9; r=lerp(170,430,un); itm(c,n,540+r*math.cos(an),1100+r*1.35*math.sin(an),t*2.2+i,t,.62)
    G(c,540+30*math.sin(t*5),1330,t,shadow=False,rot=.28*math.sin(t*6),ek='happy' if q>.7 else 'squeeze',mk='grin' if q>.7 else 'open',brow=(0,-10),ear=.6*math.sin(t*14),trunk=((60,-300),(170,-420),(230+30*math.sin(t*9),-540)),legs=(20+20*math.sin(t*12),20-20*math.sin(t*12)))
    an=t*2.9+.6; K(c,540+330*math.cos(an),1060+520*math.sin(an),t,s=.9,shadow=False,rot=t*2,ek='squeeze' if q<.8 else 'happy',mk='open' if q<.8 else 'grin',hl=(-95,-190),hr=(95,-190))
    for n,i in OR:
        if n not in('boat','para','chair'): an=i*PI/2.5+t*3.6+.3; r=lerp(140,370,un); itm(c,n,540+r*math.cos(an),1080+r*1.6*math.sin(an),t*3+i,t,.85)
    R=random.Random(3)
    for i in range(34): u=(t*R.uniform(.4,.9)+R.random())%1; r=R.uniform(14,46); el(c,R.uniform(0,1080)+30*math.sin(t*4+i),2000-u*2200,r,r); rgb(c,'#ffffff',.35); c.fill_preserve(); rgb(c,'#ffffff'); c.set_line_width(5); c.stroke()
    for i in range(9): u=q/1.4; u<1 and goo(c,540+math.cos(i*.7+t*3)*(120+420*u),1100+math.sin(i*.7+t*3)*(150+650*u),34*(1-u)+1,t,0)
    c.restore()
    if q<.3: rgb(c,'#ffffff',1-ss(q/.3)); c.paint()
    if 26.25<t<28.6: text(c,'SWISH!' if t<27.4 else 'SWOSH!',540,330,200,'#ffffff',rot=.06*math.sin(t*10),sc=pop(t,26.25,27.45) if t<27.4 else pop(t,27.4,28.65))
    if q>2.6: rgb(c,'#ffffff',ss((q-2.6)/.35)); c.paint()
def castle(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); f='#f0c06a'
    for a in(-86,86): c.rectangle(a-42,-150,84,150); fs(c,f,7); [ (c.rectangle(a-42+k*32,-172,20,24),fs(c,f,5)) for k in range(3)]
    c.rectangle(-62,-190,124,190); fs(c,'#f7d084',7); [ (c.rectangle(-62+k*40,-214,26,26),fs(c,'#f7d084',5)) for k in range(4) if k<4 and -62+k*40<62]
    c.new_path(); c.arc(0,-48,28,PI,2*PI); c.line_to(28,0); c.line_to(-28,0); c.close_path(); fs(c,'#a86a32',6); c.restore()
FR=[('bunny',905,1360),('mouse',1010,1375),('chick',95,1880),('frog',985,1860)]
def setup(c,t,ap=9,crb=1,j=1,b=1):
    "the tidy picnic after the wave; ap = seconds since reveal"
    p=lambda d: back((ap-d)/.35) if ap>d else 0
    def at(d,x,y,fn):
        k=p(d)
        if k>.01: c.save(); c.translate(x,y); c.scale(k,k); fn(); c.restore()
    beach(c,t,0,1)
    at(.35,850,1440,lambda: boat(c,t)); at(.0,545,1600,lambda: parasol(c,t,.03*math.sin(t*2)))
    at(.2,150,1420,lambda: castle(c,0,0,.95)); at(.5,150,1240,lambda: (c.scale(.8,.8),sstar(c,t)))
    return at
def s6(c,t): # 29-34.6
    ap=t-29.25; joy=t>30.2; hop=abs(math.sin(t*8.5))*50*joy*(t<34.0)
    c.save(); cam(c,540,1140,kf(t,(29,.98),(34.6,1.04))); at=setup(c,t,ap)
    for i,(k_,x,y) in enumerate(FR[:2]): u=back((t-31.0-.12*i)/.3) if t>31+.12*i else 0; u>0 and head(c,k_,x-90,y-20-90*u-hop*.3,1.25,'happy',t)
    if ap>.35: c.save(); c.translate(850,1440); c.scale(min(1,back((ap-.35)/.35)),1); c.rectangle(-300,-96,600,110); c.clip(); boat(c,t); c.restore()
    gk=back((t-29.75)/.35) if t>29.75 else 0
    at(.1,545,1716,lambda: cloth_(c,0,0)); at(.6,408,1722,lambda: bread(c,0,0,.8,-.1)); at(.7,690,1724,lambda: bread(c,0,0,.8,.12)); at(.65,JX,JY,lambda: jar(c,0,0,1,0,.5))
    G(c,LX+5,LY+20-hop,t,look=(math.sin(t*8),math.cos(t*8)) if t<30.1 else(.4,-.2),mk='open' if t<30.7 else 'grin',mo=.7,ek='happy' if t>31.2 else '',brow=(0,-14),ear=.4*math.sin(t*14)*joy,trunk=((60,-300),(170,-420),(210+20*math.sin(t*12),-540)) if joy else REST)
    K(c,PX,PY+20-hop*1.1,t,look=(-.6,-.2),mk='open' if t<30.7 else 'grin',mo=.7,ek='happy' if t>31.2 else '',hl=(-88,-200) if joy else(-60,-80),hr=(88,-200) if joy else(60,-80),brow=(0,-10))
    if t<30.4: drips(c,LX,1480,170,260,t,9); drips(c,PX,1530,80,200,t,6)
    at(.45,130,1890,lambda: itm(c,'chair',30,0,0,t,.9)); at(.55,900,1850,lambda: bball(c,66,t*0)); at(.75,650,1985,lambda: bucket(c)) 
    for i,(k_,x,y) in enumerate(FR[2:3]): pass
    if joy: sparkles(c,540,1350,430,t,10,40)
    c.restore()
    if t<29.45: rgb(c,'#ffffff',1-ss((t-29)/.45)); c.paint()
    if 30.25<t<32.3: text(c,'TA-DAAAA!',540,440,158,'#ffd23f',rot=-.04+.02*math.sin(t*12),sc=pop(t,30.25,32.35))
    if 32.5<t<34.4: text(c,'ALL CLEAN!',540,440,160,'#ffffff',rot=.04,sc=pop(t,32.5,34.45))
def s7(c,t): # 34.6-42.6
    hf=38.2; ls=t>=39.6; eat=36.6<t<37.7; stk=t>=38.75; pull_=39.0<t<41.0; st=(.5+.5*math.sin(t*8.5))*pull_
    c.save(); cam(c,540,kf(t,(34.6,1140),(35.4,1220),(38,1220),(38.6,1180)),kf(t,(34.6,1.04),(35.4,1.16),(38,1.16),(39,1.1),(41.2,1.04)),20*max(0,1-(t-hf)*4)*(t>hf),t); at=setup(c,t)
    for i,(k_,x,y) in enumerate(FR[:2]): head(c,k_,x-90,y-110,1.25,'wow' if 38.8<t<40.9 else 'happy',t)
    c.save(); c.translate(850,1440); c.rectangle(-300,-96,600,110); c.clip(); boat(c,t); c.restore()
    cloth_(c,545,1716); jx=JX; t<41.0 and None
    # crab sneaks off with the jar
    cw=ss((t-39.2)/2.6); taken=t>39.2
    if t<35.0: bread(c,408,1722,.8,-.1)
    if t<35.3: bread(c,690,1724,.8,.12)
    if not taken: jar(c,JX,JY,1,0,.5)
    # Laddoo: trunk holds bread; then high five
    H5=((60,-320),(230,-400),((575-LX)/GS,(1285-LY)/GS)); HB=((40,-300),(150,-280),(190,-335)); MO=((60,-260),(110,-170),(30,-300))
    if t<35.0: tk=TR(REST,((60,-300),(200,-300),((400-LX)/GS,(1650-LY)/GS)),ss((t-34.6)/.4))
    elif t<35.5: tk=TR(((60,-300),(200,-300),((400-LX)/GS,(1650-LY)/GS)),HB,ss((t-35)/.5))
    elif t<36.3: tk=HB
    elif t<37.6: tk=TR(HB,MO,ss((t-36.3)/.3))
    elif t<hf: tk=TR(REST,H5,ss((t-37.75)/.42)**2)
    else: tk=(H5[0],(H5[1][0]-60*st,H5[1][1]-20*st),(H5[2][0]-90*st,H5[2][1]))
    tx,ty=tipw(tk,LX,LY)
    lau=t>40.7
    if t<36.5: d=dict(look=(.6,.3),mk='grin',brow=(0,-12))
    elif t<37.6: d=dict(look=(.2,-.3),mk='chew',ek='happy',brow=(0,-12))
    elif t<hf+.5: d=dict(look=(.8,-.1),mk='grin',ek='happy' if t>hf else '',brow=(0,-14))
    elif not lau: d=dict(look=(.8,.1),mk='wob' if not st>.6 else 'teeth',pup=.36,brow=(-.35,-12),rot=-.06*st)
    else: d=dict(ek='happy',mk='grin',sq=.04*math.sin(t*24),brow=(0,-12),ear=.4*math.sin(t*14))
    pw=(lerp(598,650,st),1285); kx=PX-60*ss((t-37.75)/.3); hl=((pw[0]-kx)/CS,(pw[1]-PY-20)/CS); u=ss((t-37.75)/.42)
    k=dict(look=(-.6,.3),mk='grin',brow=(0,-8)) if t<36.5 else(dict(look=(-.4,0),mk='chew',ek='happy') if t<37.6 else(dict(look=(-.8,-.1),mk='grin',ek='happy' if t>hf else '',brow=(0,-10)) if t<hf+.5 else(dict(look=(-.8,-.1),mk='open' if st<.6 else 'teeth',mo=.6,pup=.36,brow=(-.3,-12),rot=.09*st) if not lau else dict(ek='happy',mk='grin',sq=-.04*math.sin(t*24)))))
    hr=(60,-80); hold_=35.3<=t<37.2; hl=(lerp(-60,hl[0],u),lerp(-80,hl[1],u))
    if hold_: hl=(-58,-110 if t<36.3 else -150)
    G(c,LX,LY,t,trunk=tk,**d); K(c,kx,PY+20,t,hl=hl,hr=hr,**k)
    if 35.0<=t<37.2: bread(c,tx+22,ty+30 if t<36.3 else ty+36,.8,.1,35.6<t,t>36.65)
    if hold_: bread(c,kx+hl[0]*CS-6,PY+20+hl[1]*CS+20,.72,-.1,35.6<t,t>36.65)
    if eat and t<37.2: crumbs(c,tx,ty+20,t,5); crumbs(c,kx-20,PY-120,t,8)
    if 35.55<t<36.2: 
        for x,y in((tx+22,ty-10),(kx-60,PY-120)): sparkles(c,x,y,70,t*2,6,30)
    if t>=hf:
        for i in(-1,0,1): strand(c,tx+14,ty+i*16,pw[0]-6,pw[1]+i*16,26)
        goo(c,tx+12,ty,30,t); goo(c,pw[0],pw[1],26,t,0)
        if t<hf+.3: star(c,590,1285,230*back((t-hf)/.1)*(1-ss((t-hf-.12)/.16)),'#fff3a0',.2,9,.5)
    itm(c,'chair',130,1890,0,t,.9) if not taken else(c.save(),c.translate(130,1890),c.scale(.9,.9),chair(c,t,0),c.restore())
    itm(c,'ball',900,1850,0,t)
    itm(c,'bucket',650,1985,0,t)
    if taken: x=lerp(170,1500,cw); y=1880-90*math.sin(PI*min(1,(t-39.2)/.5))*(t<39.7); crab(c,x,y,1.15,t,1,1,2 if False else 0); jar(c,x,y-118,.72,.08*math.sin(t*16),.5)
    c.restore()
    if 35.6<t<36.5: text(c,'JAM TOAST!',540,430,155,'#ff7aa8',rot=-.04,sc=pop(t,35.6,36.55))
    if 36.65<t<37.6: text(c,'YUMMM!',540,430,180,'#ffd23f',rot=.04+.02*math.sin(t*14),sc=pop(t,36.65,37.65))
    if hf<t<38.8: text(c,'HIGH FIVE!',540,430,165,'#ffffff',rot=-.04,sc=pop(t,hf,38.85,.1))
    if 38.9<t<40.4: text(c,'STICK!!',540,430,210,'#ff7aa8',rot=.05*math.sin(t*14),sc=pop(t,38.9,40.45,.12))
    if 40.7<t<41.5: text(c,'HA HA HA!',540,430,150,'#ffd23f',rot=.03*math.sin(t*20),sc=pop(t,40.7,41.55))
    if t>41.3:
        q=ss((t-41.3)/.55); r=lerp(1700,560,q); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path(); c.arc(540,1330,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>41.6: text(c,'LADDOO GANG',540,560,122,'#ffd23f',rot=-.03,sc=back((t-41.6)/.25))
ep1.BREAKS=[0,4.6,10.4,17.6,23.6,29.0,34.6,42.8]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

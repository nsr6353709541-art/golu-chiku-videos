import inspect, ep1, ep2, ep3, ep4
from ep4 import *
G=ep4.G; K=ep4.K
RL=1300
HICS=[3.9,7.95,11.0,18.1,19.5,22.3,23.2,23.95,24.55,25.05,28.3]
def hj(t,L=HICS): return max(bump(t,h,h+.36) for h in L)
def hk(t,base,L=HICS,**o):
    "pose override around a hiccup"
    for h in L:
        if h-.28<t<h: return {**base,**dict(mk='flat',ek='',lid=0,look=(0,-.2),pup=.36,brow=(-.2,-16),tum=base.get('tum',0)+.25*ss((t-h+.28)/.28),sq=-.05*ss((t-h+.28)/.28)),**o}
        if h<=t<h+.4: return {**base,**dict(mk='open',mo=1.1,ek='squeeze',brow=(-.3,-10),ear=1.0*bump(t,h,h+.4),sq=-.13*bump(t,h,h+.25)+.12*bump(t,h+.25,h+.4)),**o}
    return base
def hict(c,t,h,x=540,y=430,s=210,rot=-.06,d=.75):
    if h<=t<h+d: text(c,'HIC!',x,y,s,'#ff6b4a',rot=rot+.03*math.sin(t*40),sc=pop(t,h,h+d,.1))
# ---------- critters
CR=dict(bunny=('#f7f1f5','#ffc3d3'),tort=('#9fd06a','#e7f5b8'),frog=('#6fce5c','#e2f7b8'),chick=('#ffd93b','#fff0a8'),mouse=('#b9b2c9','#ece7f4'))
def head(c,k,x,y,s=1,m='happy',t=0,cap=0):
    f,b=CR[k]; c.save(); c.translate(x,y); c.scale(s,s)
    if k=='bunny':
        for q in(-1,1): el(c,q*22,-78,14,42,q*(.12 if m!='sad' else .7)); fs(c,f,6); el(c,q*22,-76,6,27,q*(.12 if m!='sad' else .7)); rgb(c,b); c.fill()
    if k=='mouse':
        for q in(-1,1): el(c,q*42,-36,26,26); fs(c,f,6); el(c,q*42,-36,15,15); rgb(c,'#ffb3c6'); c.fill()
    if k=='frog':
        for q in(-1,1): el(c,q*26,-38,19,19); fs(c,f,6)
    if k=='chick': c.new_path(); c.move_to(-6,-44); c.curve_to(-20,-72,0,-76,4,-48); c.curve_to(10,-74,28,-66,10,-44); fs(c,'#ff9a3c',5)
    el(c,0,0,50,46); fs(c,f,6); el(c,0,18,30,20); rgb(c,b); c.fill()
    ey=-38 if k=='frog' else -8; ex=26 if k=='frog' else 19
    for q in(-1,1):
        if m=='happy': c.new_path(); c.arc(q*ex,ey+3,9,PI,2*PI); rgb(c,OUT); c.set_line_width(6); c.stroke()
        else:
            r=12 if m=='wow' else 10; el(c,q*ex,ey,r,r*1.15); fs(c,'#ffffff',4); el(c,q*ex,ey+(4 if m=='sad' else 0),5,6); rgb(c,OUT); c.fill()
        el(c,q*36,10,8,6); rgb(c,'#ff9db4'); c.fill()
        if m=='sad': c.move_to(q*(ex-9),ey-19); c.line_to(q*(ex+10),ey-13); rgb(c,OUT); c.set_line_width(5); c.stroke()
    if k=='chick': c.new_path(); c.move_to(-12,8); c.line_to(12,8); c.line_to(0,24); c.close_path(); fs(c,'#ff8a2b',4)
    elif m=='wow': el(c,0,20,9,11); fs(c,'#8f2440',4)
    elif m=='sad': c.new_path(); c.arc(0,31,13,PI+.4,2*PI-.4); rgb(c,OUT); c.set_line_width(5); c.stroke()
    else: c.new_path(); c.arc(0,10,15,.3,PI-.3); rgb(c,OUT); c.set_line_width(5); c.stroke()
    if cap: rr(c,-44,-62,88,30,12); fs(c,'#2f5fc4',6); c.new_path(); c.move_to(-40,-34); c.line_to(56,-34); c.line_to(48,-24); c.line_to(-34,-24); c.close_path(); fs(c,'#1f3f8c',5); el(c,0,-48,8,8); fs(c,'#ffd23f',3)
    c.restore()
def critter(c,k,x,y,s,t,m='happy',up=0,cap=0):
    f,b=CR[k]; c.save(); c.translate(x,y); c.scale(s,s); el(c,0,2,48,9); rgb(c,'#5b1f2f',.25); c.fill()
    if k=='tort': el(c,-6,-46,62,46); fs(c,'#b5793f',6); [ (el(c,a,b_,11,9),fs(c,'#d9a25f',3)) for a,b_ in((-44,-50),(38,-52),(-34,-26))]
    if k=='chick': limb(c,-14,-20,-16,-4,7,'#ff8a2b',0,4); limb(c,14,-20,16,-4,7,'#ff8a2b',0,4)
    else:
        for q in(-1,1): el(c,q*24,-9,22,11); fs(c,f,5)
    el(c,0,-46,40,40); fs(c,f,6); el(c,0,-42,25,27); rgb(c,b); c.fill()
    for q in(-1,1): limb(c,q*34,-58,q*(58+6*math.sin(t*14)*up),-58-46*up+22*(1-up),11,f,0,5)
    c.restore(); head(c,k,x,y-112*s,s,m,t,cap)
# ---------- train (origin on the rail)
def wheel(c,x,r,a,f='#ffd23f'):
    el(c,x,-r,r,r); fs(c,'#4a4058',7); el(c,x,-r,r*.68,r*.68); fs(c,f,5)
    for i in range(3): q=a+i*PI/3; c.move_to(x-r*.62*math.cos(q),-r-r*.62*math.sin(q)); c.line_to(x+r*.62*math.cos(q),-r+r*.62*math.sin(q))
    rgb(c,OUT); c.set_line_width(5); c.stroke(); el(c,x,-r,r*.2,r*.2); fs(c,'#ffffff',4)
def engine(c,x,y,a,t,m='happy',sq=0,puf=0):
    c.save(); c.translate(x,y); c.scale(1+sq*.4,1-sq)
    c.new_path(); c.move_to(186,-78); c.line_to(262,-6); c.line_to(186,-6); c.close_path(); fs(c,'#ff6b4a',7)
    # chimney
    c.new_path(); c.move_to(112,-250); c.line_to(104,-350); c.line_to(160,-350); c.line_to(152,-250); c.close_path(); fs(c,'#ff6b4a',7); rr(c,90,-382,84,40,14); fs(c,'#ffd23f',7)
    el(c,30,-272,36,32); fs(c,'#ffd23f',7)
    rr(c,-70,-268,264,176,56); fs(c,'#1fa79a',8); rr(c,-50,-252,210,34,17); rgb(c,'#5fd6c6'); c.fill()
    for q in(-10,86): c.rectangle(q,-266,18,172); fs(c,'#ffd23f',5)
    el(c,196,-180,24,62); fs(c,'#ffe9a8',7)
    c.rectangle(-206,-330,152,240); fs(c,'#17877f',8); rr(c,-184,-306,108,118,16); fs(c,'#dff6ff',6)
    c.save(); rr(c,-181,-303,102,112,14); c.clip(); head(c,'tort',-130,-226,.82,m,t,1); c.restore(); rr(c,-184,-306,108,118,16); rgb(c,OUT); c.set_line_width(6); c.stroke()
    rr(c,-232,-362,200,40,18); fs(c,'#ff6b4a',7)
    rr(c,-212,-112,420,38,12); fs(c,'#ff6b4a',7)
    wheel(c,-134,52,a); wheel(c,-14,52,a); wheel(c,112,36,a*1.4)
    p=[(-134+30*math.cos(a),-52+30*math.sin(a)),(-14+30*math.cos(a),-52+30*math.sin(a))]; limb(c,*p[0],*p[1],12,'#e9eef3',0,5); c.restore()
PAS=['bunny','frog','chick']
def coach(c,x,y,a,t,m='happy',sq=0,jig=0):
    c.save(); c.translate(x,y); c.scale(1+sq*.4,1-sq)
    rr(c,-210,-330,420,256,22); fs(c,'#ffc93c',8); rr(c,-206,-140,412,30,4); fs(c,'#e8476a',5)
    for i in range(3):
        wx=-132+i*132; rr(c,wx-54,-298,108,132,18); fs(c,'#dff6ff',6); c.save(); rr(c,wx-51,-295,102,126,16); c.clip(); PAS[i] and head(c,PAS[i],wx+jig*8*math.sin(t*30+i),-212-abs(jig)*26*abs(math.sin(t*17+i*1.4)),.84,m,t); c.restore(); rr(c,wx-54,-298,108,132,18); rgb(c,OUT); c.set_line_width(6); c.stroke()
    rr(c,-230,-366,460,46,22); fs(c,'#e8476a',7); rr(c,-212,-98,424,30,10); fs(c,'#7a5cb8',7)
    wheel(c,-124,42,a,'#7fe3ff'); wheel(c,124,42,a,'#7fe3ff'); c.restore()
def wagon_b(c,x,y): c.save(); c.translate(x,y); rr(c,-250,-190,500,60,14); fs(c,'#5a3f95',7); c.restore()
def wagon(c,x,y,a,sq=0):
    c.save(); c.translate(x,y); c.scale(1+sq*.4,1-sq); rr(c,-256,-176,512,102,16); fs(c,'#8f6cd6',8)
    for q in range(-2,3): c.move_to(q*96,-170); c.line_to(q*96,-80)
    rgb(c,'#5a3f95'); c.set_line_width(7); c.stroke(); rr(c,-266,-192,532,30,14); fs(c,'#ffd23f',7)
    for q in(-1,0,1): star(c,q*142,-118,24,'#fff0a8',0,5,.5)
    wheel(c,-150,42,a,'#ff8fb5'); wheel(c,150,42,a,'#ff8fb5'); c.restore()
WX,CO,EN=0,490,925
def train(c,x,y,t,a=0,m='happy',pas=None,jo=None,riders=None,jig=0,sq=0,put=0):
    "x = wagon centre; jo(i) = vertical hop of car i"
    jo=jo or (lambda i:0)
    for u in(-1,1): 
        X=x+(265+490 if u>0 else 268); limb(c,X-32,y-80-jo(1)*.5,X+30,y-80-jo(1)*.5,14,'#8a8398',0,6)
    wagon_b(c,x,y-jo(0))
    if riders: riders(x,y-jo(0)-70)
    wagon(c,x,y-jo(0),a,sq); coach(c,x+CO,y-jo(1),a,t,pas or m,sq,jig); engine(c,x+EN,y-jo(2),a,t,m,sq)
def puff(c,x,y,u,s=1,f='#ffffff'):
    if not 0<u<1: return
    r=(26+70*u)*s*(1-ss((u-.6)/.4))
    if r<3: return
    for d in(1,0):
        for a,b,q in((-.7,.1,.7),(0,-.4,.95),(.75,.05,.7),(.05,.35,.8)): el(c,x+a*r,y-190*u*s+b*r,r*q+5*d,r*q+5*d); rgb(c,OUT if d else f); c.fill()
def smoke(c,x,y,t,rate=.9,n=3,s=1,drift=-120):
    for i in range(n): u=(t*rate+i/n)%1; puff(c,x+drift*u,y,u,s)
# ---------- hills station
def hills(c,t,scr=0,x0=-1400,x1=2600):
    g=cairo.LinearGradient(0,-600,0,1250); g.add_color_stop_rgb(0,*hx('#ff9e7a')); g.add_color_stop_rgb(.45,*hx('#ffd08f')); g.add_color_stop_rgb(1,*hx('#fff3cf')); c.rectangle(x0,-1600,x1-x0,2850); c.set_source(g); c.fill(); c.rectangle(x0,1235,x1-x0,4000); rgb(c,'#8fc9b0'); c.fill()
    for r,a in((190,.25),(150,.4)): el(c,800,560,r,r); rgb(c,'#fff6c8',a); c.fill()
    el(c,800,560,108,108); rgb(c,'#fff0a0'); c.fill()
    for i in range(12):
        x=(i*340-scr*.06)%4080-1400; y=190+(i*137%5)*95; s=.8+.12*(i%4)
        for a,b,r in((-90,10,42),(-30,-20,58),(42,-12,52),(98,12,38),(0,18,54)): el(c,x+a*s,y+b*s,r*s*1.15,r*.72*s); rgb(c,'#fff7ea',.92); c.fill()
    for sp,base,h,w,f,f2 in((.12,1240,470,520,'#c3a6e0','#d9c4ee'),(.28,1260,300,430,'#8fc9b0','#a9dcc2')):
        n=int((x1-x0)/w)+4; P=n*w
        for i in range(n):
            x=(i*w-scr*sp)%P+x0-w; hh=h*(.7+.3*((i*7)%5)/4)
            c.new_path(); c.move_to(x-w*.95,base); c.curve_to(x-w*.4,base-hh*.7,x-w*.2,base-hh,x,base-hh); c.curve_to(x+w*.2,base-hh,x+w*.4,base-hh*.7,x+w*.95,base); c.close_path(); fs(c,f,5)
            if sp<.2: c.new_path(); c.move_to(x-w*.14,base-hh*.95); c.curve_to(x-w*.05,base-hh*1.01,x+w*.05,base-hh*1.01,x+w*.14,base-hh*.95); c.line_to(x+w*.06,base-hh*.86); c.line_to(x,base-hh*.92); c.line_to(x-w*.07,base-hh*.86); c.close_path(); rgb(c,'#ffffff'); c.fill()
def pine(c,x,y,s,f='#2f8f6b'):
    c.rectangle(x-11*s,y-40*s,22*s,44*s); fs(c,'#9a5a30',5)
    for k in range(3): w=(92-22*k)*s; yy=y-(34+58*k)*s; c.new_path(); c.move_to(x-w,yy); c.line_to(x,yy-104*s); c.line_to(x+w,yy); c.close_path(); fs(c,[f,'#3aa57c','#48b98c'][k],6)
def rails(c,x0,x1,scr=0,y=RL):
    c.rectangle(x0,y-14,x1-x0,90); rgb(c,'#c9a27c'); c.fill()
    n=int((x1-x0)/70)+2
    for i in range(n): x=(i*70-scr)%(n*70)+x0-35; rr(c,x,y+2,44,22,6); fs(c,'#8c5a3a',5)
    c.rectangle(x0,y-4,x1-x0,13); fs(c,'#b9c3d0',5)
def station(c,t,sh=0):
    hills(c,t); c.rectangle(-1400,1225,4000,900); rgb(c,'#9bd07a'); c.fill(); c.move_to(-1400,1225); c.line_to(2600,1225); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for x,s in((-1050,1.4),(-830,1.1),(-600,1.5),(1290,1.4),(1500,1.1)): pine(c,x,1240,s)
    rails(c,-1400,2600)
def front(c,t,sh=0):
    c.rectangle(-1400,1352,4000,1500); rgb(c,'#e9c4a0'); c.fill(); c.rectangle(-1400,1346,4000,36); fs(c,'#ffd23f',6)
    for i in range(-14,27): c.rectangle(i*100,1346,48,36); rgb(c,OUT,.85); c.fill()
    for y in(1470,1590,1740,1930): c.move_to(-1400,y); c.line_to(2600,y)
    for i in range(-20,30): c.move_to(540+(i-4)*150,1385); c.line_to(540+(i-4)*330,2400)
    rgb(c,'#cf9f78'); c.set_line_width(5); c.stroke()
def canopy(c,t,sw=0,name=True):
    for x in(-420,1500): rr(c,x,150,40,1230,8); fs(c,'#c8543f',7)
    c.rectangle(-900,-900,2900,1000); fs(c,'#e2694f',7)
    for i in range(-9,20):
        x=i*100; c.new_path(); c.move_to(x,92); c.line_to(x,140); c.curve_to(x,205,x+100,205,x+100,140); c.line_to(x+100,92); c.close_path(); fs(c,'#ffffff' if i%2 else '#ff8f6b',6)
    # hanging clock
    c.save(); c.translate(150,180); c.rotate(sw*.35*math.sin(t*22)); limb(c,0,0,0,70,8,'#8a8398',0,4); el(c,0,128,66,66); fs(c,'#ffd23f',7); el(c,0,128,50,50); fs(c,'#ffffff',5)
    a=t*.8; limb(c,0,128,26*math.sin(a),128-26*math.cos(a),6,OUT,0,0); limb(c,0,128,38*math.sin(a*6),128-38*math.cos(a*6),4,OUT,0,0); c.restore()
    c.save(); c.translate(720,180); c.rotate(sw*.12*math.sin(t*19)); 
    for q in(-150,150): limb(c,q,-10,q,50,7,'#8a8398',0,4)
    rr(c,-250,46,500,104,18); fs(c,'#2f7fd1',7); rr(c,-236,60,472,76,10); rgb(c,'#ffffff'); c.set_line_width(5); c.stroke(); text(c,'LADDOO NAGAR',0,97,50,'#ffffff',lw=.12); c.restore()
def samosa(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(-46,30); c.curve_to(-50,20,-12,-46,0,-46); c.curve_to(12,-46,50,20,46,30); c.curve_to(30,42,-30,42,-46,30); c.close_path(); fs(c,'#e9a23b',7)
    c.new_path(); c.move_to(0,-44); c.curve_to(10,-10,16,12,14,36); rgb(c,'#b8701f'); c.set_line_width(5); c.stroke(); el(c,-16,8,8,5,.5); rgb(c,'#ffd48a'); c.fill(); c.restore()
def stool(c,x,y):
    for q in(-1,1): limb(c,x+q*62,y-120,x+q*84,y,17,'#a9552b',0,6)
    rr(c,x-104,y-146,208,32,14); fs(c,'#cf7440',7); el(c,x,y-152,92,18); fs(c,'#4a9be8',6)
SM=[(-48,-182),(48,-182),(0,-240)]
def s1(c,t): # 0-5
    z=kf(t,(0,1.35),(1.45,1.3),(2.0,1.04)); cx=kf(t,(0,760),(1.45,760),(2.0,540)); cy=kf(t,(0,1080),(1.45,1080),(2.0,1130)); H=hj(t,[3.9]); hop0=14*abs(math.sin(t*10)) if t<1.5 else 0
    c.save(); cam(c,cx,cy,z,22*H,t); station(c,t); T0=-125
    train(c,T0,RL,t,0,m='happy',jo=lambda i:hop0*(1-.3*i)+18*H); smoke(c,T0+EN+132,RL-380,t,.8,3,.9)
    front(c,t); canopy(c,t,H+ .5*ss((t-3.95)/.1)*math.exp(-max(0,t-3.95)*1.4))
    gg=back((t-1.5)/.45); kk=back((t-1.65)/.45); gx=lerp(-330,300,gg); kx=lerp(1400,850,kk)
    if t>1.4: stool(c,585,1640)
    eat=[2.45,2.8,3.15]; op=max(bump(t,e,e+.34) for e in eat)
    base=dict(look=(.85,.3),mk='grin',ek='heart' if 1.95<t<2.45 else '',brow=(0,-10)) if t<2.4 else dict(look=(.7,.1),mk='open' if op>.25 else 'chew',mo=1.2*op,ek='',brow=(0,-10),tum=.25*ss((t-2.6)/.9))
    if t>3.4: base=dict(look=(.2,.3),mk='smile',ek='happy',tum=.25)
    if t>4.3: base=dict(look=(.2,.6),mk='wob',brow=(-.35,-12),pup=.38,tum=.2)
    G(c,gx,1560-150*bump(t,3.9,4.26),t,**hk(t,base,[3.9]))
    for (dx,dy),e in zip(SM,eat):
        u=cl((t-e)/.3)
        if t>1.4 and u<1: samosa(c,lerp(585+dx,gx-20,u),lerp(1640+dy,1290,u)-200*math.sin(PI*u),1.05*(1-.45*u),u*6)
    if 3.3<t<4: crumbs(c,gx,1330,t,3)
    K(c,kx,1590-90*bump(t,3.95,4.3),t,look=(-.8,.1),mk='grin' if t<2.5 else('flat' if t<3.9 else 'open'),mo=.8,ek='',brow=(0,-6) if t<2.5 else(.1,-2),pup=.55 if t<3.9 else .34,hl=(-60,-80) if t<3.9 else(-88,-190),hr=(60,-80) if t<3.9 else(88,-190))
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE HICCUP',540,370,142,'#ffffff',rot=-.04,sc=k); text(c,'TRAIN!',540,550,215,'#ffd23f',rot=-.04,sc=k)
    for i,e in enumerate(eat):
        if e<t<e+.36: text(c,'GULP!',[330,560,760][i],[620,540,640][i],125,'#ffd23f',rot=[-.1,.03,.1][i],sc=pop(t,e,e+.5,.08))
    hict(c,t,3.9,600,560,230)
def pump(c,x,y,a,t):
    c.save(); c.translate(x,y); rr(c,-70,-26,140,30,8); fs(c,'#b9a58f',6); c.rectangle(-26,-260,52,236); fs(c,'#e23f4f',7); rr(c,-40,-300,80,52,14); fs(c,'#c42e42',7)
    c.save(); c.translate(30,-286); c.rotate(a); limb(c,0,0,170,-30,16,'#e23f4f',0,6); el(c,172,-30,17,17); fs(c,'#ffd23f',6); c.restore()
    c.new_path(); c.move_to(-26,-206); c.curve_to(-90,-212,-104,-196,-104,-160); c.line_to(-72,-160); c.curve_to(-72,-176,-62,-180,-26,-178); c.close_path(); fs(c,'#c42e42',7); c.restore()
def s2(c,t): # 5-8.9
    H=hj(t,[7.95]); c.save(); cam(c,540,1130,kf(t,(5,1.04),(7.4,1.14),(7.95,1.14),(8.1,1.0)),24*H,t); station(c,t); train(c,-125,RL,t,0,pas='wow' if t>8 else None,jo=lambda i:20*H); smoke(c,932,RL-380,t,.8,3,.9); front(c,t); canopy(c,t,H)
    pm=5.3<t<7.3; tm=ss((t-5.3)/1.9); a=.05+.3*math.sin(t*13) if pm else 0; gx=290; q=t-7.95
    px=560; sp=tr(gx,1560,GS,px-88,1640-160+14)
    pump(c,px,1640,a,t)
    base=dict(look=(.8,.4),mk='smile',ek='happy' if 5.6<t<7.0 else '',tum=1.1*tm,trunk=((40,-300),(150,-360),sp),bulge=((t*2.2)%1) if pm else None,brow=(0,-10))
    if t>7.3: base=dict(look=(.2,-.1),mk='smile',ek='happy',tum=1.1,brow=(0,-8))
    if q>0: base=dict(tum=.15,mk='wob',look=(.7,-.2),brow=(-.3,-10))
    o=dict(tum=1.35) if t<7.95 else {}
    if q>-.05: o['trunk']=((60,-330),(120,-480),(95,-690)); 
    kw=hk(t,base,[7.95],**o)
    if 0<q<.8: kw['trunk']=((60,-330),(120,-480),(95,-690)); kw['tum']=lerp(1.1,.15,ss(q/.5))
    gy=1560-130*bump(t,7.95,8.31); G(c,gx,gy,t,**kw)
    if 0<q<.95:
        tx,ty=gx+95*GS,gy-690*GS-20; hh=560*ss(q/.12)*(1-ss((q-.55)/.3)); w=34
        if hh>30:
            for d in(1,0): rr(c,tx-w-d*7,ty-hh-d*7,2*w+14*d,hh+14*d,w); rgb(c,OUT if d else '#6fc3f5'); c.fill()
            for d in(1,0):
                for k in(-1,0,1): el(c,tx+k*62,ty-hh+8*abs(k)+8*math.sin(t*40+k),52+7*d,40+7*d); rgb(c,OUT if d else '#8fdcff'); c.fill()
        splash(c,tx,ty-300,max(0,q-.05)*1.0,.75,34,8)
    wet=q>.45
    lv=(px+30+172*math.cos(a)+30*math.sin(a)-0,1640-286+172*math.sin(a)-30*math.cos(a))
    kx,ky=850,1590; hl=((lv[0]-kx)/CS,(lv[1]-ky)/CS) if t<7.4 else((-60,-80) if not wet else(-75,-60))
    K(c,kx,ky-30*abs(a)*pm-60*bump(t,8.35,8.6),t,look=(-.8,.0) if t<7.95 else((-.2,-1) if q<.4 else(0,0)),mk='grin' if t<7.95 else('open' if q<.45 else 'flat'),ek='squeeze' if .4<q<.62 else '',lid=.42 if q>.62 else 0,pup=.55 if t<7.95 else .4,hl=hl,hr=(60,-80) if t<7.95 or wet else(80,-190),brow=(0,-6) if q<.6 else(.1,4))
    if q>.4: drips(c,kx,1580,85,280,t,12); splash(c,kx,1270,(q-.4)*1.3,.4,14); el(c,kx,1650,190*ss((q-.4)/.4),26*ss((q-.4)/.4)); fs(c,'#7fc8f5',5); el(c,kx-50,1645,60*ss((q-.4)/.4),6); rgb(c,'#ffffff',.7); c.fill()
    if q>.4: K(c,kx,ky-60*bump(t,8.35,8.6),t,look=(0,0),mk='open' if q<.45 else 'flat',ek='squeeze' if q<.62 else '',lid=.42,pup=.4,hl=(-75,-60),hr=(75,-60),brow=(.1,4)); drips(c,kx,1580,85,280,t,12)
    c.restore()
    if 5.35<t<7.2:
        k=int((t-5.35)/.46); u=5.35+k*.46; text(c,'GLUG!',[620,420,700,480][k%4],[560,640,680,540][k%4],130,'#7fe3ff',rot=[-.08,.06,.1,-.05][k%4],sc=pop(t,u,u+.6,.1))
    hict(c,t,7.95,700,560,230,.06)
def mask(c,x,y,s,rot,t):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); el(c,0,0,112,108); fs(c,'#a58bff',7)
    for q in(-1,1):
        c.new_path(); c.move_to(q*40,-96); c.line_to(q*70,-150); c.line_to(q*86,-76); c.close_path(); fs(c,'#ffd23f',6)
        el(c,q*42,-26,34,36); fs(c,'#ffffff',6); el(c,q*42+12*math.sin(t*9+q),-22+10*math.cos(t*9),13,14); rgb(c,OUT); c.fill(); el(c,q*78,26,15,11); rgb(c,'#ff9db4'); c.fill()
    c.new_path(); c.move_to(-58,28); c.curve_to(-40,78,40,78,58,28); c.close_path(); fs(c,'#8f2440',6); c.new_path(); c.move_to(-24,52); c.curve_to(-26,104,30,104,26,52); c.close_path(); fs(c,'#ff7d93',5); c.restore()
def case(c,x,y,op,inside=None,peek=0,t=0):
    c.save(); c.translate(x,y)
    if op>.02: # open lid behind
        h=190*op; rr(c,-172,-190-h,344,h+30,22); fs(c,'#b5651d',7); rr(c,-150,-176-h*.9,300,max(12,h*.85),14); fs(c,'#ffd9a0',5)
    if inside: inside()
    if op<=.02:
        rr(c,-172,-222-peek*26,344,56,20); fs(c,'#d98b3a',7); limb(c,-40,-226-peek*26,40,-226-peek*26,12,'#7a3d22',-34,5)
        if peek:
            c.rectangle(-150,-176-peek*22,300,peek*34); rgb(c,'#2b1740'); c.fill()
            for q in(-1,1): el(c,q*34,-172,17,14); fs(c,'#ffffff',4); el(c,q*34-7,-171,7,8); rgb(c,OUT); c.fill()
    rr(c,-172,-166,344,166,20); fs(c,'#d98b3a',7)
    for q in(-96,96): c.rectangle(q-13,-164,26,162); fs(c,'#7a3d22',5)
    el(c,0,-146,20,14); fs(c,'#ffd23f',5); star(c,0,-70,34,'#7fe3ff',.2,5,.5); heart(c,-136,-60,15,lw=4); el(c,138,-90,16,16); fs(c,'#8be36b',4); c.restore()
def s3(c,t): # 8.9-12.6
    H=hj(t,[11.0]); q=t-11.0; op=back((t-9.75)/.18) if q<.16 else 1-ss((q-.16)/.1); op=max(0,op) if t>9.75 else 0
    c.save(); cam(c,540,1130,kf(t,(8.9,1.0),(9.7,1.1),(9.85,1.02),(10.9,1.12),(11.05,1.02)),24*H,t); station(c,t); train(c,-125,RL,t,0,pas='wow' if q>0 else None,jo=lambda i:20*H); smoke(c,932,RL-380,t,.8,3,.9); front(c,t); canopy(c,t,H)
    gx=300; boo=9.75<t<11.0
    base=dict(look=(.2,.2),mk='flat',brow=(-.2,-4)) if t<9.35 else dict(look=(.9,.3),mk='flat',brow=(-.1,-10),lid=.12)
    if t>9.8: base=dict(look=(.9,.1),mk='flat',lid=.4,brow=(0,4),rot=0)
    if t>10.35: base=dict(look=(.9,.1),mk='smile',lid=.4,brow=(0,0))
    if q>.4: base=dict(look=(.9,.5),mk='wob',brow=(-.4,-12),pup=.4)
    G(c,gx,1560-150*bump(t,11,11.36),t,**hk(t,base,[11.0]))
    sx=800+(9*math.sin(t*60) if 9.2<t<9.7 else 0)+(90*ss(q/.25) if q>0 else 0); sy=1640-(70*bump(t,11.05,11.35)+30*abs(math.sin(t*9))*(q>.7))
    def ins():
        u=ss((t-9.75)/.15)*(1 if q<.16 else 1-ss((q-.16)/.1))
        c.save(); c.rectangle(-158,-1100,316,1000); c.clip(); chiku(c,0,-20+230*(1-u),.98,t,look=(-.8,0),mk='grin',hl=(-92,-190),hr=(92,-190),shadow=False)
        if q<0: mask(c,0,-20-226*.98+230*(1-u)+6*math.sin(t*30),1.0,.08*math.sin(t*16),t)
        c.restore()
    case(c,sx,sy,op,ins if t>9.75 and q<.27 else None,ss((q-.55)/.2) if q>0 else 0,t)
    if q>=0:
        u=cl(q/.75); mask(c,lerp(800,gx+4,u),lerp(1395,1560-440*GS,u)-330*math.sin(PI*u),lerp(1,1.35,u),u*2*PI,t)
    c.restore()
    if 9.2<t<9.72: text(c,'?',300,760,190,'#ffd23f',rot=.1,sc=pop(t,9.2,9.8))
    if 9.78<t<10.85: text(c,'BOO!',650,560,230,'#c9b3ff',rot=.05+.03*math.sin(t*30),sc=pop(t,9.78,10.85,.1))
    hict(c,t,11.0,560,520,240)
def s4(c,t): # 12.6-15.6 the train will not go
    sad=t>14.2; ch=12.9<t<14.2; j=lambda i:(12*abs(math.sin(t*16+i))*ch); c.save()
    cam(c,kf(t,(12.6,590),(14.2,560),(15.6,520)),1120,kf(t,(12.6,.98),(14.2,1.0),(15.6,1.06)),6*ch,t); station(c,t); x=-125+(10*math.sin(t*20) if ch else 0)
    train(c,x,RL,t,0,m='happy' if t<13.9 else('wow' if not sad else 'sad'),jo=j,sq=.05*ss((t-14.2)/.3)*math.exp(-max(0,t-14.3)*2)+.02*sad); cx=x+EN+132
    if t<14.0: smoke(c,cx,RL-385,t,1.9,3,1.0)
    else:
        u=(t-14.05)/1.3; puff(c,cx+30*u,RL-370,u,.5,'#b9b2c9')
        if t>14.5: puff(c,cx+20,RL-372,(t-14.5)/.9,.32,'#b9b2c9')
    front(c,t)
    if t>13.9:
        r=ss((t-13.9)/.3); K(c,lerp(1350,905,r),1690,t,look=(-.3,-.9),mk='open' if t<14.8 else 'flat',mo=.6,brow=(-.35,-6),hl=(-60,-80),hr=(60,-80)); G(c,lerp(-350,225,r),1740,t,look=(.8,-.6),mk='wob',brow=(-.35,-8),ear=-.3)
    canopy(c,t,0); c.restore()
    if 12.75<t<13.6: text(c,'TOOT TOOT!',540,560,150,'#ffffff',rot=-.04+.02*math.sin(t*30),sc=pop(t,12.75,13.6))
    if 14.15<t<15.5: text(c,'PFFFFT...',640,600,150,'#c9c3d6',rot=.05,sc=pop(t,14.15,15.5))
def s5(c,t): # 15.6-21.6 push and discover
    TX=0; mv=lambda t0:ss((t-t0)/.3); T0=lambda : 130+150*mv(18.12)+190*mv(19.52); x=T0(); H=hj(t,[18.1,19.5]); q=t-18.1; a=(x-130)/42
    c.save(); cam(c,kf(t,(15.6,-60),(18.1,-60),(18.5,60),(19.4,130),(19.9,230)),1120,kf(t,(15.6,1.0),(17.6,1.1),(18.1,1.1),(18.25,.98),(21.6,1.04)),24*H,t); station(c,t)
    wow='sad' if t<18.15 else('wow' if t<20.4 else 'happy'); train(c,x,RL,t,a,m=wow,jo=lambda i:46*max(bump(t,h+.02+.07*i,h+.3+.07*i) for h in(18.1,19.5)))
    front(c,t); rear=x-262
    gx=kf(t,(15.6,-800),(16.9,-410),(17.4,-410)) if t<18.1 else kf(t,(18.1,-410),(18.5,-390),(18.75,-390),(19.4,-70))
    walk=15.6<t<16.9 or 18.75<t<19.35
    st=math.sin(t*15); legs=(max(0,st)*50,max(0,-st)*50) if walk else(0,0)
    base=dict(look=(.8,.3),mk='flat',brow=(-.2,-8)) if t<17.2 else dict(look=(.6,.2),mk='wob',brow=(-.4,-14),pup=.4,tw=8*math.sin(t*40))
    if .4<q<1.1: base=dict(look=(.9,-.1),mk='open',mo=.5,brow=(0,-18),pup=.4)
    if t>19.9: base=dict(look=(.8,-.1),mk='open' if t<20.3 else 'grin',mo=.7,brow=(0,-18),ek='' if t<20.9 else 'happy')
    gy=1560; G(c,gx,gy-140*H,t,legs=legs,**hk(t,base,[18.1,19.5]))
    # Phudki pushes the wagon, then drops flat
    kx0=130-262-70
    kx0=130-262-40
    if q<.05: 
        r=t*26; K(c,kx0-0+4*math.sin(t*30),1445,t,rot=.42,s=.95,look=(.9,0),mk='teeth',ek='squeeze' if (t*1.1)%1<.6 else '',brow=(.3,4),hl=(86,-190),hr=(100,-160),legs=((-34+40*math.cos(r),12*max(0,math.sin(r))),(10-40*math.cos(r),12*max(0,-math.sin(r)))))
        drips(c,kx0-40,1230,60,60,t,4)
    elif q<.95:
        u=ss(q/.22); K(c,kx0+30*u,1470,t,rot=.42+1.1*u,s=.95,look=(.6,.4),mk='open',ek='squeeze' if q<.4 else '',lid=.0,hl=(60,-250),hr=(90,-230)) 
    else:
        u=ss((q-.95)/.3); kx=lerp(kx0+30,420,ss((t-18.95)/.4)); idea=t>20.25
        K(c,kx,1620-70*math.sin(PI*u)-(60*abs(math.sin(t*10)) if t>20.7 else 0),t,rot=1.5*(1-u),look=(-.8,-.1) if t<19.85 else(-.6,-.2),mk='open' if t<20.25 else 'grin',mo=.6,ek='happy' if t>20.7 else '',brow=(0,-14),hl=(-60,-80) if not idea else(-88,-195),hr=(60,-80) if not idea else(88,-195))
        if idea: bulb(c,kx+10,1120-(60*abs(math.sin(t*10)) if t>20.7 else 0),back((t-20.25)/.2))
    if .0<q<.5: 
        for i in range(5): el(c,-140-60*i*q*3,1420-20*i%3,20*(1-q*1.6),14*(1-q*1.6)); rgb(c,'#ffffff',.8); c.fill()
    canopy(c,t,H) if False else None
    c.restore()
    if 15.9<t<17.3: text(c,'NNNGH!',560,470,170,'#ffffff',rot=.03*math.sin(t*26),sc=pop(t,15.9,17.3))
    hict(c,t,18.1); 
    if 18.75<t<19.35: text(c,'IT MOVED?!',540,430,140,'#ffffff',rot=.04,sc=pop(t,18.75,19.45))
    hict(c,t,19.5,540,430,240,.05)
    if 20.3<t<21.6: text(c,'HICCUP POWER!',540,430,122,'#ffd23f',rot=-.04,sc=back((t-20.3)/.15))
RH=[22.3,23.2,23.95,24.55,25.05]
def rs(t): # ride scroll
    s=0
    for h in RH: s+=430*(1-math.exp(-max(0,t-h)*2.0))+max(0,t-h)*150
    return s
def riders(c,t,L,k2=None,kk=None):
    def f(x,y):
        H=hj(t,L); base=dict(look=(.4,0),mk='grin',brow=(0,-12)); 
        if k2: base=k2
        G(c,x-88,y-125*H,t,shadow=False,**hk(t,base,L)); K(c,x+168,y-70*H,t,s=.86,shadow=False,**(kk or dict(look=(-.6,0),mk='grin',ek='happy',hl=(-85,-195),hr=(85,-195))))
    return f
def land(c,t,s):
    hills(c,t,s,-1600,2800); c.rectangle(-1600,1225,4600,1800); rgb(c,'#9bd07a'); c.fill(); c.move_to(-1600,1225); c.line_to(3000,1225); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for i in range(13): x=(i*330-s*.7)%4290-1600; pine(c,x,1250,[1.5,1.1,1.8,1.3][i%4])
    rails(c,-1600,3000,s)
def fore(c,s):
    for i in range(9):
        x=(i*470-s*1.25)%4230-1500; bush(c,x,1640+(i%3)*50,.9,'#4bab57','#6cc870'); flower(c,x+230,1560+(i%2)*140,['#ff7aa8','#ffffff','#b58bff'][i%3],0); flower(c,x+290,1800,['#ffd23f','#ff7aa8'][i%2],0)
def s6(c,t): # 21.6-25.7 the ride
    s=rs(t); H=hj(t,RH); L=RH; z=kf(t,(21.6,.98),(22.3,.98),(23.6,.7)); cx=kf(t,(21.6,40),(22.3,60),(23.6,455)); 
    c.save(); cam(c,cx,kf(t,(21.6,1060),(23.6,960)),z,16*H,t); land(c,t,s); x=0+30*H
    train(c,x,RL,t,s/48,m='happy' if t>23 else 'wow',jig=.5*H,jo=lambda i:60*max(bump(t,h+.05*i,h+.32+.05*i) for h in L),riders=riders(c,t,L,dict(look=(.4,0),mk='smile' if t<22 else 'grin',brow=(-.1,-12))))
    for h in RH:
        for k in range(2): u=(t-h-.09*k)/1.0; puff(c,x+EN+132-560*max(0,u),RL-380,u,1.15)
    fore(c,s); 
    if t>22.4: 
        for i in range(9): u=(t*2.1+i*.37)%1; yy=300+i*165; xx=1500-u*2600; limb(c,xx,yy,xx+190,yy,7,'#ffffff',0,0)
    c.restore()
    P=[(740,370),(740,470),(360,430),(720,560),(500,420)]
    for i,h in enumerate(RH): hict(c,t,h,P[i][0],P[i][1],190+12*i,[-.1,.08,-.06,.1,-.04][i],.6)
def s7(c,t): # 25.7-28.7 uphill, sliding back, giant hiccup
    q=t-28.3; s=kf(t,(25.7,0),(26.6,420),(27.1,430),(28.1,300)) if q<0 else 300+2600*q; an=-.3
    c.save(); shk=0 if q<0 else 40; cam(c,425,980,kf(t,(25.7,.67),(27,.67),(28.25,.7),(28.7,.62)),shk*max(0,1-q*2)+3,t); hills(c,t,s*.5,-1900,3300)
    c.translate(455,1300); c.rotate(an); c.translate(-455,-1300)
    c.rectangle(-2200,1262,5400,3000); rgb(c,'#9bd07a'); c.fill(); c.move_to(-2200,1262); c.line_to(3200,1262); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for i in range(10): xx=(i*420-s*.9)%4200-1600; pine(c,xx,1275,[1.3,1,1.6][i%3])
    rails(c,-2200,3200,s); big=ss((t-27.3)/.95); x=(0 if q<0 else 900*q*q*4)
    base=dict(look=(.6,-.6),mk='teeth',brow=(-.35,-12),pup=.4)
    if t>27.2: base=dict(look=(0,-.3),mk='flat',brow=(-.2,-18),pup=.34,tum=1.0*big,sq=-.08*big+.01*math.sin(t*50)*big)
    kk=dict(look=(-.8,0),mk='open' if t<28 else 'grin',mo=.7,pup=.36,hl=(-70,-120),hr=(80,-180),brow=(-.35,-12))
    rd=riders(c,t,[28.3],base,kk) if q>=0 else (lambda X,Y:(G(c,X-88,Y,t,shadow=False,**base),K(c,X+168,Y,t,s=.86,shadow=False,**kk)))
    train(c,x,RL,t,s/48,m='happy' if t<26.4 else 'wow',jig=.2,jo=lambda i:(5*abs(math.sin(t*20+i)) if q<0 else 40*bump(t,28.3,28.6)),riders=rd)
    if t<28.3: smoke(c,EN+132,RL-380,t,1.4 if t<26.6 else .6,3,.8 if t<26.6 else .5,-200)
    else:
        for k in range(5): puff(c,x-330-120*k,RL-80-30*(k%2),q*2-.12*k+.1,1.5)
    c.restore()
    if 26.5<t<27.3: text(c,'UH-OH...',540,1650,160,'#ffffff',rot=.04,sc=pop(t,26.5,27.35))
    if q>=0: text(c,'HIIIIIC!',540,430,220,'#ff6b4a',rot=-.05+.04*math.sin(t*50),sc=back(q/.1)*1.0)
def s8(c,t): # 28.7-31.2 flying over the hills
    u=(t-28.7)/2.5; s=9000*u; c.save(); cam(c,455,kf(t,(28.7,1000),(31.2,1060)),kf(t,(28.7,.64),(30,.72),(31.2,.72)),4,t); 
    c.rectangle(-1600,-3000,4600,6000); rgb(c,'#ff9e7a'); c.fill(); c.save(); c.translate(0,kf(t,(28.7,900),(29.9,1150),(31.2,300))); hills(c,t,s,-1600,2800); c.rectangle(-1600,1225,4600,1800); rgb(c,'#9bd07a'); c.fill(); c.move_to(-1600,1225); c.line_to(3000,1225); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for i in range(13): x=(i*330-s*.5)%4290-1600; pine(c,x,1250,[1.5,1.1,1.8,1.3][i%4])
    c.restore()
    for i in range(7): x=(i*640-s*.5)%4480-1500; cloud(c,x,[250,1700,520,1850,120,1600,700][i]+(1500*ss((t-29.9)/.8) if i in(1,3,5) else 0),1.5)
    r=kf(t,(28.7,-.24),(29.9,0),(31.2,.2)); y=RL+30*math.sin(t*4)
    c.translate(455,y); c.rotate(r); c.translate(-455,-y)
    train(c,0,y,t,t*5,m='wow' if t<29.4 else 'happy',jig=.5 if t>29.4 else 0,jo=lambda i:16*math.sin(t*6-i*.9),riders=lambda X,Y:(G(c,X-88,Y-20,t,shadow=False,look=(.6,.5),mk='open' if t<29.6 else 'grin',mo=1,ek='' if t<29.8 else 'happy',ear=.9*math.sin(t*14),brow=(0,-18),pup=.42),K(c,X+168,Y-10,t,s=.86,shadow=False,look=(-.2,.6),mk='open' if t<29.6 else 'grin',ek='' if t<29.8 else 'happy',hl=(-88,-200),hr=(88,-200),brow=(0,-12))))
    for k in range(4): puff(c,EN+132-700*((t*1.1+k/4)%1),y-380,(t*1.1+k/4)%1,1.0)
    c.restore()
    if 28.9<t<30.6: text(c,'WHEEEEE!',540,430,185,'#ffd23f',rot=-.05+.03*math.sin(t*12),sc=pop(t,28.9,30.6))
def mela(c,t):
    hills(c,t,200)
    # ferris wheel
    X,Y,R_=210,860,330
    for q in(-1,1): limb(c,X,Y,X+q*170,1240,24,'#7a5cb8',0,7)
    el(c,X,Y,R_,R_); rgb(c,OUT); c.set_line_width(26); c.stroke_preserve(); rgb(c,'#ff7aa8'); c.set_line_width(13); c.stroke()
    for i in range(8):
        a=i*PI/4+t*.5; x,y=X+R_*math.cos(a),Y+R_*math.sin(a); limb(c,X,Y,x,y,9,'#ffd23f',0,5)
    el(c,X,Y,40,40); fs(c,'#ffd23f',7)
    for i in range(8):
        a=i*PI/4+t*.5; x,y=X+R_*math.cos(a),Y+R_*math.sin(a); c.new_path(); c.move_to(x-44,y+14); c.curve_to(x-40,y+76,x+40,y+76,x+44,y+14); c.close_path(); fs(c,['#4a9be8','#ff6b4a','#8be36b','#ffd23f'][i%4],6); c.new_path(); c.move_to(x-52,y+4); c.line_to(x,y-34); c.line_to(x+52,y+4); c.close_path(); fs(c,'#ffffff',6)
    c.rectangle(-1400,1225,4000,900); rgb(c,'#9bd07a'); c.fill(); c.move_to(-1400,1225); c.line_to(2600,1225); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for x,f in((620,'#4a9be8'),(930,'#e8476a'),(-300,'#e8476a'),(1260,'#8f6cd6')):
        c.rectangle(x-110,1040,220,190); fs(c,'#fff3dc',6)
        for k in range(-2,2): c.rectangle(x+k*55+10,1043,28,185); rgb(c,f); c.fill()
        c.new_path(); c.move_to(x-140,1050); c.curve_to(x-60,980,x-20,930,x,860); c.curve_to(x+20,930,x+60,980,x+140,1050); c.close_path(); fs(c,f,7); c.move_to(x,860); c.line_to(x,800); rgb(c,OUT); c.set_line_width(8); c.stroke(); c.new_path(); c.move_to(x,800); c.line_to(x+52+6*math.sin(t*9),818); c.line_to(x,838); c.close_path(); fs(c,'#ffd23f',5)
    for row in(0,1):
        c.new_path(); c.move_to(-500,210+row*130); 
        for i in range(-2,6): c.curve_to(i*300+100,330+row*130,i*300+200,330+row*130,i*300+300,210+row*130) if i>-2 else c.line_to(-300,210+row*130)
        rgb(c,OUT); c.set_line_width(5); c.stroke()
        for i in range(-3,18):
            u=((i+.5)*100%300)/300; x=i*100+50; y=210+row*130+90*4*u*(1-u)*.98; c.new_path(); c.move_to(x-30,y); c.line_to(x+30,y); c.line_to(x+3*math.sin(t*6+i),y+58); c.close_path(); fs(c,['#ff6b4a','#ffd23f','#4a9be8','#8be36b'][(i+row)%4],5)
    rails(c,-1400,2600)
def conf(c,t,n=46):
    R=random.Random(12)
    for i in range(n): x,p,v=R.uniform(-150,1230),R.random(),R.uniform(.22,.4); u=(p+t*v)%1; c.save(); c.translate(x+30*math.sin(t*3+i),150+u*1750); c.rotate(t*4+i); c.rectangle(-13,-7*abs(math.sin(t*6+i)),26,14*abs(math.sin(t*6+i))+2); rgb(c,['#ff6b4a','#ffd23f','#4a9be8','#8be36b','#ff7aa8'][i%5]); c.fill(); c.restore()
CWD=[('bunny',110,1850),('chick',330,1880),('frog',760,1880),('mouse',975,1850)]
def s9(c,t): # 31.2-42.4
    ar=t-31.65; u=cl((t-31.2)/.45); sl=ss((t-31.65)/.8); E=[38.9,40.0]; HE=hj(t,E)
    x=lerp(-1500,-125,u) if u<1 else -125; fy=RL-520*(1-u*u); jo=lambda i:0; th=max(0,1-ar*2.2) if ar>0 else 0
    z=kf(t,(31.2,.85),(32.4,1.0),(34.9,1.0),(36.2,1.1),(36.6,1.0),(38.7,1.0),(39.2,1.0)); 
    c.save(); cam(c,540,1130,z,40*th+20*HE,t); mela(c,t)
    pas='wow' if t<32.2 or 38.9<t else 'happy'; out=t>32.5
    global PAS
    def j2(i): return 70*max(bump(t,h+.06*(2-i),h+.34+.06*(2-i)) for h in E)+(40*abs(math.sin(ar*14-i))*math.exp(-max(ar,0)*3) if ar>0 else 0)
    if out: old=ep5_PAS([None]*3)
    train(c,x,fy,t,x/42,m=pas,jo=j2,sq=.16*th*math.cos(ar*18) if ar>0 else 0,jig=.6 if t<32.4 else 0)
    if out: ep5_PAS(old)
    cx=x+EN+132
    if u>=1 and t<38.2: smoke(c,cx,RL-385,t,.7,2,.7)
    for h in E:
        q=(t-h)/1.1; puff(c,cx,RL-400,q,1.5,'#ffd0e0'); 
        if 0<q<.6: sparkles(c,cx,RL-520-200*q,150,t,8,40)
    front(c,t); g2=ss((t-32.3)/.45); joy=33<t<35; wait=35<=t<36.75; gone=36.75<=t<38.6; end=t>=38.9
    hop=abs(math.sin(t*8.5))*60 if joy or 36.75<t<37.9 else 0
    if t>32.25:
        for i,(k,X,Y) in enumerate(CWD):
            e=ss((t-32.35-.1*i)/.45); m='happy' if joy or gone else 'wow'
            if t>41: m='happy'
            critter(c,k,X,lerp(1340,Y,e)-120*math.sin(PI*e)-hop*.7*abs(math.sin(t*3+i))-60*HE,1.3,t+i,m,1 if joy or gone or t>41 else 0,0)
        gx,gy=lerp(-60,330,g2),lerp(1300,1560,g2)-160*math.sin(PI*g2); kx=lerp(110,775,g2); ky=lerp(1300,1590,g2)-220*math.sin(PI*g2)
        b=dict(look=(.5,.2),mk='grin',ek='happy',brow=(0,-12),ear=.5*math.sin(t*15)); k=dict(look=(-.6,.1),mk='grin',ek='happy',hl=(-88,-200),hr=(88,-200),brow=(0,-8))
        if wait:
            w=ss((t-35.1)/1.2); b=dict(look=(-.7 if t<35.8 else .7,-.2),mk='flat',tum=.3*w,sq=-.04*w,brow=(-.2,-16),pup=.4,lid=0); k=dict(look=(-.8,0),mk='wob',hl=(-26,-150),hr=(26,-150),pup=.4,brow=(-.3,-10))
        if 37.95<t<38.9: b=dict(look=(0,0),mk='smile',ek='happy'); k=dict(look=(0,0),mk='smile',ek='happy')
        if end:
            l=t<41.1; b=dict(look=(.8,-.7) if l else(0,0),mk='open' if l else 'grin',mo=.8,pup=.38 if l else .5,brow=(-.1,-18),ek='' if t<41.35 else 'happy'); k=dict(look=(.1,-1) if l else(0,0),mk='open' if l else 'grin',mo=.8,pup=.36 if l else .5,brow=(-.1,-14),ek='' if t<41.35 else 'happy',hl=(-84,-185),hr=(84,-185))
        G(c,gx,gy-hop-110*HE,t,**b); K(c,kx,ky-hop*1.1-110*HE,t,**k)
    if joy or 36.75<t<38: conf(c,t)
    c.restore()
    if 31.65<t<32.5: text(c,'THUMP!',540,480,210,'#ff6b4a',rot=-.05,sc=pop(t,31.65,32.5,.1))
    if 33.1<t<34.9: text(c,'YAAAY!',540,480,200,'#ffd23f',rot=-.04+.02*math.sin(t*10),sc=pop(t,33.1,34.9))
    if wait:
        n=int((t-35.2)/.42)
        if n>=0: text(c,'.'*(n%4+1) if n<4 else '....',540,440,300,'#ffffff',sc=1)
    if 36.8<t<38.3: text(c,'ALL GONE!',540,480,165,'#8be36b',rot=-.04,sc=pop(t,36.8,38.3))
    hict(c,t,38.9,600,520,230,-.05,.85); hict(c,t,40.0,480,520,250,.06,.95)
    if t>41.5:
        q=ss((t-41.5)/.55); r=lerp(1700,560,q); c.save(); c.rectangle(0,0,W,H_); c.new_sub_path(); c.arc(540,1180,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>41.8: text(c,'LADDOO GANG',540,430,122,'#ffd23f',rot=-.03,sc=back((t-41.8)/.25))
H_=1920
def ep5_PAS(n): o=PAS[:]; PAS[:]=n; return o
ep1.BREAKS=[0,5,8.9,12.6,15.6,21.6,25.7,28.7,31.2,43]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

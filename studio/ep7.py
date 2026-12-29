import inspect, ep1, ep2, ep3, ep4, ep5, ep6
from ep6 import *
G_=golu; K_=ep4.K
LX,LY,LS=250,1660,.68; KX,KY,KS=862,1675,.92; SX_,SY_,SS_=560,1338,1.04
REST=((0,-300),(20,-215),(96,-262)); HOLD=((70,-340),(230,-360),(275,-545)); UPT=((70,-340),(230,-380),(262,-590)); MTH=((70,-290),(170,-190),(70,-300))
DK='#3d2a68'
def wave(t,sp=9,a=45): return ((70,-340),(230,-380),(262+a*math.sin(t*sp),-590))
def tp(tk): return tk[2][0]+14,tk[2][1]-34
def corn(c,x,y,s=1,rot=0,e=0):
    "centre x,y; e 0 full .. 1 bare cob"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    rr(c,-17,-72,34,140,17); fs(c,'#f3e2b8',6)
    for i in range(7): el(c,(-7,7)[i%2],-56+i*17,3,3); rgb(c,'#c9ac74'); c.fill()
    if e<1:
        c.save(); c.rectangle(-60,-90+170*e,120,200); c.clip(); c.new_path(); c.move_to(0,-88); c.curve_to(42,-74,44,40,26,66); c.line_to(-26,66); c.curve_to(-44,40,-42,-74,0,-88); c.close_path(); fs(c,'#ffd23f',7)
        for r in range(8):
            for q in(-1,0,1): el(c,q*19+(0 if r%2 else 3),-62+r*17,7,7); rgb(c,'#ffb21e'); c.fill()
        c.restore()
    for q in(-1,1): c.new_path(); c.move_to(0,96); c.curve_to(q*50,80,q*62,20,q*50,-14); c.curve_to(q*30,20,q*16,40,0,60); c.close_path(); fs(c,'#5cbb62',6)
    c.restore()
def lantern(c,x,y,s=1,on=1,t=0):
    if on>0:
        g=cairo.RadialGradient(x,y-70*s,10,x,y-70*s,330*s); g.add_color_stop_rgba(0,1,.9,.5,.6*on); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.arc(x,y-70*s,330*s,0,2*PI); c.fill()
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,-128,46,PI,2*PI); rgb(c,OUT); c.set_line_width(17); c.stroke_preserve(); rgb(c,'#c9d3dd'); c.set_line_width(6); c.stroke()
    rr(c,-40,-116,80,88,22); fs(c,mix('#7a88a8','#fff3a8',on),7)
    if on>0: star(c,0,-70,30+4*math.sin(t*9),'#ffb21e',0,8,.55)
    for k in(-18,18): c.move_to(k,-114); c.line_to(k,-30)
    rgb(c,OUT,.55); c.set_line_width(4); c.stroke()
    rr(c,-48,-134,96,26,12); fs(c,'#e8476a',7); rr(c,-56,-34,112,34,12); fs(c,'#e8476a',7); c.restore()
def nightsky(c,t):
    g=cairo.LinearGradient(0,-300,0,1300); g.add_color_stop_rgb(0,*hx('#1f2468')); g.add_color_stop_rgb(.55,*hx('#4a45a8')); g.add_color_stop_rgb(1,*hx('#a878c8')); c.rectangle(-900,-1500,2900,4200); c.set_source(g); c.fill()
    R=random.Random(5)
    for i in range(60): x,y,r=R.uniform(-500,1600),R.uniform(-500,900),R.uniform(7,18); star(c,x,y,r*(.65+.35*math.sin(t*2.4+i*1.7)),'#fff3b8',0)
def palm(c,x,y,s,f='#2c6a7a'):
    limb(c,x,y,x+30*s,y-330*s,30*s,'#6b4a6e',18*s,6)
    for a in(-2.9,-2.3,-1.57,-.8,-.2):
        c.save(); c.translate(x+30*s,y-335*s); c.rotate(a); c.new_path(); c.move_to(0,0); c.curve_to(60*s,-52*s,150*s,-40*s,205*s,30*s*(1 if a>-1.57 else -1)); c.curve_to(140*s,16*s,60*s,26*s,0,0); c.close_path(); fs(c,f,6); c.restore()
def camp(c,t,sky=1):
    if sky: nightsky(c,t)
    for i in range(12): x=-560+i*200; r=150+30*(i*7%3); el(c,x,1235,r,r*1.15); fs(c,'#2f4d86',6)
    for x,s in((-330,1.6),(-60 if sky else -190,1.75),(1130 if sky else 1240,1.8),(1400,1.6)): palm(c,x,1290,s)
    c.rectangle(-900,1262,2900,2500); rgb(c,'#3f9277'); c.fill(); c.move_to(-900,1262); c.line_to(2000,1262); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for x,y,a in((120,1460,240),(900,1480,260),(540,1760,480),(-300,1700,260),(1400,1700,260)): el(c,x,y,a,a*.13); rgb(c,'#52a989'); c.fill()
    for x,y in((60,1500),(1000,1560),(420,1470),(700,1520),(90,1810),(1010,1850)):
        for q in(-1,0,1): limb(c,x+q*9,y,x+q*24,y-34+abs(q)*8,5,'#7fd0a0',0,3)
def flies(c,t):
    for i in range(9): x=540+560*math.sin(t*.23+i*2.1); y=950+420*math.sin(t*.31+i*1.3); a=.5+.5*math.sin(t*3+i); el(c,x,y,20,20); rgb(c,'#e8ff8a',.3*a); c.fill(); el(c,x,y,8,8); rgb(c,'#f6ffb8',a); c.fill()
TP=((18,1352),(140,590),(940,590),(1062,1352))
def tpath(c): c.new_path(); [c.line_to(*q) for q in TP]; c.close_path()
def tent(c,t,on=1,disco=0,sag=0):
    for a,b in(((140,590),(-190,1330)),((940,590),(1270,1330))): limb(c,*a,*b,6,'#e9d9b8',0,4)
    for x in(140,940): limb(c,x,575,x,540,16,'#b5793f',0,6)
    tpath(c); g=cairo.RadialGradient(560,1060,40,560,1000,640); a_,b_=('#fff6c8','#f5a94f')
    if disco: pal=['#ffd0e6','#c8f3ff','#e0ffc8','#fff0b0']; pb=['#ff7fb0','#4fb4f0','#6fd07a','#ffb02e']; i=int(t*2.6)%4; a_,b_=pal[i],pb[i]
    g.add_color_stop_rgb(0,*hx(mix('#8a7ab8',a_,on))); g.add_color_stop_rgb(1,*hx(mix('#5f4f96',b_,on))); c.set_source(g); c.fill_preserve(); rgb(c,OUT); c.set_line_width(9); c.stroke()
    for u in(.25,.5,.75): c.move_to(lerp(140,940,u),594); c.line_to(lerp(18,1062,u),1348)
    rgb(c,'#c9722a',.3); c.set_line_width(5); c.stroke()
    n=9; w=800/n
    for i in range(n): x=140+i*w; c.new_path(); c.move_to(x,576); c.line_to(x,606); c.curve_to(x,660,x+w,660,x+w,606); c.line_to(x+w,576); c.close_path(); fs(c,'#e8476a' if i%2 else '#ffffff',6)
def sil(c,fn,al=.9,f=DK): c.push_group(); fn(); p=c.pop_group(); rgb(c,f,al); c.mask(p)
def SH(c,x,y,s,t,eyes=None,look=(0,0),fx=1,ro=0,cn=None,al=.9,hat=0,tie=0,**k):
    "Laddoo's shadow. eyes None = playing innocent. cn=(x,y,scale,rot,eaten) in shadow-local units"
    c.save(); c.translate(x,y-300*s); c.rotate(ro); c.scale(fx if abs(fx)>.06 else .06,1); c.translate(0,300*s)
    def d():
        G_(c,0,0,s,t,shadow=False,**k); c.save(); c.scale(s,s)
        if cn: corn(c,cn[0],cn[1],cn[2],cn[3],cn[4])
        if hat: c.rotate(k.get('rot',0)); rr(c,-150,-610,300,34,14); fs(c,OUT); rr(c,-88,-700,176,100,14); fs(c,OUT)
        c.restore()
    sil(c,d,al)
    if cn and eyes: c.save(); c.scale(s,s); corn(c,*cn); sil(c,lambda: corn(c,*cn),.38); c.restore()
    if eyes:
        q=k.get('sq',0); c.rotate(k.get('rot',0)); c.scale(s*(1+q*.5),s*(1-q)); c.translate(0,k.get('hd',0)); c.rotate(k.get('hrot',0)); W_='#fff7d6'
        for sx in(-1,1):
            if eyes=='happy': c.new_path(); c.arc(sx*66,-450,30,PI,2*PI); rgb(c,W_); c.set_line_width(15); c.stroke()
            else:
                r=50 if eyes=='wow' else 40; el(c,sx*66,-462,r,r*1.18); rgb(c,W_); c.fill(); el(c,sx*66+look[0]*17,-462+look[1]*20,17,20); rgb(c,DK); c.fill()
                if eyes=='sly': c.rectangle(sx*66-52,-520,104,38); rgb(c,DK); c.fill()
        if eyes=='wow': el(c,0,-345,24,28); rgb(c,W_); c.fill()
        elif eyes=='sad': c.new_path(); c.arc(0,-300,50,PI+.5,2*PI-.5); rgb(c,W_); c.set_line_width(14); c.stroke()
        elif eyes=='chew': el(c,0,-350,40,12+14*abs(math.sin(t*16))); rgb(c,W_); c.fill()
        else: c.new_path(); c.arc(0,-400,92,.45,PI-.45); c.close_path(); rgb(c,W_); c.fill()
    c.restore()
def KSh(c,x,y,s,t,eyes=None,al=.9,**k):
    sil(c,lambda: K_(c,x,y,t,s=s,shadow=False,**k),al)
    if eyes:
        for q in(-1,1): el(c,x+q*37*s,y-240*s,24*s,29*s); rgb(c,'#fff7d6'); c.fill(); el(c,x+q*37*s,y-238*s,10*s,12*s); rgb(c,DK); c.fill()
        c.new_path(); c.arc(x,y-205*s,38*s,.4,PI-.4); c.close_path(); rgb(c,'#fff7d6'); c.fill()
def on_wall(c,fn): c.save(); tpath(c); c.clip(); fn(); c.restore()
def L(c,t,x=LX,y=LY,cn=None,cr=.25,**k):
    G_(c,x,y,LS,t,**k)
    if cn is not None: a=tp(k.get('trunk') or REST); corn(c,x+a[0]*LS,y+a[1]*LS,.92,cr,cn)
def kern(c,x,y,q,s=1,f='#ffd23f'):
    if not 0<q<1.2: return
    R=random.Random(2)
    for i in range(16): a=R.uniform(-2.9,-.2); v=R.uniform(.4,1); el(c,x+math.cos(a)*420*q*v*s,y+(math.sin(a)*620*q*v+800*q*q)*s,11*s,11*s); fs(c,f,4)
CP=[('bunny',110,1890),('frog',345,1900),('mouse',735,1900),('chick',970,1890)]
def crowd(c,t,m='happy',j=1,up=1):
    for i,(k,x,y) in enumerate(CP): critter(c,k,x,y-j*50*abs(math.sin(t*8.5+i)),1.2,t+i,m,up)
def setc(c,t,z=1,cx=540,cy=1130,sh=0,**k): cam(c,cx,cy,z,sh,t); camp(c,t); tent(c,t,**k)
def s1(c,t): # 0-5.2
    z=kf(t,(0,1.32),(1.45,1.28),(2.0,1.0)); c.save(); setc(c,t,z,540,kf(t,(0,1130),(1.45,1130),(2.0,1130)))
    al=t<1.5; a=back((t-1.5)/.45); b=back((t-1.65)/.45)
    wv=2.3<t<3.5; fl=3.6<t<4.5; tk=wave(t) if wv else(UPT if al else REST); er=.7*math.sin(t*15) if fl else 0; hp=50*abs(math.sin(t*9)) if fl else 0
    if al: on_wall(c,lambda:SH(c,SX_,SY_,SS_,t,'grin',(math.sin(t*3),0),trunk=wave(t),rot=.05*math.sin(t*6)))
    else:
        wk=t>4.65
        on_wall(c,lambda:(SH(c,lerp(-300,SX_,a),SY_-hp,SS_,t,'grin' if wk else None,(-.8,.7),trunk=tk,ear=er,rot=.05*math.sin(t*9)*wv),KSh(c,lerp(1500,900,b),SY_,1.0,t,hl=(-88,-200) if fl else(-60,-80),hr=(88,-200) if fl else(60,-80))))
        L(c,t,lerp(-300,LX,a),LY-hp*.7,trunk=tk,ear=er,look=(.7,-.8) if t<4.55 else(0,.1),mk='grin',brow=(0,-12),ek='happy' if fl else '',rot=.05*math.sin(t*9)*wv)
        K_(c,lerp(1400,KX,b),KY-hp*.8,t,s=KS,look=(-.6,-.8) if t<4.55 else(0,.1),mk='grin',brow=(0,-8),hl=(-88,-200) if fl else(-60,-80),hr=(88,-200) if fl else(60,-80),ek='happy' if fl else '')
    lantern(c,560,1800,1.15,1,t); flies(c,t); c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE SILLY',540,300,140,'#ffffff',rot=-.04,sc=k); text(c,'SHADOW!',540,470,190,'#ffd23f',rot=-.04,sc=k)
    if wv: text(c,'HELLO!',540,400,170,'#ffd23f',rot=-.04,sc=pop(t,2.3,3.55))
def s2(c,t): # 5.2-12.2 two corns vanish
    B=[7.0,9.85]; c.save(); setc(c,t,kf(t,(5.2,1.0),(6.6,1.05),(12,1.05)),540,1130)
    n=0 if t<8.9 else 1; b=B[n]; have=t>5.6 and not(8.45<t<9.05); e=1 if t>b+.12 else 0; al=b-.75<t<b+.55 or 10.6<t<11.05
    tk=HOLD if have else REST; q=t-b
    stk=HOLD
    if al and t<10.6: u=ss((q+.45)/.4)*(1-ss((q-.35)/.2)); stk=TR(HOLD,MTH,u)
    ca=tp(stk); sc=(ca[0]+(30 if al else 0),ca[1],1.0,.25-(.9*ss((q+.45)/.4)*(1-ss((q-.35)/.2)) if al and t<10.6 else 0),e) if have else None
    ey=None
    if al: ey='sly' if q<-.3 else('grin' if q<0 else 'chew')
    if 10.6<t<11.05: ey='happy'
    if t>11.35: ey='wow'
    d=dict(look=(.6,-.1),mk='grin',ek='heart',brow=(0,-12))
    if b-.95<t<b+.45: d=dict(mk='smile',ek='shut',brow=(0,-8)) if n==0 else dict(look=(.9,-.1),mk='flat',brow=(.35,6))
    if b+.45<=t: d=dict(look=(.8,-.3),mk='open',mo=.8,pup=.34,brow=(-.2,-16))
    if 7.95<t<8.9: d=dict(look=(.95,.1),mk='flat',brow=(.4,8))
    if t>11.0: d=dict(look=(.75,-.85),mk='flat',brow=(.4,6),lid=.15)
    on_wall(c,lambda:(SH(c,SX_,SY_,SS_,t,ey,(-.7,.6) if al and q<0 else(0,.3),trunk=stk if have else REST,cn=sc,tum=.35*(t>7.1)+.35*(t>9.9),sq=.05*bump(t,11.35,11.6)),KSh(c,900,SY_,1.0,t,al=.9 if 1 else 0)))
    if 0<q<1.2: kern(c,SX_+90,SY_-380,q,1,DK)
    sb=d.pop('mk'); L(c,t,cn=e if have else None,trunk=tk,mk=sb,**d)
    if 0<q<1: kern(c,LX+185,LY-300,q,.6)
    kd=dict(look=(-.8,0),mk='smile')
    if 7.95<t<8.5: kd=dict(look=(-.8,-.1),mk='wob',brow=(-.3,-12),hl=(-105,-165),hr=(105,-165))
    gv=ss((t-8.5)/.3)*(1-ss((t-9.05)/.2))
    if 8.45<t<9.2: kd=dict(look=(-.9,0),mk='grin',hl=(lerp(-60,-130,gv),lerp(-80,-190,gv)))
    if n and .1<q<1: kd=dict(look=(-.5,-.85),mk='open',mo=1,pup=.34,brow=(-.2,-16),hl=(-88,-200),hr=(88,-200))
    if t>10.85: kd=dict(look=(-.4,-.9),mk='wob',brow=(-.3,-12),hl=(-95,-215))
    K_(c,KX,KY,t,s=KS,**kd)
    if 8.5<t<9.07: u=ss((t-8.75)/.28); h=kd['hl']; a=tp(HOLD); corn(c,lerp(KX+h[0]*KS-10,LX+a[0]*LS,u),lerp(KY+h[1]*KS-40,LY+a[1]*LS,u)-90*math.sin(PI*u),.92,lerp(-.3,.25,u))
    lantern(c,560,1800,1.15,1,t); flies(c,t); c.restore()
    for q_ in B:
        if q_<t<q_+.95: text(c,'CRUNCH!',540,430,175,'#ff8a2b',rot=-.05 if q_<8 else .05,sc=pop(t,q_,q_+.95,.1))
    if 7.5<t<7.98: text(c,'?!',400,1060,190,'#ffffff',rot=.08,sc=pop(t,7.5,8.05,.1))
    if t>11.35: text(c,'BUUURP!',540,430,175,'#7fe3ff',rot=.04+.03*math.sin(t*40),sc=back((t-11.35)/.12))
def s3(c,t): # 12.2-17.8 catch the shadow out
    c.save(); setc(c,t,1.05,540,1130)
    off=14.05<t<14.95 or 15.45<t<16.45; test=t<14.05
    tk,er,hp,lg=REST,0,0,(0,0)
    if 12.6<t<13.1: tk=UPT
    if 13.1<=t<13.55: er=.8
    if 13.55<=t<14.0: lg=(90,0); 
    d=dict(look=(.75,-.85),mk='flat',brow=(.35,4),lid=.15)
    if off: d=dict(look=(-.5,.1),mk='smile',ek='shut' if t%1>.3 else '',brow=(0,-8))
    if 14.95<t<15.45: d=dict(look=(.75,-.9),mk='teeth',brow=(.4,4),pup=.4)
    if t>16.45: d=dict(look=(.75,-.9),mk='open',mo=1,brow=(-.2,-18),pup=.33)
    s=dict(trunk=tk,ear=er,legs=lg); ey=None; x=SX_; fx=1; ro=0; hat=0; lk=(0,0)
    if off and t<15: s=dict(trunk=wave(t,18,70),ear=.8*math.sin(t*20),legs=(80*max(0,math.sin(t*14)),80*max(0,-math.sin(t*14))),rot=.14*math.sin(t*14)); ey='happy'; x+=30*math.sin(t*7)
    elif off: hat=1; ey='grin'; ro=2*PI*ss((t-15.6)/.75); s=dict(trunk=UPT,ear=.6,legs=(60,0))
    elif t>16.45: hat=1; ey='wow'; s=dict(trunk=UPT,ear=.6,legs=(110,0),rot=.1+.02*math.sin(t*30)); lk=(-.7,.6)
    on_wall(c,lambda:(KSh(c,905,SY_,.95,t),SH(c,x,SY_,SS_,t,ey,lk,ro=ro,hat=hat,**s)))
    L(c,t,trunk=tk,ear=er,legs=lg,**d)
    if test: kd=dict(look=(-.4,-.8),mk='flat',brow=(-.1,-6))
    elif off: kd=dict(look=(-.4,-.9),mk='open',mo=1,pup=.34,brow=(-.2,-16),hl=(-60-40*abs(math.sin(t*16)),-215),hr=(95,-190))
    else: kd=dict(look=(-.8,-.3),mk='wob',brow=(-.3,-10),hl=(-95,-215))
    K_(c,KX,KY,t,s=KS,**kd); lantern(c,560,1800,1.15,1,t); flies(c,t); c.restore()
    if test: text(c,'HMMM...',540,430,170,'#ffffff',rot=-.04,sc=pop(t,12.35,14.05))
    if 14.12<t<14.95: text(c,'LA LA LA!',540,430,160,'#ff9ad0',rot=.05*math.sin(t*14),sc=pop(t,14.12,14.98,.1))
    if 15.6<t<16.45: text(c,'WHEEE!',540,430,175,'#7fe3ff',rot=-.05,sc=pop(t,15.6,16.5,.1))
    if t>16.55: text(c,'A-HA!!',540,430,200,'#ffd23f',rot=-.04+.02*math.sin(t*30),sc=back((t-16.55)/.12))
def dance(t,sp=10.2,a=1):
    b=math.sin(t*sp); return dict(trunk=wave(t,sp,80),ear=.7*math.sin(t*sp*2)*a,legs=(85*max(0,b)*a,85*max(0,-b)*a),rot=.1*b*a,sq=.05*math.sin(t*sp*2))
def s4(c,t): # 17.8-24 dance-off
    c.save(); setc(c,t,1.0+.02*math.sin(t*20.4),540,1140,disco=1); me=19.0<t<20.4 or 21.9<t<22.7; sh=not me and t>18.7
    dl=dance(t) if me or t>22.7 else dict(trunk=REST); ds=dict(trunk=REST,rot=.03*math.sin(t*10)); fx,ro,y,x=1,0,SY_,SX_
    if 20.4<=t<21.15: ds=dict(trunk=UPT,ear=.7,legs=(70,0)); fx=math.cos((t-20.4)*4*PI/.75)
    elif 21.15<=t<21.9: ds=dict(trunk=wave(t,20),ear=.8*math.sin(t*20),legs=(80*max(0,math.sin(t*20)),80*max(0,-math.sin(t*20)))); ro=PI; y=SY_-20
    elif t>=22.7: ds=dance(t,15,1.2); x+=130*math.sin(t*5); fx=1
    on_wall(c,lambda:SH(c,x,y,SS_,t,'grin' if not me else 'sly',(-.7,.5),fx=fx,ro=ro,hat=1,**ds))
    if t<19: f=dict(look=(.75,-.7),mk='teeth',brow=(.45,6))
    elif me: f=dict(look=(0,0),mk='grin',ek='happy',brow=(0,-12))
    elif t<21.9: f=dict(look=(.75,-.85),mk='open',mo=.8,brow=(-.2,-16),pup=.4)
    else: f=dict(look=(.5,-.5),mk='teeth',ek='squeeze',brow=(.3,0))
    L(c,t,LX+(20*math.sin(t*5) if me else 0),LY-30*abs(math.sin(t*10.2))*(me or t>22.7),**f,**dl)
    if t>22.7:
        for i in range(4): u=(t*2+i/4)%1; el(c,LX-190-60*u if i%2 else LX+190+60*u,1330-70*math.sin(PI*u)+60*u,10,15); fs(c,'#7fd6ff',4)
    b=abs(math.sin(t*10.2)); K_(c,KX,KY-50*b,t,s=KS,look=(-.4,-.6),mk='grin',ek='happy' if t>18.8 else '',hl=(-88,-200),hr=(88,-200),brow=(0,-8)); lantern(c,560,1790,1.05,1,t); crowd(c,t); 
    for i in range(6):
        u=(t*.55+i/6)%1; nx,ny=80+i*185+30*math.sin(t*3+i),1150-u*800; f_=['#ffd23f','#ff9ad0','#7fe3ff'][i%3]; k=math.sin(PI*u)+.01; el(c,nx,ny,20*k,15*k,-.3); fs(c,f_,5*k); limb(c,nx+17*k,ny-4,nx+17*k,ny-70*k,6*k,f_,0,3*k)
    c.restore()
    if t<19.0: text(c,'DANCE-OFF!',540,400,150,'#ffd23f',rot=-.04+.03*math.sin(t*20),sc=pop(t,17.95,19.1))
    if 20.45<t<21.85: text(c,'WOOOW!',540,400,170,'#7fe3ff',rot=.04,sc=pop(t,20.45,21.9))
    if t>22.8: text(c,'FASTER!',540,400,180,'#ff8a2b',rot=.05*math.sin(t*15),sc=back((t-22.8)/.12))
def cloth(c,x,y,t,w=1,h=1):
    "tent cloth over running Laddoo, base y"
    c.save(); c.translate(x,y); c.scale(w,h); j=10*math.sin(t*30)
    c.new_path(); c.move_to(-250,-40); c.curve_to(-280,-250,-240,-440+j,-170,-440); c.curve_to(-110,-450,-60,-500,0,-500+j); c.curve_to(60,-500,110,-450,170,-440); c.curve_to(240,-440-j,280,-250,250,-40)
    for i in range(5): x0=250-i*100; c.curve_to(x0-25,-90+j,x0-75,-90-j,x0-100,-40)
    c.close_path(); fs(c,'#f5a94f',9)
    c.save(); c.clip_preserve() if 0 else None; c.restore()
    for q in(-130,0,130): c.new_path(); c.move_to(q*.6,-440); c.curve_to(q*.9,-300,q,-200,q*1.15,-90); rgb(c,'#c9722a',.6); c.set_line_width(7); c.stroke()
    for i in range(5): xx=-160+i*80; c.new_path(); c.arc(xx,-330+abs(i-2)*14,32,0,PI); c.close_path(); fs(c,'#e8476a' if i%2 else '#ffffff',5)
    c.restore()
def s5(c,t): # 24-30 catch it!
    imp=25.15
    if t<imp:
        u=ss((t-24.65)/.5); c.save(); setc(c,t,lerp(1.05,1.2,u),540,1130); 
        on_wall(c,lambda:SH(c,SX_,SY_,SS_,t,'wow' if t>24.4 else 'happy',(-.6,.6),trunk=UPT,ear=.4*math.sin(t*20),hat=1))
        K_(c,KX,KY,t,s=KS,look=(-.8,-.2),mk='open',mo=1,pup=.34,brow=(-.3,-14),hl=(-88,-200),hr=(88,-200))
        run=math.sin(t*26)*60*(t<24.65); L(c,t,lerp(LX,SX_,u),lerp(LY,1330,u)-170*math.sin(PI*u),look=(.5,-.5),mk='teeth' if u<=0 else 'grin',brow=(.45,4),legs=(max(0,run),max(0,-run)) if u<=0 else(40,60),ear=.9*u,rot=-.06*(u<=0)+.3*u,trunk=((60,-330),(170,-450),(230,-560)))
        lantern(c,560,1800,1.15,1,t); c.restore(); text(c,'GOTCHA!',540,400,180,'#ffd23f',rot=-.05,sc=pop(t,24.2,25.3)); return
    q=t-imp; c.save(); cam(c,540,1130,1.0,34*max(0,1-q*2.5) if q<.4 else 5,t); camp(c,t)
    for x in(140,940): limb(c,x,1350,x+(60 if x<500 else -60)*ss(q*3),1350-(760-200*ss(q*3)),16,'#b5793f',0,6)
    if t<28.6:
        w=t-25.5; x=540+(330*math.sin(w*2.35) if w>0 else 0); y=1560+(90*math.sin(w*4.7) if w>0 else 0); st=math.sin(t*24)*46*(w>0); fall=ss((t-28.25)/.3)
        kx=x+(-360 if math.cos(w*2.35)<0 else 360); kx=cl(kx,120,960)
        for sx,o in((-1,max(0,st)),(1,max(0,-st))): limb(c,x+sx*62,y-90,x+sx*66,y-26-o,50,'#93a9e8'); el(c,x+sx*68,y-12-o,40,17); fs(c,'#93a9e8',7)
        cloth(c,x,y,t,1+.3*(1-back(cl(q/.35)))+.2*fall,(back(q/.3)*.95+.05)*(1-.45*fall))
        ru=t*24; K_(c,kx,1720,t,s=KS,look=(-.6 if kx>x else .6,-.3),mk='open',mo=1,pup=.34,brow=(-.3,-14),rot=.12*math.sin(t*12),hl=(-88,-200),hr=(88,-200),legs=((30*math.cos(ru),-14*max(0,math.sin(ru))),(-30*math.cos(ru),-14*max(0,-math.sin(ru)))))
        if w>0:
            for i in range(4): u=(t*2.2+i/4)%1; puff(c,x-math.copysign(180+160*u,math.cos(w*2.35)),y,u,.6,'#cfe8d8')
        lantern(c,560,1890,1.0,1,t); flies(c,t); c.restore()
    else:
        cloth(c,540,1650,0,1.25,.55+.03*math.sin(t*40)*(t<28.8)); K_(c,KX,1740,t,s=KS,look=(-.8,.2),mk='wob',brow=(-.3,-10)); on=1 if t<28.95 or 29.05<t<29.15 else 0; lantern(c,560,1890,1.0,on,t); bits(c,540,1560,(t-28.6)*.8,.6,16,4) if 0 else None
        for i in range(6): u=cl((t-28.6)/.6); puff(c,540+(1 if i%2 else -1)*(200+60*i*u),1660,u,.8,'#cfe8d8')
        c.restore()
        if not on: dark(c,t)
    if q<.8: text(c,'FLOP!',540,500,220,'#ff8a2b',rot=-.05,sc=pop(t,imp,imp+.85,.1))
    if 26.1<t<28.2: text(c,'WHO TURNED OFF',540,330,95,'#ffffff',rot=-.03,sc=pop(t,26.1,28.2)); text(c,'THE LIGHT?!',540,460,140,'#ffd23f',rot=-.03+.02*math.sin(t*20),sc=pop(t,26.2,28.2))
def dark(c,t,a=.82):
    rgb(c,'#141742',a); c.paint()
def deye(c,x,y,s,t,look=(0,0),b=0):
    for q in(-1,1):
        if b: c.new_path(); c.move_to(x+q*46*s-26*s,y); c.line_to(x+q*46*s+26*s,y); rgb(c,'#ffffff'); c.set_line_width(9*s); c.stroke()
        else: el(c,x+q*46*s,y,36*s,43*s); rgb(c,'#ffffff'); c.fill(); el(c,x+q*46*s+look[0]*14*s,y+look[1]*16*s,16*s,19*s); rgb(c,'#141742'); c.fill()
MX,MY,MR=540,760,430
def moon(c,t,u,cl_=0):
    for r,a in((MR+110,.12),(MR+50,.2)): el(c,MX,MY,r,r); rgb(c,'#fff6c8',a*u); c.fill()
    el(c,MX,MY,MR,MR); fs(c,'#fff3b8',9)
    for x,y,r in((-250,-160,56),(255,-230,40),(290,60,50),(-300,90,34)): el(c,MX+x,MY+y,r,r*.9); rgb(c,'#f3dc8a'); c.fill()
def s6(c,t): # 30-37.2
    u=ss((t-31.0)/1.0); lx,kx=300,850
    if t<31.0:
        c.save(); cam(c,540,1130,1.0); camp(c,t); cloth(c,540,1650,0,1.25,.55); c.restore(); dark(c,t,.86); b=30.35<t<30.45 or 30.55<t<30.65
        deye(c,420,1340,1.1,t,(math.sin(t*6),0),b); deye(c,KX,1510,.75,t,(-math.sin(t*6),0),30.4<t<30.5)
        text(c,'UH-OH...',540,900,150,'#ffffff',rot=.03,sc=pop(t,30.05,31.05)); return
    c.save(); cam(c,540,1130,1.0); nightsky(c,t); moon(c,t,u); pty=t>34.6; pp=t-32.0; gv=33.2; fr=33.85
    c.save(); el(c,MX,MY,MR-5,MR-5); c.clip(); sy=1108
    if not pty:
        ex=ss((t-gv)/.3)*(1-ss((t-34.2)/.25)); tk=TR(HOLD,((60,-300),(190,-230),(270,-200)),ex); a=tp(tk)
        y=lerp(1800,sy,back((t-31.7)/.4)); SH(c,MX-40,y,.95,t,'sad' if t<33.2 else('grin' if t<34.0 else 'happy'),(0,.9),trunk=tk,ear=-.2 if t<33.2 else .3*math.sin(t*12),cn=(a[0],a[1],1.05,.25,0) if t<fr-.25 else None,al=.92)
    else:
        SH(c,MX,sy-30*abs(math.sin(t*10)),.86,t,'happy',hat=1,**dance(t)); KSh(c,MX+280,sy-120-40*abs(math.sin(t*10)),.72,t,1,hl=(-88,-200),hr=(88,-200))
        for i,(k,x) in enumerate((('bunny',-285),('frog',-345),)): sil(c,lambda:critter(c,k,MX+x+(0 if i==0 else -20),sy-150-40*abs(math.sin(t*10+1)),.95,t,'happy',1)) if i==0 else None
    c.restore(); q=1-u
    for i,(x,y,s) in enumerate(((300,560,2.6),(720,700,2.9),(380,900,2.8),(700,1010,2.4),(520,430,2.2))): 
        if q>0: cloud(c,x+(-1 if x<540 else 1)*(1-q)*1100,y,s)
    camp(c,t,0); 
    if not pty: cloth(c,540,1650,0,1.25,.5)
    f=dict(look=(.3,-.95),mk='wob',brow=(-.3,-12)) if t<32.1 else(dict(look=(.3,-.95),mk='open',mo=.6,brow=(-.2,-14)) if t<33.2 else dict(look=(.5,-.7),mk='grin',brow=(0,-14)))
    a=tp(HOLD); have=t>fr+.25; hp=(40*abs(math.sin(t*10)) if pty else 0)
    if t>34.0 and not pty: f=dict(ek='heart',mk='grin',brow=(0,-14))
    if pty: f=dict(ek='happy',mk='grin',brow=(0,-12)); f.update({k:v for k,v in dance(t).items() if k!='trunk'})
    L(c,t,lx,1700-hp,cn=0 if have else None,trunk=HOLD if t>gv+.3 else REST,**f)
    if not pty: # cloth skirt in front
        c.save(); c.new_path(); c.move_to(-20,1760); c.curve_to(60,1590,180,1640,300,1610); c.curve_to(450,1570,620,1640,760,1620); c.curve_to(900,1620,1000,1690,1060,1760); c.curve_to(800,1810,300,1810,-20,1760); c.close_path(); fs(c,'#f5a94f',9)
        for i in range(5): c.new_path(); c.arc(330+i*105,1650+(i%2)*10,34,0,PI); c.close_path(); fs(c,'#e8476a' if i%2 else '#ffffff',5)
        c.restore()
    if fr-.25<=t<fr+.25: v=ss((t-fr+.25)/.5); sx,sy_=MX-40+(270+14)*.95,sy+(-200-34)*.95; corn(c,lerp(sx,lx+a[0]*LS,v),lerp(sy_,1700+a[1]*LS,v),lerp(1.0,.92,v),.25+6.28*v); sparkles(c,lerp(sx,lx+a[0]*LS,v),lerp(sy_,1700+a[1]*LS,v),90,t,7,34)
    up=t>33.9; K_(c,kx,1700-hp*1.2,t,s=KS,look=(-.3,-.95),mk='open' if t<33.3 else 'grin',mo=.6,brow=(-.1,-12),ek='happy' if up else '',hl=(-88,-200) if up else(-60,-80),hr=(88,-200) if up else(60,-80))
    if pty: crowd(c,t)
    if t>34.0:
        for i in range(5): v=((t-34)*.55+i/5)%1; heart(c,170+i*185,1350-v*520,26*math.sin(PI*v)+1,lw=4)
    flies(c,t); c.restore()
    if t<31.5: dark(c,t,.86*(1-ss((t-31.0)/.5)))
    if 32.3<t<33.2: text(c,'SORRY...',540,250,150,'#ffffff',rot=-.03,sc=pop(t,32.3,33.25))
    if pty: text(c,'BEST FRIENDS!',540,235,125,'#ffd23f',rot=-.03+.02*math.sin(t*10),sc=back((t-34.7)/.15))
def ncap(c,x,y,s,f,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-118,0); c.curve_to(-100,-150,40,-200,190,-60+8*math.sin(t*3)); c.curve_to(120,-90,110,-40,118,0); c.close_path(); fs(c,f,8); rr(c,-132,-22,264,42,20); fs(c,'#ffffff',7); el(c,192,-46+8*math.sin(t*3),28,28); fs(c,'#ffffff',7); c.restore()
def s7(c,t): # 37.2-43.6 night twist
    c.save(); setc(c,t,kf(t,(37.2,1.0),(39,1.06),(43,1.06)),540,1130,on=.62); br=math.sin(t*2.6); cr=39.85; wk=t>40.35; bp=41.0; al=t>38.4
    e=1 if t>cr+.1 else 0; q=t-cr
    if not al: on_wall(c,lambda:(SH(c,430,SY_+30,.95,t,rot=.06,sq=.02*br),KSh(c,860,SY_+20,1,t)))
    else:
        u=ss((q+.45)/.35)*(1-ss((q-.5)/.25)); rx=((70,-300),(180,-160),(262,-150)); tk=TR(TR(REST,rx,ss((t-38.9)/.4)),MTH,u) if t<cr+.5 else TR(MTH,REST,ss((q-.5)/.25)); a=tp(tk); sl=t<cr-.45
        got=39.3<t<cr+.75; tip=abs(math.sin(t*9))*18*(t<39)
        on_wall(c,lambda:(SH(c,lerp(430,480,ss((t-38.5)/.5)),SY_+30-tip,.95,t,('sly' if sl else('grin' if q<0 else('chew' if q<.9 else('wow' if q<1.15 else 'happy')))),(.8,.7) if sl else(-.5,.7),trunk=tk,cn=(a[0]+20,a[1],1.05,.25,e) if got else None,tum=.3*(q>.1),rot=.05*math.sin(t*14)*(q>1.2)),KSh(c,880,SY_+20-(40*abs(math.sin(t*11)) if q>1.15 else 0),1,t,1 if q>.2 else None,hl=(-88,-200) if q>1.15 else(-60,-80),hr=(88,-200) if q>1.15 else(60,-80))))
        if 0<q<1.2: kern(c,560,1000,q,.9,DK)
    # pillow, heads, quilt
    for x,w in((290,230),(840,170)): rr(c,x-w,1330,2*w,190,80); fs(c,'#e9edff',8)
    d=dict(ek='shut',mk='open',mo=.35+.2*br) if not wk else dict(look=(.8,.5),mk='flat',brow=(.2,-6),pup=.42)
    if t>bp: d=dict(ek='squeeze',mk='open',mo=1.2,ear=.6*bump(t,bp,bp+.5),sq=-.06*bump(t,bp,bp+.3),brow=(-.3,-8))
    if t>bp+.55: d=dict(ek='happy',mk='grin',brow=(0,-12),sq=.03*math.sin(t*24))
    L(c,t,290,1790+4*br,shadow=False,**d); ncap(c,290,1790+4*br-560*LS,.92,'#7fb8ff',t)
    kd=dict(ek='shut',mk='smile') if t<bp else(dict(look=(-.9,0),mk='open',mo=1,pup=.34,brow=(-.2,-14)) if t<bp+.55 else dict(ek='happy',mk='grin',sq=-.04*math.sin(t*24)))
    K_(c,840,1770-3*br,t,s=1.0,shadow=False,**kd); ncap(c,840,1770-3*br-296,.55,'#ff9ad0',t)
    c.new_path(); c.move_to(20,1640); c.curve_to(150,1590,420,1600+6*br,600,1640); c.curve_to(760,1610,950,1600,1060,1640); c.line_to(1090,2300); c.line_to(-10,2300); c.close_path(); fs(c,'#7a5cb8',9); c.save(); c.new_path(); c.move_to(20,1640); c.curve_to(150,1590,420,1600+6*br,600,1640); c.curve_to(760,1610,950,1600,1060,1640); c.line_to(1090,2300); c.line_to(-10,2300); c.close_path(); c.clip()
    for i in range(8):
        for j in range(6):
            if (i+j)%2==0: c.rectangle(-10+i*140,1620+j*110,140,110); rgb(c,['#ff9a5a','#4fc6b4','#ffd23f'][(i+j*2)%3]); c.fill()
            star(c,60+i*140,1675+j*110,24,'#ffffff',0,5,.5)
    c.restore()
    plate(c,565,1640,0,1.0); corn(c,565,1575,.95,.35+(.05*math.sin(t*40) if 39.35<t<cr else 0),e); kern(c,565,1560,q,.6)
    if t<38.9:
        for k in range(3): v=((t-37.2)*.6+k/3)%1; text(c,'Z',330+v*90,1180-v*230,60+60*v,'#ffffff',rot=.25*math.sin(v*9),sc=min(1,v*5)*(1-ss((v-.75)/.25)))
    lantern(c,1000,1880,.0001,0,t); flies(c,t); c.restore()
    if t<38.5: text(c,'GOOD NIGHT!',540,400,140,'#ffd23f',rot=-.04,sc=pop(t,37.35,38.55))
    if cr<t<cr+.75: text(c,'CRUNCH!',540,400,175,'#ff8a2b',rot=.05,sc=pop(t,cr,cr+.8,.1))
    if bp<t<42.0: text(c,'BUUURP!',540,400,190,'#7fe3ff',rot=.04+.03*math.sin(t*40),sc=pop(t,bp,42.05,.12))
    if t>42.0:
        v=ss((t-42.0)/.55); r=lerp(1700,540,v); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path(); c.arc(540,1290,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>42.3: text(c,'LADDOO GANG',540,540,122,'#ffd23f',rot=-.03,sc=back((t-42.3)/.25))
ep1.BREAKS=[0,5.2,12.2,17.8,24,30,37.2,43.6]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

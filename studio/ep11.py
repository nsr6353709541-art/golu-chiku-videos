import inspect, ep1, ep2, ep3, ep4, ep5
from ep5 import *
from ep6 import TR, REST, tipw
from ep10 import say, talk, orange
G=ep4.G; K=ep4.K
UP=((60,-330),(170,-460),(150,-620))
LC,LT,LD,LY='#27b89c','#ffd23f','#fff3d6','#ffe7a8'   # lift body, trim, doors, inside wall
PX,BY=402,lambda n:-215-(n-1)*92                       # lift button n (1-5), local
def cup(c,x,y,s=1,i=0,rot=0,cherry=1):
    f=['#ff8fb8','#8fe0c8','#ffd76a','#c6a2ff','#ffb07a'][i%5]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.new_path(); c.move_to(-40,-46); c.line_to(40,-46); c.line_to(28,0); c.line_to(-28,0); c.close_path(); fs(c,'#c97a45',6)
    for k in(-1,0,1): c.move_to(k*19,-42); c.line_to(k*14,-4)
    rgb(c,'#8c4322'); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-50,-46); c.curve_to(-64,-76,-38,-84,-34,-82); c.curve_to(-34,-112,-8,-116,0,-122); c.curve_to(8,-116,34,-112,34,-82); c.curve_to(38,-84,64,-76,50,-46); c.close_path(); fs(c,f,6)
    for a,b,q in((-26,-62,'#ffffff'),(4,-72,'#ff5f5f'),(26,-58,'#4a9be8'),(-8,-94,'#ffffff')): el(c,a,b,5,5); rgb(c,q); c.fill()
    if cherry: el(c,0,-126,13,13); fs(c,'#ff4458',5)
    c.restore()
# ---------- toys for the shelves
def toy(c,k,x,y,s=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if k=='ball': el(c,0,-44,44,44); fs(c,'#ff6b5e',6); el(c,0,-44,17,44); fs(c,'#ffd23f',5)
    elif k=='blocks':
        for a,b,f,n in((-34,0,'#4aa3ff','A'),(34,0,'#ffb02e','B'),(0,-62,'#ff7aa8','C')): rr(c,a-31,b-62,62,62,10); fs(c,f,6); text(c,n,a,b-31,40,'#ffffff',lw=.12)
    elif k=='drum': rr(c,-50,-70,100,70,12); fs(c,'#e2453c',6); [ (c.move_to(-46+i*23,-62 if i%2 else -8),c.line_to(-23+i*23,-8 if i%2 else -62)) for i in range(4)]; rgb(c,'#ffd23f'); c.set_line_width(6); c.stroke(); el(c,0,-70,50,14); fs(c,'#fff3d6',6)
    elif k=='bear':
        for q in(-1,1): el(c,q*30,-118,16,16); fs(c,'#c98a52',6); el(c,q*36,-10,20,15); fs(c,'#c98a52',6)
        el(c,0,-44,42,42); fs(c,'#c98a52',6); el(c,0,-92,42,37); fs(c,'#c98a52',6); el(c,0,-82,18,13); rgb(c,'#ffe6bd'); c.fill(); [(el(c,q*16,-100,5,6),rgb(c,OUT),c.fill()) for q in(-1,1)]; el(c,0,-87,6,5); c.fill()
    elif k=='rocket':
        for q in(-1,1): c.new_path(); c.move_to(q*26,-50); c.line_to(q*56,0); c.line_to(q*20,-10); c.close_path(); fs(c,'#ff6b5e',6)
        c.new_path(); c.move_to(-32,-8); c.curve_to(-48,-90,-14,-130,0,-146); c.curve_to(14,-130,48,-90,32,-8); c.close_path(); fs(c,'#dff3ff',6); el(c,0,-80,16,16); fs(c,'#4aa3ff',5)
    elif k=='duck': el(c,0,-30,48,30); fs(c,'#ffd93b',6); el(c,26,-74,28,26); fs(c,'#ffd93b',6); c.new_path(); c.move_to(50,-78); c.line_to(76,-68); c.line_to(48,-60); c.close_path(); fs(c,'#ff8a2b',5); el(c,32,-80,5,6); rgb(c,OUT); c.fill()
    c.restore()
WALL={1:('#ffd9a8','#ffcb8a','#b35f9a'),2:('#bfe6ff','#a8dafb','#3b7fc4'),3:('#e6ccff','#d9b8fb','#8a4fc0'),5:('#ffd0de','#ffbfd2','#d9487f')}
TK=['bear','blocks','ball','rocket','drum','duck']
def shop(c,t,f=1):
    a,b,r=WALL[f]; c.rectangle(-900,-900,2900,2310); rgb(c,a); c.fill()
    for i in range(-5,14): c.rectangle(i*150,-900,75,2310); rgb(c,b); c.fill()
    for sx in(0,1):
        x0=-330 if sx==0 else 925
        for j in range(5):
            y=330+j*240; rr(c,x0,y,485,28,10); fs(c,r,7)
            for k in range(3): toy(c,TK[(j*2+k+sx*3+f)%6],x0+85+k*160,y-2,.95,t)
    for i in range(22): x=-160+i*65; y=70+60*math.sin(PI*(i%7)/7); c.new_path(); c.move_to(x-28,y); c.line_to(x+28,y); c.line_to(x,y+58); c.close_path(); fs(c,['#ff6b5e','#ffd23f','#4aa3ff','#5fd08a'][i%4],5)
    c.rectangle(-900,1400,2900,1500); rgb(c,mix(r,'#ffffff',.55)); c.fill()
    for j in range(7):
        y0=1400+j*j*9+j*52; y1=1400+(j+1)**2*9+(j+1)*52
        for i in range(-9,10):
            if (i+j)%2: 
                k0=1+(y0-1400)/700; k1=1+(y1-1400)/700; c.new_path(); c.move_to(540+i*130*k0,y0); c.line_to(540+(i+1)*130*k0,y0); c.line_to(540+(i+1)*130*k1,y1); c.line_to(540+i*130*k1,y1); c.close_path(); rgb(c,mix(r,'#ffffff',.72)); c.fill()
    c.move_to(-900,1400); c.line_to(2000,1400); rgb(c,OUT); c.set_line_width(7); c.stroke()
# ---------- the lift (origin = middle of the doorstep)
def lift(c,x,y,t,s=1,op=0,num='1',ins=None,look=(0,0),ek='',brow=(0,-4),sq=0,rot=0,lid=0,lit=0,puff_=0,wow=0,sh=0,laugh=0,front=None,empty=0):
    if laugh>.03: sq+=.05*laugh*math.sin(t*34); rot+=.035*laugh*math.sin(t*23); ek=ek or 'happy'; op=max(op,.16*laugh*abs(math.sin(t*17)))
    c.save(); c.translate(x+sh*math.sin(t*61),y); c.rotate(rot); c.scale(s*(1+sq*.6),s*(1-sq))
    if not empty:
        # bell on top
        el(c,0,-1046,70,58); fs(c,LT,8); el(c,0,-1106,16,16); fs(c,'#ff6b5e',6)
        b=puff_*70; c.new_path(); c.move_to(-400,-1040); c.line_to(400,-1040); c.curve_to(470,-1040,466,-980,466,-960); c.curve_to(470+b*1.8,-600,470+b*1.8,-200,466,40); c.line_to(-466,40); c.curve_to(-470-b*1.8,-200,-470-b*1.8,-600,-466,-960); c.curve_to(-466,-980,-470,-1040,-400,-1040); c.close_path(); fs(c,LC,10)
        rr(c,-430,-1012,860,250,70); rgb(c,'#48d3b6'); c.fill()
    def hole(): rr(c,-340,-700,680,760,46)
    c.save(); hole(); c.clip()
    c.rectangle(-340,-700,680,760); rgb(c,LY if not empty else '#5b4a78'); c.fill()
    if empty:
        for q in(-60,60): c.move_to(q,-700); c.line_to(q,60)
        rgb(c,'#2c2340'); c.set_line_width(14); c.stroke()
    else:
        for i in range(-3,4): c.rectangle(i*100-22,-700,44,620); rgb(c,'#ffd98a'); c.fill()
        el(c,0,-700,130,46); fs(c,'#fffbe0',6); c.rectangle(-340,-250,680,22); fs(c,'#d98b2b',6)
        c.rectangle(-340,-60,680,130); fs(c,'#e2506c',7)
    if ins and op>.02 and not(op>=.99): ins(c)
    if not empty and op<1:
        w=340*(1-op)+4
        for q in(-1,1):
            c.save(); c.translate(q*340*op,0); xx=-344 if q<0 else 0; c.rectangle(xx,-710,344,790); fs(c,LD,8); rr(c,xx+(50 if q<0 else 54),-630,236,420,26); fs(c,'#bfeaff',7); c.move_to(xx+90,-420); c.line_to(xx+200,-590); c.move_to(xx+150,-390); c.line_to(xx+240,-530); rgb(c,'#ffffff',.9); c.set_line_width(18); c.stroke()
            if op<.5: 
                c.new_path(); c.move_to(q*4,-88+(-40 if wow else 0)); c.curve_to(q*80,-88+(-40 if wow else 0),q*160,-110,q*230,-168 if not wow else -60); rgb(c,OUT); c.set_line_width(13); c.stroke()
            c.restore()
    c.restore(); hole(); rgb(c,LT); c.set_line_width(26); c.stroke(); hole(); rgb(c,OUT); c.set_line_width(7); c.stroke()
    if not empty:
        for q in(-1,1):
            el(c,q*395,-745,44,28); rgb(c,'#ff9db4',.95); c.fill(); eye(c,q*205,-880,78,86,look,lid,LC,ek,.5,brow,q)
        rr(c,-84,-938,168,124,26); fs(c,'#3b2433',8); text(c,str(num),0,-876,92 if len(str(num))<2 else 70,'#7dff9a',lw=.05)
        rr(c,PX-46,-650,92,500,30); fs(c,'#fff3d6',7)
        for n in range(1,6):
            on=lit==n; el(c,PX,BY(n),35,35); fs(c,'#fffbe0' if on else ['','#4aa3ff','#5fd08a','#b07bf0','#ffb02e','#ff7aa8'][n],6)
            if n==5: cup(c,PX,BY(5)+22,.36,2)
            else: text(c,str(n),PX,BY(n),36,'#ffffff',lw=.16)
    if ins and op>=.99: ins(c)
    if front: front(c)
    c.restore()
LX,LYY=540,1560
GI,KI=(85,-8),(-238,0)
def crew(t,g={},k={},kx=None,kfront=0,pre=None,post=None,gy=0):
    def f(c):
        kx_=KI[0] if kx is None else kx; gg=dict(look=(0,0),mk='smile'); gg.update(g); kk=dict(look=(0,0),mk='smile'); kk.update(k); ky=kk.pop('dy',0)
        if pre: pre(c)
        if not kfront: K(c,kx_,KI[1]+ky,t,**kk)
        G(c,GI[0],GI[1]+gy,t,**gg)
        if kfront: K(c,kx_,KI[1]+ky+14,t,**kk)
        if post: post(c)
    return f
def L2G(px,py): return ((px-GI[0])/GS,(py-GI[1])/GS)
def bubble(c,x,y,r,k): # thought bubble with a cupcake
    if k<=.02: return
    for d in(1,0):
        for i in range(9): a=i*2*PI/9; el(c,x+r*.72*k*math.cos(a),y+r*.55*k*math.sin(a),r*.42*k+7*d,r*.4*k+7*d); rgb(c,OUT if d else '#ffffff'); c.fill()
        if not d: el(c,x,y,r*.8*k,r*.6*k); c.fill()
    for a,b,q in((-.1,1.15,.15),(-.02,1.45,.09)): el(c,x+a*r,y+b*r,q*r*k,q*r*k); fs(c,'#ffffff',6)
    cup(c,x,y+62*k*r/150,1.0*k*r/150,0)
def ding(c,t,a,x=540,y=380): say(c,'DING!',x,y,170,t,a,a+.75,'#ffd23f',-.05)
def tongue(c,x,y0,y1,w0,w1,t,wav=0): # the lift's red carpet is its tongue
    if y1-y0<4: return
    c.new_path(); n=12
    X=lambda u:wav*14*math.sin(u*6+t*9)*u
    for i in range(n+1): u=i/n; c.line_to(x-lerp(w0,w1,u)+X(u),lerp(y0,y1,u))
    c.curve_to(x-w1*.9+X(1),y1+70,x+w1*.9+X(1),y1+70,x+w1+X(1),y1)
    for i in range(n,-1,-1): u=i/n; c.line_to(x+lerp(w0,w1,u)+X(u),lerp(y0,y1,u))
    c.close_path(); fs(c,'#f0506e',8); c.new_path(); [c.line_to(x+X(i/n),lerp(y0+10,y1+12,i/n)) for i in range(n+1)]; rgb(c,'#c9304f'); c.set_line_width(12); c.stroke()
def s1(c,t): # 0-5 a lift with a face
    z=kf(t,(0,1.5),(1.45,1.42),(2.1,1.0)); c.save(); cam(c,540,kf(t,(0,820),(1.45,820),(2.1,1080)),z); shop(c,t,1)
    D=3.9; op=ss((t-D-.15)/.3); u=ss((t-4.35)/.6); gl=bump(t,.25,1.35)
    lk=(.8*math.sin(t*2.4),.1) if t<2.2 else(-.5,.75)
    tl=ss((t-4.1)/.25); lift(c,540,1400,t,.8,op,'1',look=lk,laugh=gl*.8,brow=(0,-10) if t>2.2 else(0,-4),sq=-.05*bump(t,D,D+.3))
    tongue(c,540,1430,1430+70*tl,225,235,t)
    a,b=back((t-1.6)/.4),back((t-1.75)/.4); hun=2.75<t<3.9; w=math.sin(t*16)*(u>0)
    gx,gy=lerp(lerp(-330,235,a),600,u),lerp(1730,1440,u); gs=lerp(1,.8,u); kx,ky=lerp(lerp(1400,880,b),420,u),lerp(1760,1430,u)
    c.save(); c.translate(kx,ky); c.scale(gs,gs); K(c,0,-abs(w)*20,t,look=(-.6,-.6) if t<3.9 else(0,-.5),mk='smile' if t<3.9 else 'grin',brow=(0,-8)); c.restore()
    c.save(); c.translate(gx,gy); c.scale(gs,gs); G(c,0,-abs(w)*20,t,look=(.5,-.7) if t<3.9 else(.3,-.4),mk='grin' if not hun else 'open',mo=.6,tum=.22*abs(math.sin(t*15))*hun,tw=10*math.sin(t*30)*hun,brow=(0,-12),ek='heart' if 3.2<t<3.85 else ''); c.restore()
    bubble(c,255,965,150,back((t-2.75)/.25)*(1-ss((t-3.85)/.15)))
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE TICKLISH',540,215,130,'#ffffff',rot=-.04,sc=k); text(c,'LIFT!',540,375,215,'#ffd23f',rot=-.04,sc=k)
    say(c,'hee hee!',540,1790,130,t,.3,1.45,'#7dffd4',.04); say(c,'grrumble',300,1745,110,t,2.8,3.8,'#ffb14a',-.05); ding(c,t,D,540,330)
LX,LYY=540,1600
def view(c,t,f,z=.95,sh=0,fx=540,fy=1060): cam(c,fx,fy,z,sh,t); c.save(); c.translate(540,1600); c.scale(1.12,1.12); c.translate(-540,-1440); shop(c,t,f); c.restore()
POKE=[8.3,8.55,8.8,9.05]
def s2(c,t): # 5-10.6 press five
    P1=6.2; l1=bump(t,P1,7.2); l2=ss((t-8.3)/.3); cl_=ss((t-9.5)/.3); sq=.13*bump(t,9.95,10.5); fly=ss((t-10.3)/.3)
    c.save(); z=kf(t,(5,.95),(5.5,.95),(6.1,1.08),(9.3,1.08),(9.6,.95)); view(c,t,1,z,10*l2,fx=kf(t,(5.5,540),(6.1,590),(9.3,590),(9.6,540)))
    r1=ss((t-5.5)/.6)*(1-ss((t-6.5)/.3)); r2=ss((t-7.9)/.35)*(1-ss((t-9.3)/.2)); pk=max([bump(t,p-.1,p+.12) for p in [P1]+POKE]); tip=L2G(PX-26+10*pk-30*(1-pk),BY(5)+4)
    tk=TR(REST,((70,-360),(200,-560),tip),max(r1,r2)); q=7.15<t<7.95
    ins=crew(t,dict(trunk=tk,look=(.9,-.6) if t<6.3 or 7.9<t<8.5 else(-.3,-.9),mk='grin' if t<6.3 else('wob' if t<7.9 else('teeth' if t<8.6 else 'open')),mo=.8,brow=(0,-10) if t<6.3 else(-.25,-14),pup=.5 if t<6.3 else .4),dict(look=(.7,-.6) if t<6.3 else(.2,-.9),mk='smile' if t<6.3 else('open' if t>8.4 else 'flat'),mo=.7,brow=(-.2,-12),hl=(-60,-80) if t<8.4 else(-60,-200),hr=(60,-80) if t<8.4 else(60,-200)))
    lift(c,LX,LYY-2300*fly,t,1,1-cl_,'1' if t<10.3 else '?',ins,look=(.6,.6) if t<P1 else(.0,.6),laugh=max(l1,l2*(t<9.95)),sq=sq-.15*fly,lit=5 if t>P1 and (t<7 or t>8.3) else 0,brow=(0,-6))
    c.restore()
    say(c,'boop',810,760,90,t,P1-.02,6.6,'#ffd23f',.1); say(c,'HEE HEE!',470,330,165,t,6.35,7.3,'#7dffd4',-.04); say(c,'?',350,1000,170,t,7.3,7.95,rot=-.1); say(c,'?',760,930,190,t,7.35,7.95,rot=.1)
    say(c,'HA HA HA!',520,330,175,t,8.45,10.2,'#7dffd4',.03)
# ---------- the lift shaft, toy floors rush by
def shaft(c,t,Y,num,laugh=1,v=1):
    H_=760
    for r in range(-1,4):
        n=int(Y//H_)+r; y=1960+(Y%H_)-r*H_; a,b,d=[WALL[1],WALL[2],WALL[3],WALL[5]][n%4]
        c.rectangle(-60,y-H_,1200,H_); rgb(c,a); c.fill()
        for i in range(0,9,2): c.rectangle(i*130-60,y-H_,70,H_); rgb(c,b); c.fill()
        for sx in(0,1): 
            x=100 if sx==0 else 980; toy(c,TK[(n*2+sx)%6],x,y-60,1.35,t); rr(c,x-125,y-400,250,22,8); fs(c,d,6); toy(c,TK[(n*2+sx+3)%6],x,y-398,1.2,t)
        c.rectangle(-60,y-60,1200,60); fs(c,d,8)
    c.rectangle(215,-60,650,2100); fs(c,'#4b3d68',9)
    for x in(300,780): c.move_to(x,-60); c.line_to(x,2000)
    rgb(c,'#8477a8'); c.set_line_width(18); c.stroke()
    c.move_to(540,-60); c.line_to(540,800); rgb(c,'#d8cfe8'); c.set_line_width(16); c.stroke()
    for i in range(10): 
        x=240+(i*67)%600; yy=(i*431+t*2600*v)%2400-250; c.move_to(x,yy); c.line_to(x,yy+170*v)
    rgb(c,'#ffffff',.45); c.set_line_width(9); c.stroke()
    lift(c,540+14*math.sin(t*31),1440+30*math.sin(t*13),t,.6,0,num,laugh=laugh,sq=-.06*v,rot=.05*math.sin(t*9))
BC=['#ff6b5e','#ffd23f','#4aa3ff','#5fd08a','#ff8fc0','#b07bf0']
def bl(c,x,y,r,i,a=0):
    c.save(); c.translate(x,y); c.rotate(a); el(c,0,0,r,r); fs(c,BC[i%6],6)
    if i%3==0: el(c,0,0,r*.38,r); rgb(c,'#ffffff',.85); c.fill()
    el(c,-r*.4,-r*.45,r*.22,r*.14,-.6); rgb(c,'#ffffff',.7); c.fill(); c.restore()
def balls(c,t,lev,tilt=0):
    i=0
    for r in range(16):
        y=lev+40+r*82
        if y>2250: break
        for j in range(-4,14): i+=1; x=j*112+(r%2)*56+((i*37)%23-11); bl(c,x,y+14*math.sin(t*4+x*.012+r)+((i*53)%29-14)+tilt*(x-540)*.35,62,i*7+r*3,i)
def s3(c,t): # 10.6-17 floor 2: balls
    if t<11.9: shaft(c,t,(t-10.6)*2100,'1' if t<11.3 else '2'); say(c,'HA HA HA!',540,420,165,t,10.65,11.85,'#7dffd4',-.05); return
    D=12.0; B=12.95; op=ss((t-D-.15)/.25)*(1-ss((t-16.3)/.3)); lev=kf(t,(B,2150),(13.75,1210),(14.1,1290),(16.0,1290),(16.9,1420)); fl=t>13.5; lg=ss((t-15.5)/.2)
    c.save(); view(c,t,2,.95,12*bump(t,12.55,13.9)+9*lg); bob=12*math.sin(t*5); hit=13.3<t<14.0
    tk=REST if t<13.9 else TR(REST,((40,-400),(120,-560),(60,-690)),ss((t-13.9)/.3)); p=dict(look=(0,.2),mk='grin',brow=(0,-12)) if t<12.6 else(dict(look=(.2,.7),mk='wob',brow=(-.3,-14),pup=.38) if t<13.3 else dict(look=(0,-.9) if t>14.2 else(0,0),mk='open',mo=.8,ek='squeeze' if hit else '',brow=(-.1,-14)))
    def post(c):
        if t>14.0: x,y=tipw(tk,*GI); bl(c,x,y-58-abs(math.sin(t*9))*60,56,2,t*5)
    ins=crew(t,dict(trunk=tk,**p),dict(look=(0,.5),mk='smile' if t<12.6 else 'open',mo=.8,pup=.5 if t<12.6 else .36,brow=(-.2,-12)) if t<13.3 else dict(dy=3000),gy=0,post=post)
    lift(c,LX,LYY,t,1,op,'2',ins,look=(0,.8),ek='',laugh=lg,brow=(0,-8) if t>12.6 else(0,-4))
    if t>B:
        balls(c,t,lev,.25*bump(t,B,14.0))
        if t<14.3:
            R=random.Random(3)
            for i in range(26): q=(t-B)*1.0-R.random()*.5; q>0 and bl(c,R.uniform(-40,1120)+R.uniform(-200,200)*q,2000-R.uniform(1500,2300)*q+2100*q*q,R.uniform(44,66),i,q*8)
        if fl:
            u=back((t-13.5)/.4); x=300+70*math.sin(t*2.2); y=lev+30+bob; bl(c,x,y-50*u,92,2,t*4*math.cos(t*2.2)); K(c,x,y-132*u,t,shadow=False,rot=.18*math.sin(t*2.2),look=(.3,0),mk='grin',ek='happy' if t>14.3 else '',hl=(-95,-190),hr=(95,-190),legs=((-34,0),(34,0)),brow=(0,-12))
    c.restore()
    ding(c,t,D,540,330); say(c,'WHOOSH!',540,420,190,t,13.05,14.0,'#7fe3ff',-.05); say(c,'hee hee hee!',540,340,145,t,15.5,16.7,'#7dffd4',.04)
# ---------- costumes
def crown(c,x,y,s=1,f='#ffd23f'):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-95,10); c.line_to(-112,-100); c.line_to(-50,-50); c.line_to(0,-125); c.line_to(50,-50); c.line_to(112,-100); c.line_to(95,10); c.close_path(); fs(c,f,8)
    for a,b,q in((-112,-104,'#ff6b5e'),(0,-130,'#4aa3ff'),(112,-104,'#ff6b5e')): el(c,a,b,15,15); fs(c,q,5)
    for a in(-50,0,50): el(c,a,-14,11,13); fs(c,'#ff7aa8',4)
    c.restore()
def cape(c,x,y,w,h,f): c.new_path(); c.move_to(x-w*.45,y-h); c.line_to(x+w*.45,y-h); c.curve_to(x+w*.9,y-h*.5,x+w,y-h*.1,x+w*1.02,y); c.line_to(x-w*1.02,y); c.curve_to(x-w,y-h*.1,x-w*.9,y-h*.5,x-w*.45,y-h); c.close_path(); fs(c,f,8); [ (el(c,x-w+i*w/4,y,w*.13,w*.1),fs(c,'#ffffff',5)) for i in range(9)]
def wig(c,x,y,r,s=1):
    for i in range(9): a=PI+i*PI/8; el(c,x+r*1.08*math.cos(a),y+r*.95*math.sin(a),r*.34,r*.34); fs(c,BC[i%6],6)
def bow(c,x,y,s=1,f='#ffd23f'):
    for q in(-1,1): c.new_path(); c.move_to(x,y); c.curve_to(x+q*40*s,y-60*s,x+q*100*s,y-60*s,x+q*96*s,y); c.curve_to(x+q*100*s,y+60*s,x+q*40*s,y+60*s,x,y); c.close_path(); fs(c,f,7); el(c,x+q*62*s,y,13*s,13*s); rgb(c,'#ff6b5e'); c.fill()
    el(c,x,y,20*s,22*s); fs(c,'#ff6b5e',6)
def dress(n,t,g,k):
    gx,gy=GI; kx,ky=KI; H=lambda v:gy-v*GS; h=lambda v:ky-v*CS
    if n==0: return crew(t,g,k)
    if n==1: return crew(t,g,k,pre=lambda c:(cape(c,kx,ky,112,200,'#7a3fb5'),cape(c,gx,gy,205,265,'#e2453c')),post=lambda c:(crown(c,gx,H(560),1.0),crown(c,kx,h(286),.62)))
    if n==2:
        def post(c): wig(c,gx,H(470),170*GS*1.05); wig(c,kx,h(240),94*CS*1.05); x,y=tipw(g.get('trunk',REST),gx,gy); el(c,x+10,y-6,40,40); fs(c,'#ff4458',7); el(c,x-4,y-20,10,8); rgb(c,'#ffffff',.8); c.fill(); bow(c,gx-10,H(215),1.0); bow(c,kx,h(140),.55,'#4aa3ff'); el(c,kx,h(206),21,21); fs(c,'#ff4458',6)
        return crew(t,g,k,post=post)
    def pre(c): # each dressed up as the other
        tube(c,((gx+60,gy-50),(gx+330,gy-20),(gx+300,gy-420),(gx+190,gy-330)),lambda u:26+62*math.sin(PI*min(1,.12+u*.72))**.8,'#e58a3c',8)
    def post(c):
        for q in(-1,1): c.new_path(); c.move_to(gx+q*36,H(575)); c.curve_to(gx+q*50,H(690),gx+q*108,H(715),gx+q*116,H(690)); c.curve_to(gx+q*126,H(620),gx+q*120,H(580),gx+q*104,H(540)); c.close_path(); fs(c,'#e58a3c',8); el(c,gx+q*86,H(625),13,30,q*.35); rgb(c,'#ffb3a0'); c.fill()
        for q in(-1,1): el(c,kx+q*112,h(232),62,76); fs(c,'#93a9e8',7); el(c,kx+q*116,h(228),40,52); rgb(c,'#ffb3c6'); c.fill()
        K(c,kx,ky,t,**{**k,'shadow':False}); w=14*math.sin(t*9); tube(c,((kx,h(212)),(kx-4,h(150)),(kx+20+w,h(95)),(kx+74+w,h(120))),lambda u:22-7*u,'#93a9e8',6)
    return crew(t,g,k,pre=pre,post=post)
SNAP=[17.75,18.95,20.2]
def s4(c,t): # 17-22.6 floor 3: dress-up
    n=sum(t>a+.16 for a in SNAP); op=ss((t-17.2)/.2)*(1-ss((t-22.2)/.25))
    for a in SNAP: op=min(op,1-ss((t-a)/.12)+ss((t-a-.2)/.14))
    jig=min(1,max([math.exp(-max(0,t-a)*4)*(t>a) for a in SNAP]))
    c.save(); view(c,t,3,.95,14*jig*(t<21)); 
    hb=abs(math.sin(t*9)); 
    if n==0: g,k=dict(look=(0,.1),mk='flat',lid=.1),dict(look=(0,.1),mk='flat')
    elif n==1: g,k=dict(look=(-.3,-.1),mk='grin',lid=.35,brow=(.1,-10),ear=.2),dict(look=(.2,-.1),mk='smile',lid=.3,brow=(0,-8),hr=(88,-200))
    elif n==2: g,k=dict(look=(-.8,.1),mk='grin',ek='happy' if t>19.6 else '',ear=.4*math.sin(t*14)),dict(look=(.8,-.2),mk='grin',ek='happy' if t>19.6 else '',hl=(-88,-200),hr=(88,-200))
    else:
        w=t>20.95; g,k=dict(look=(-.95,.2),mk='flat' if not w else('open' if t<21.6 else 'grin'),mo=1,pup=.5 if not w else .34,brow=(-.3,-16),ek='happy' if t>21.65 else ''),dict(look=(.95,-.3),mk='flat' if not w else('open' if t<21.6 else 'grin'),mo=1,pup=.5 if not w else .34,brow=(-.3,-14),ek='happy' if t>21.65 else '',hr=(60,-80) if not w else(88,-200),hl=(-60,-80) if not w else(-88,-200))
    lift(c,LX,LYY,t,1,op,'3',dress(n,t,g,k),look=(.2,.8),ek='happy' if jig>.35 or t>21.7 else '',sq=.07*jig*math.sin(t*38),brow=(0,-8))
    if jig>.02:
        for i in range(12): a=i*PI/6+.3; q=(1-jig); star(c,540+math.cos(a)*(330+420*q),1230+math.sin(a)*(360+420*q),60*jig,BC[i%6],a,5,.5)
    c.restore()
    for a,s,f in zip(SNAP,('ZIP!','ZAP!','ZOOP!'),('#ffd23f','#ff8fc0','#7fe3ff')): say(c,s,540,340,210,t,a,a+.85,f,-.05)
    say(c,'AAAH!',540,350,200,t,21.0,21.75,'#ffffff',.05)
def s5(c,t): # 22.6-28.2 back at one, Phudki has an idea
    op=ss((t-22.8)/.2)*(1-ss((t-27.55)/.2)); TA=25.95; lg=ss((t-TA)/.35)*(.45+.55*ss((t-26.4)/.6))*(t<27.8); fly=ss((t-28.0)/.2); sq=.16*bump(t,27.75,28.15)
    c.save(); z=kf(t,(22.6,.95),(24.5,.95),(25.2,1.1),(27.4,1.1),(27.6,.95)); view(c,t,1,z,13*lg,fx=kf(t,(24.5,540),(25.2,610),(27.4,610),(27.6,540)),fy=kf(t,(24.5,1060),(25.2,1120),(27.4,1120),(27.6,1060)))
    sad=23.5<t<25.9; rum=bump(t,23.9,24.7)
    mv=ss((t-25.1)/.5); kx=lerp(KI[0],175,mv); ky=-190*math.sin(PI*mv)
    tip=(PX-6-kx)/CS; sweepy=math.sin(t*15); ts=None
    if t>25.6: q=ss((t-25.6)/.25); ts=TR4(((30,-50),(185,-10),(215,-190),(128,-290)),((30,-60),(150,-60),(tip+40,-180),(tip-10,-330+130*sweepy)),q)
    def post(c):
        if sad and t<25.12: tears(c,GI[0],GI[1]-455*GS,t,.75)
        if 24.75<t<25.5: bulb(c,KI[0]+(kx-KI[0]),-470+ky,back((t-24.75)/.2)*1.1)
    g=dict(look=(0,.3),mk='grin') if t<23.1 else(dict(look=(.0,.2),mk='flat',lid=.3,brow=(-.3,-4)) if t<23.5 else(dict(look=(-.2,.5),mk='wob',lid=.15,brow=(-.45,-10),ear=-.3,tum=.25*rum*abs(math.sin(t*19)),tw=18*math.sin(t*38)*rum) if t<25.9 else dict(look=(.6,-.2),mk='open' if t<26.6 else 'grin',mo=.8,brow=(-.1,-14),ek='happy' if t>26.8 else '',ear=.3*math.sin(t*16))))
    k=dict(look=(.2,.2),mk='flat') if t<24.1 else(dict(look=(.95,-.2),mk='flat',hr=(38,-170),brow=(.2,0)) if t<24.75 else dict(look=(.6,-.3) if t<25.6 else(.9,-.2),mk='grin',lid=.25 if t>25.6 else 0,brow=(.25,4) if t>25.6 else(0,-14),hl=(-60,-80) if t<25.6 else(-52,-195),hr=(60,-200) if t<25.1 else(52,-195) if t>25.6 else(60,-80)))
    lift(c,LX,LYY-2300*fly,t,1,op,'1' if t<28 else '?',crew(t,g,dict(tstretch=ts,dy=ky,**k),kx=kx,kfront=t>25.1,post=post),look=(0,.7) if t<TA else(.6,.5),laugh=lg,sq=sq-.15*fly,brow=(0,-6))
    c.restore()
    ding(c,t,22.7,540,330); say(c,'1?!',540,350,210,t,23.42,24.05,'#ff8fc0',-.05); say(c,'grrumble',560,350,125,t,24.05,24.85,'#ffb14a',.05)
    say(c,'TICKLE TICKLE!',540,1745,124,t,25.95,27.5,'#ffd23f',-.03); say(c,'HA HA HA!!',540,290,lerp(140,185,ss((t-26.3)/.8)),t,26.25,27.95,'#7dffd4',.03)
def TR4(p,q,u): return tuple((lerp(a,b,u),lerp(d,e,u)) for (a,d),(b,e) in zip(p,q))
def spring(c,x,y0,y1,w=150,n=9):
    for lw,f in((44,OUT),(28,'#c6cfdb')):
        c.new_path()
        for i in range(n*12+1): u=i/(n*12); c.line_to(x+w*math.sin(u*n*2*PI),lerp(y0,y1,u)+22*math.cos(u*n*2*PI))
        rgb(c,f); c.set_line_width(lw); c.stroke()
RB=30.0
def s6(c,t): # 28.2-33 through the roof on a spring
    if t<29.9:
        q=t-28.2; n=int(1+q*5.2); shaft(c,t,1500*q+1500*q*q,str(n) if n<8 else '?!',1,1.5); say(c,'HA HA HA HA!',540,420,135,t,28.25,29.85,'#7dffd4',.06*math.sin(t*20)); return
    q=t-RB; c.save(); cam(c,540,960,1,26*max(0,1-q*2)*(q>0),t)
    g=cairo.LinearGradient(0,0,0,1900); g.add_color_stop_rgb(0,*hx('#4fb2f2')); g.add_color_stop_rgb(1,*hx('#d8f5ff')); c.rectangle(-200,-200,1500,2400); c.set_source(g); c.fill()
    el(c,900,260,95,95); fs(c,'#ffdf4d',7)
    for i,(x,y,s) in enumerate(((160,330,1.1),(820,620,1.2),(90,900,1.0),(980,1060,.9),(480,140,.9))): cloud(c,x+30*math.sin(t*.8+i),y,s)
    for i in range(3): bird(c,(150+i*390+t*60)%1300-100,430+i*190+20*math.sin(t*3+i),t,1,1)
    dn=ss((t-32.45)/.45); Y=1640-(740*back(q/.35)+120*math.sin(max(0,q-.35)*6.2)*math.exp(-max(0,q-.35)*.25) if q>0 else 0)*(1-dn)+dn*700
    rf=1600
    if q>0: c.save(); c.rectangle(-100,-900,1300,rf+900+40); c.clip(); spring(c,540,rf+60,Y+20,120,7); c.restore()
    c.save(); c.rectangle(-100,-900,1300,rf+900+(-2)); c.clip() if q>-.1 else None
    st=math.cos(max(0,q-.35)*6.2)*.07*(q>.35)
    hands=dict(hl=(-92,-200),hr=(92,-200))
    ins=crew(t,dict(look=(0,0),mk='open',mo=1,ek='happy' if t>30.7 else '',ear=.9*abs(math.sin(t*9)),trunk=UP,brow=(0,-14)),dict(mk='grin',ek='happy' if t>30.9 else '',brow=(0,-12),dy=-30*abs(math.sin(t*9)),**hands))
    if q>0: lift(c,540,Y,t,.72,ss((q-.25)/.2),'!!',ins,laugh=.8,sq=-.14*bump(q,0,.5)-st,rot=.10*math.sin(q*4.2))
    c.restore()
    # the roof with its open hatch
    for x0,x1,s in((-100,250,-1),(830,1200,1)): c.rectangle(x0,rf,x1-x0,500); fs(c,'#ff8f7a',9)
    c.rectangle(-100,rf+60,1300,500); fs(c,'#ff8f7a',9)
    for i in range(-1,10): 
        c.rectangle(i*130+(0),rf+130,86,100); fs(c,'#bfeaff',6)
    for i in range(-1,14): el(c,i*92,rf+62,46,40); fs(c,['#ffd23f','#ffffff'][i%2],7)
    for sx in(-1,1): 
        a=(1.15+.1*math.sin(t*12)*math.exp(-max(0,q)*2))*(cl(q/.1) if q>0 else 0); c.save(); c.translate(540+sx*290,rf+30); c.rotate(sx*a); rr(c,-290 if sx>0 else 0,-22,290,44,10); fs(c,'#b35f9a',8); c.restore()
    if q>0:
        R=random.Random(8)
        for i in range(34): a=R.uniform(-PI,0); v=R.uniform(500,1500); x=540+math.cos(a)*v*q; y=1550+math.sin(a)*v*1.3*q+700*q*q; y<2100 and bl(c,x,y,R.uniform(22,46),i,q*9)
    c.restore(); say(c,'BOING!',540,1790,215,t,RB,31.0,'#ffd23f',.05*math.sin(t*25)); say(c,'WHEEEEE!',540,1790,190,t,31.1,32.6,'#7fe3ff',-.04)
# ---------- snack floor
SN=[('cup',-250,0,0),('cup',-150,0,1),('cup',150,0,2),('cup',250,0,3),('lad',-52,-34,0),('lad',52,-34,0),('sam',-200,-112,0),('sam',200,-112,0),('lad',0,-118,0),('cup',-100,-96,4),('cup',100,-96,0),('cup',0,-168,2)]
def snack(c,k,x,y,i,s=1,r=0):
    if k=='cup': cup(c,x,y,s,i,r)
    elif k=='lad': laddoo(c,x,y-12*s,48*s,0,r)
    else: samosa(c,x,y,.8*s,r)
TY=1640
def board(c,x=540,y=TY): 
    for q in(-1,1): limb(c,x+q*230,y+20,x+q*240,y+185,26,'#a9552b')
    c.new_path(); c.move_to(x-330,y); c.line_to(x+330,y); c.line_to(x+345,y+90); [c.curve_to(x+345-i*69-10,y+130,x+345-i*69-59,y+130,x+345-(i+1)*69,y+90) for i in range(10)]; c.close_path(); fs(c,'#ffffff',8)
    for i in range(6): el(c,x-275+i*110,y+56,20,20); rgb(c,'#ff8fb8'); c.fill()
    el(c,x,y,335,36); fs(c,'#ffe3ee',8)
GP,KP=(222,1800),(915,1800)
def s7(c,t): # 33-38.2 snacks at last ... and then a tongue
    D=33.1; OUT_=34.05; u=ss((t-OUT_)/.5); SL=35.95; CH=36.75; BU=37.65; op=ss((t-D-.15)/.25)
    if t>CH-.1: op=1-ss((t-CH+.1)/.1)
    mun=CH<t<BU-.1; bu=bump(t,BU,BU+.5)
    if t>BU: op=.55*bu
    c.save(); cam(c,540,kf(t,(33,1120),(34.9,1120),(35.3,1150)),kf(t,(33,1.06),(34.2,1.0),(36.7,1.0),(37.2,1.04)),14*bu,t); shop(c,t,5)
    hun=34.95<t<SL; lk=(0,.2) if t<34.9 else(0,1); hp=abs(math.sin(t*10))*28*(u>=1)*(t<35.3)
    g=dict(look=(.0,.6),mk='grin',ek='heart' if t>33.5 else '',ear=.4*math.sin(t*12)); k=dict(look=(.2,.6),mk='grin',ek='heart' if t>33.6 else '',hl=(-88,-200),hr=(88,-200))
    lift(c,540,1400,t,.8,op,'5',crew(t,g,k) if u<=0 else None,look=lk,ek='happy' if mun or t>BU else '',puff_=(.7+.5*abs(math.sin(t*16)) if mun else .9*(CH<=t<BU+.2)) if t>CH else 0,sq=.05*math.sin(t*32)*mun-.07*bu+.05*bump(t,CH-.05,CH+.15),brow=(-.1,-16) if hun else(0,-6))
    board(c)
    ex=ss((t-35.35)/.4)*(1-ss((t-36.35)/.35)); 
    if ex>.01: tongue(c,540,1395,lerp(1400,TY-20,ex),200,lerp(150,300,ex),t,1)
    for i,(kd,x,y,n) in sorted(enumerate(SN),key=lambda q:0):
        q=cl((t-SL-.03*i)/.42)
        if q>=1: continue
        e=q*q; X,Y=lerp(540+x,540+.25*x,e),lerp(TY+y-4,1200,e)-170*math.sin(PI*q)*.6; snack(c,kd,X,Y,n,lerp(1,.45,e),q*6*(1 if i%2 else -1))
    if u>0:
        st=t>SL+.15; g=dict(look=(.8,.4),mk='grin',ek='heart' if t<35.2 else '') if not st else dict(look=(.9,-.6),mk='open' if t<BU else 'wob',mo=.9,pup=.34,brow=(-.3,-16),ear=-.2); k=dict(look=(-.8,.3),mk='grin',ek='heart' if t<35.2 else '',hl=(-88,-200),hr=(88,-200)) if not st else dict(look=(-.9,-.6),mk='open' if t<BU else 'flat',mo=.8,pup=.36,brow=(-.3,-14))
        ar=170*math.sin(PI*u); s=lerp(.8,1,u)
        for who in 'kg':
            a,b,P=(KI[0],KI[1],KP) if who=='k' else(GI[0],GI[1],GP); c.save(); c.translate(lerp(540+a*.8,P[0],u),lerp(1400+b*.8,P[1],u)-ar-hp); c.scale(s,s); (K if who=='k' else G)(c,0,0,t,**(k if who=='k' else g)); c.restore()
    if bu>.02:
        R=random.Random(4)
        for i in range(18): q=(t-BU)*1.6; a=R.uniform(0,2*PI); v=R.uniform(200,620); el(c,540+math.cos(a)*v*q,1250+math.sin(a)*v*q+200*q*q,R.uniform(7,14),R.uniform(7,14)); fs(c,BC[i%6],4)
    c.restore()
    ding(c,t,D,540,330); say(c,'SNACKS!',540,330,200,t,33.9,34.95,'#ff8fb8',-.04); say(c,'SLUUURP!',540,330,195,t,35.9,36.72,'#ff8fb8',.05); say(c,'MUNCH MUNCH!',540,330,112,t,36.8,37.62,'#ffffff',-.03); say(c,'BURP!',540,1010,240,t,BU,38.2,'#ffd23f',.05*math.sin(t*30))
def cake(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); el(c,0,0,265,34); fs(c,'#dfe7ee',7)
    for w,h,y0,f,d in((225,130,-8,'#ffb3cf','#fff3f8'),(165,115,-138,'#a9ecd8','#ffffff'),(105,100,-253,'#ffe08a','#ffffff')):
        rr(c,-w,y0-h,2*w,h,24); fs(c,f,8); c.new_path(); c.move_to(-w,y0-h+24); c.curve_to(-w,y0-h-4,-w+20,y0-h,-w+24,y0-h); c.line_to(w-24,y0-h); c.curve_to(w-20,y0-h,w,y0-h-4,w,y0-h+24)
        n=int(w/25); st=2*w/n; [c.curve_to(w-i*st,y0-h+70,w-(i+1)*st,y0-h+70,w-(i+1)*st,y0-h+26) for i in range(n)]; c.close_path(); fs(c,d,6)
        for i in range(int(w/38)): el(c,-w+38+i*76,y0-26,11,11); fs(c,BC[i%6],4)
    star(c,0,-400,58+6*math.sin(t*9),OUT,.1*math.sin(t*5),5,.5); star(c,0,-400,44+6*math.sin(t*9),'#ffd23f',.1*math.sin(t*5),5,.5); c.restore()
def s8(c,t): # 38.2-45 sorry! more for everyone, and a tickle back
    UPP=39.15; DN=40.0; fly=ss((t-UPP)/.22)*(1-back((t-DN)/.25)) if t<DN+.3 else 0; away=UPP<t<DN+.3; op=ss((t-DN-.35)/.2); ck=back((t-40.6)/.35); party=40.95<t<42.25; TK_=42.45; tt=ss((t-TK_)/.25); ZI=43.3
    c.save(); cam(c,540,1135,1.0,10*bump(t,DN,DN+.4),t); shop(c,t,5)
    if away: lift(c,540,1400,t,.8,1,empty=1)
    chew=41.5<t<42.2
    if chew: op=.5+.5*math.sin(t*22)
    sry=t<UPP; c.save(); c.rectangle(-300,-400,1700,1850); c.clip() if away else c.new_path()
    lift(c,540,1400-1700*fly,t,.8,op,'5' if t<UPP else('5' if t>DN else '6'),None,look=(-.5,.8) if sry else((-.7,.7) if t>TK_-.2 else(0,.7)),wow=sry,lid=.0,brow=(-.4,-12) if sry else((.2,-2) if t>TK_ else(0,-8)),ek='happy' if party or t>42.9 else '',sq=.06*bump(t,39.0,39.2)+.09*bump(t,DN+.1,DN+.35))
    c.restore()
    board(c)
    if t<40.6: [(el(c,540+x,TY-6,8,6),fs(c,'#ffb02e',4)) for i,(x,r) in enumerate(((-160,0),(-40,0),(70,0),(190,0),(10,0)))]
    if t>40.6: q=cl((t-40.6)/.35); cake(c,540,lerp(1380,TY-8,ss(q))-120*math.sin(PI*q),lerp(.5,.92,q),t)
    # tongue tickles Laddoo's tummy
    hop=abs(math.sin(t*9.4))*42*party; lau=t>TK_+.15
    c.save()
    sad=t<39.3; rum=bump(t,38.35,39.0)
    eat=ss((t-41.0)/.2)*(1-ss((t-41.45)/.15)); fd=((70,-290),(170,-190),(60,-300))
    tk=REST if not party else TR(UP,fd,eat); tk=UP if lau else tk
    gk=dict(look=(.7,-.3),mk='wob',lid=.15,brow=(-.45,-10),ear=-.3,tum=.22*rum*abs(math.sin(t*19)),tw=16*math.sin(t*38)*rum) if sad else(dict(look=(.5,-1) if t<DN else(.8,-.4),mk='open' if t<40.6 else 'grin',mo=.6,brow=(-.2,-14)) if t<40.75 else dict(look=(.8,-.2),mk='grin' if not lau else 'open',mo=1,ek='heart' if t<41.3 else('happy' if t<TK_-.1 else('' if not lau else 'squeeze')),ear=.5*math.sin(t*14),tum=.12,rot=.09*math.sin(t*22)*lau,sq=.05*math.sin(t*30)*lau,legs=(max(0,math.sin(t*20))*40*lau,max(0,-math.sin(t*20))*40*lau),brow=(0,-12)))
    G(c,GP[0],GP[1]-hop,t,trunk=tk,**gk)
    if eat>.05 or 40.95<t<41.5: x,y=tipw(tk,GP[0],GP[1]-hop); cup(c,x+6,y+20,.62,0)
    kk=dict(look=(-.7,-.5),mk='flat',brow=(-.3,-10)) if t<39.3 else(dict(look=(-.4,-1) if t<DN else(-.7,-.3),mk='open' if t<40.6 else 'grin',mo=.6,brow=(-.1,-14)) if t<40.75 else dict(look=(-.9,-.1),mk='grin',ek='heart' if t<41.3 else 'happy',hl=(-88,-200),hr=(88,-200),brow=(0,-12)))
    K(c,KP[0],KP[1]-hop*1.1-25*abs(math.sin(t*12))*lau,t,**kk)
    if 41.3<t<41.8: q=(t-41.3)/.35; q<1 and cup(c,lerp(KP[0]-90,560,q),lerp(1560,1180,q)-220*math.sin(PI*q),lerp(.8,.5,q),3,q*6)
    if tt>.02: # curly tongue from the lift to his tummy
        wv=22*math.sin(t*30)*lau; a=(500,1385); b=(lerp(500,GP[0]+78,tt)+wv*.6,lerp(1400,1655,tt)+wv); P,L,R=tube(c,(a,(lerp(500,480,tt),lerp(1390,1560,tt)),(lerp(500,430,tt),lerp(1395,1720,tt)),b),lambda u:58-26*u,'#f0506e',8); c.new_path(); [c.line_to(*p) for p in P[2:-2]]; rgb(c,'#c9304f'); c.set_line_width(9); c.stroke()
    c.restore()
    party and conf(c,t); c.restore()
    say(c,'grrumble',300,1755,110,t,38.4,39.1,'#ffb14a',-.05); say(c,'OOPS!',540,330,180,t,38.55,39.25,'#7dffd4',.04); say(c,'ZOOM!',540,330,190,t,39.17,39.95,'#ffffff',-.05); ding(c,t,DN+.1,540,330); say(c,'HOORAY!',540,330,190,t,40.9,42.25,'#ffd23f',-.04)
    if t<ZI+.15: say(c,'HEE HEE HEE!',540,330,150,t,TK_+.15,ZI+.35,'#ffd23f',.04)
    if t>ZI:
        q=ss((t-ZI)/.5); r=lerp(1700,500,q); b=10*math.sin(t*26)*(t>43.9)*max(0,1-(t-43.9)/.8); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path(); c.arc(540,1180+b,r,0,2*PI); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#5a2a6e'); c.fill(); c.restore()
        if t>43.6: text(c,'LADDOO GANG',540,500,126,'#ffd23f',sc=back((t-43.6)/.25))
ep1.BREAKS=[0,5.0,10.6,17.0,22.6,28.2,33.0,38.2,45.0]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7,s8]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

import ep1
from ep1 import *
def balloon(c,x,y,hand,s=1,rot=0,t=0,pop=False):
    # string from knot to hand
    kx,ky=x-math.sin(rot)*118*s,y+math.cos(rot)*118*s
    if hand:
        w=22*math.sin(t*3); c.new_path(); c.move_to(kx,ky); c.curve_to(kx+w,lerp(ky,hand[1],.35),hand[0]-w,lerp(ky,hand[1],.7),*hand); rgb(c,'#ffffff'); c.set_line_width(11); c.stroke_preserve(); rgb(c,OUT); c.set_line_width(5); c.stroke()
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.new_path(); c.move_to(-16,122); c.line_to(0,96); c.line_to(16,122); c.close_path(); fs(c,'#d92f45',6)
    c.new_path(); c.move_to(0,106); c.curve_to(-70,80,-94,20,-90,-20); c.curve_to(-84,-130,84,-130,90,-20); c.curve_to(94,20,70,80,0,106); c.close_path(); fs(c,'#ff4458',7)
    el(c,-38,-52,17,28,.5); rgb(c,'#ffffff',.8); c.fill(); star(c,14,0,34,'#ffd23f',.1,5,.5); c.restore()
def cloud(c,x,y,s=1):
    for d in(1,0):
        for a,b,r in((-90,10,50),(-35,-25,68),(40,-18,60),(98,14,44),(0,20,60)): el(c,x+a*s,y+b*s,(r+7*d)*s,(r*.82+7*d)*s); rgb(c,'#9ec9e8' if d else '#ffffff'); c.fill()
CL_=[(140,520,.9),(860,330,1.1),(300,60,1.2),(900,-160,.9),(180,-420,1.1),(840,-700,1.3),(240,-1010,1.2),(900,-1260,1),(120,-1480,1.1),(620,-1750,1.3),(980,-1950,1),(200,-2100,1)]
def bush(c,x,y,s=1,f='#3f9f4d',g='#5cbb62'):
    P=((-150,0,80),(-80,-60,92),(20,-85,100),(110,-45,88),(165,5,70),(-65,22,64),(10,22,66),(85,22,64))
    for a,b,r in P: el(c,x+a*s,y+b*s,(r+7)*s,(r+7)*s); rgb(c,OUT); c.fill()
    for a,b,r in P: el(c,x+a*s,y+b*s,r*s,r*s); rgb(c,f); c.fill()
    for a,b,r in P[1:4]: el(c,x+(a-14)*s,y+(b-18)*s,r*.6*s,r*.5*s); rgb(c,g); c.fill()
def flower(c,x,y,f,t):
    c.move_to(x,y); c.line_to(x,y-44); rgb(c,'#2f8240'); c.set_line_width(8); c.stroke(); q=4*math.sin(t*2+x)
    for i in range(5): a=i*1.257; el(c,x+q+15*math.cos(a),y-50+15*math.sin(a),12,12); fs(c,f,4)
    el(c,x+q,y-50,9,9); fs(c,'#ffd23f',3)
def park(c,t,wide=0,bushx=640):
    L,WD=-400-wide,1900+2*wide
    g=cairo.LinearGradient(0,-2400,0,1250); g.add_color_stop_rgb(0,*hx('#3f8fe0')); g.add_color_stop_rgb(.55,*hx('#6cc4f7')); g.add_color_stop_rgb(1,*hx('#d6f4ff')); c.rectangle(L,-2700,WD,3960); c.set_source(g); c.fill()
    for r,a in((150,.25),(115,.4)): el(c,200,250,r,r); rgb(c,'#fff2a0',a); c.fill()
    el(c,200,250,84,84); fs(c,'#ffdf4d',7)
    for i,(x,y,s) in enumerate(CL_): cloud(c,x+26*math.sin(t*.35+i),y,s)
    for x,y,rx,ry,f in((60,1260,420,250,'#9bd98a'),(980,1270,480,310,'#8ccf80'),(520,1290,420,170,'#a9e096')): el(c,x,y,rx,ry); fs(c,f,6)
    c.rectangle(L,1245,WD,1700); rgb(c,'#7ccb5e'); c.fill(); c.move_to(L,1245); c.line_to(L+WD,1245); rgb(c,OUT); c.set_line_width(6); c.stroke()
    # tree
    limb(c,985,1290,975,1000,64,'#9a5a30'); 
    T=((900,930,100),(1000,860,130),(1090,940,110),(990,980,110))
    for a,b,r in T: el(c,a,b,r+7,r+7); rgb(c,OUT); c.fill()
    for a,b,r in T: el(c,a,b,r,r); rgb(c,'#46a854'); c.fill()
    el(c,970,840,70,50); rgb(c,'#66c46b'); c.fill()
    for a,b in((900,960),(1000,930),(960,860),(1050,870)): el(c,a,b,15,17); fs(c,'#ffb02e',4)
    bush(c,60,1290,.8); 
    if bushx is not None: bush(c,bushx,1270,.72,'#4bab57','#6cc870')
    c.new_path(); el(c,540,1600,560,130); fs(c,'#e9c88b',7); el(c,540,1596,525,112); rgb(c,'#f3d9a2'); c.fill()
    R=random.Random(2)
    for i in range(34):
        x,y=R.uniform(-100,1180),R.uniform(1290,2060)
        if ((x-540)/600)**2+((y-1600)/165)**2>1: c.move_to(x-12,y-16); c.line_to(x,y); c.line_to(x+12,y-18); rgb(c,'#4f9f44'); c.set_line_width(6); c.stroke()
    for x,y,f in((90,1420,'#ff7aa8'),(980,1430,'#ffffff'),(150,1800,'#ffffff'),(330,1850,'#ff7aa8'),(760,1830,'#b58bff'),(960,1790,'#ff7aa8')): flower(c,x,y,f,t)
def bird(c,x,y,t,s=1,face=1):
    c.save(); c.translate(x,y); c.scale(s*face,s); fl=math.sin(t*26)
    el(c,0,0,44,38); fs(c,'#ffd93b',6); c.new_path(); c.move_to(40,-6); c.line_to(72,4); c.line_to(38,14); c.close_path(); fs(c,'#ff8a2b',5)
    c.new_path(); c.move_to(-10,0); c.curve_to(-30,-50*fl-10,-70,-60*fl,-60,0); c.curve_to(-50,14,-25,14,-10,0); c.close_path(); fs(c,'#ffb92e',6)
    el(c,16,-12,8,10); rgb(c,OUT); c.fill(); el(c,18,-15,3,3); rgb(c,'#ffffff'); c.fill(); c.restore()
def tears(c,x,y,t,s=1):
    for sx in(-1,1):
        for k in range(7):
            u=(t*1.9+k/7)%1; el(c,x+sx*(34+u*120)*s,y+(-90*math.sin(math.pi*u*.8)+u*u*190)*s,13*s*(1-.4*u),18*s*(1-.4*u)); fs(c,'#6fd0ff',4)
def leaf(c,x,y,r,s=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.new_path(); c.move_to(-26,0); c.curve_to(-8,-24,12,-20,28,0); c.curve_to(12,18,-8,18,-26,0); fs(c,'#5cbb62',5); c.move_to(-20,0); c.line_to(16,0); rgb(c,'#2f8240'); c.set_line_width(4); c.stroke(); c.restore()
G0,GY,GS=280,1560,.8; C0,CY,CS=790,1580,1.05
def tw(x,y,wx,wy): return ((wx-x)/GS,(wy-y)/GS)
def bulb(c,x,y,k):
    star(c,x,y+10,95*k,'#fff3a0',k*3,10,.7); el(c,x,y,34*k,38*k); fs(c,'#ffe14a',6); rr(c,x-16,y+35,32,20,5); fs(c,'#9aa7b5',5)
def s1(c,t): # 0-5.2
    z=kf(t,(0,2.0),(1.45,1.9),(2.1,1.08)); cx=kf(t,(0,700),(1.45,700),(2.1,540)); cy=kf(t,(0,1130),(1.45,1130),(2.1,1130))
    c.save(); cam(c,cx,cy,z); park(c,t); hop=abs(math.sin(t*6))*34 if t<3 else 0
    hand=(C0-62*CS,CY-hop-190*CS); bx=700+14*math.sin(t*2.2); by=1040-hop*.6+8*math.sin(t*3)
    balloon(c,bx,by,hand,t=t,rot=.06*math.sin(t*2.2))
    g=back((t-1.7)/.45); gx=lerp(-280,G0,g)
    pl=t>3.0
    golu(c,gx,GY-(abs(math.sin(t*8))*24 if t<3 else 0),GS,t,look=(.85,-.45) if not pl else((.95,.1) if t<4.6 else (.9,-.3)),ek='heart' if 2.1<t<2.9 else '',mk='grin' if not pl or t>4.4 else 'wob',brow=(0,-10) if not pl else(-.45,-10),pup=.52 if not pl else .72,ear=.4*math.sin(t*8) if not pl else -.25)
    if pl and t<4.5: sparkles(c,gx,1190,190,t,6,24)
    nod=.10*math.sin(t*14) if 4.3<t<4.9 else 0
    chiku(c,C0,CY-hop,CS,t,look=(-.6,-.7) if not pl else(-.9,-.05),mk='grin' if not pl or t>4.2 else 'flat',ek='happy' if 4.3<t<4.9 else '',rot=nod,hl=(-62,-190),brow=(0,-6) if not 3.2<t<4.2 else(.25,2))
    c.restore()
    if t<1.75: k=back(t/.25+.35)*(1-ss((t-1.45)/.25)); text(c,'THE RUNAWAY',540,400,124,'#ffffff',rot=-.04,sc=k); text(c,'BALLOON!',540,550,178,'#ffd23f',rot=-.04,sc=k)
    if 3.1<t<4.3: text(c,'PLEEEASE?',330,640,96,'#ffffff',rot=-.06,sc=back((t-3.1)/.2)*(1-ss((t-4.1)/.2)))
def s2(c,t): # 5.2-12
    up=max(0,t-8.2); cy=kf(t,(8.2,1130),(9.6,880),(10.2,1130)); z=kf(t,(9.8,1.08),(10.4,1.25),(12,1.3)); cx=kf(t,(9.8,540),(10.4,600),(12,600))
    c.save(); cam(c,cx,cy+(z-1.08)*220,z); park(c,t)
    u=ss((t-5.2)/.7); tip=(lerp(440,455,u),1255)
    if t<8.2:
        joy=t>6.2; hop=abs(math.sin(t*7))*46 if joy else 0; fl=ss((t-7.7)/.4)
        wt_=(lerp(tip[0],420,fl),lerp(tip[1]-hop,985,fl)); hand=(lerp(C0-62*CS,wt_[0],u),lerp(CY-190*CS,wt_[1],u))
        balloon(c,lerp(700,wt_[0]+30,u)+14*math.sin(t*2.2),lerp(1040,wt_[1]-225,u),hand,t=t,rot=.06*math.sin(t*3))
        golu(c,G0,GY-hop,GS,t,look=(.7,-.6),ek='' if not joy else('heart' if t<7.4 else 'happy'),mk='grin',brow=(0,-12),ear=.7*math.sin(t*14) if joy else 0,trunk=((40,-300),(150,-330+(-160*fl)),tw(G0,GY-hop,*wt_)))
        chiku(c,C0,CY-hop*.4,CS,t,look=(-.8,-.4),mk='grin',hl=(lerp(-62,-60,u),lerp(-190,-80,u)))
    else:
        by=760-up*up*150-up*120; balloon(c,450+40*math.sin(up*2)+up*40,by,(450+up*40+15*math.sin(up*5),by+300),t=t,rot=.1*math.sin(up*3))
        cry=t>10.0
        lk=(kf(t,(8.2,.4),(9.6,.35)),-1) if not cry else(.95,.1)
        golu(c,G0,GY,GS,t,look=lk,mk='open' if not cry else 'teeth',mo=.9,brow=(-.35,-14),pup=.4,ear=-.2,trunk=((40,-300),(150,-490),tw(G0,GY,420,985+ss(up/1.5)*120)) if not cry else None)
        if not cry: chiku(c,C0,CY,CS,t,look=(-.6,-1),mk='open',mo=.9,pup=.36,brow=(-.3,-12),hl=(-90,-200),hr=(90,-200))
        else:
            chiku(c,C0,CY,CS,t,sq=.04*math.sin(t*22),ek='squeeze',mk='open',mo=1.35,brow=(-.4,-6),hl=(-70,-150),hr=(70,-150)); tears(c,C0,CY-250*CS,t,1.15)
    c.restore()
    if 8.3<t<9.7: text(c,'OOPS!',715,900,170,'#ff6b4a',rot=.07,sc=back((t-8.3)/.18)*(1-ss((t-9.5)/.2)))
    if t>10.15: text(c,'WAAAAH!',560,470,165,'#7fe3ff',rot=-.05+.02*math.sin(t*40),sc=back((t-10.15)/.2))
def s3(c,t): # 12-20
    thud=max(0,1-(t-13.75)*2.2) if t>13.75 else 0
    tower=14.9<=t<17.1
    z=kf(t,(12,1.1),(14.7,1.1),(15.2,.98),(17.0,.98),(17.5,1.12),(18.2,1.12),(20,1.0)); cy=kf(t,(12,1130),(14.7,1130),(15.2,900),(17.0,900),(17.5,1130),(20,1060)); cx=kf(t,(14.7,540),(15.2,470),(17.0,470),(17.5,500),(20,500))
    c.save(); cam(c,cx,cy,z,thud*26,t); park(c,t)
    if tower or 14.6<t<17.4: balloon(c,560+16*math.sin(t*2),310+10*math.sin(t*3),(540+14*math.sin(t*2.5),600+8*math.sin(t*3)),t=t,rot=.06*math.sin(t*2))
    cx0,cyy,ck=C0,CY,dict(look=(-.9,0),mk='flat',brow=(-.3,-8))
    if t<13.2: # crouch
        q=ss((t-12.3)/.7); golu(c,340,GY,GS,t,sq=.3*q+.02*math.sin(t*40)*q,look=(.2,-1),mk='teeth',brow=(.4,8),ear=-.4*q)
    elif t<13.75: u=(t-13.2)/.55; golu(c,340,GY-58*math.sin(math.pi*u),GS,t,sq=-.14*math.sin(math.pi*u),look=(.2,-1),mk='open',mo=1,brow=(0,-14),ear=.9*math.sin(math.pi*u),trunk=((40,-300),(100,-560),(110,-640)))
    elif t<14.9:
        u=t-13.75; golu(c,340,GY,GS,t,sq=.38*math.exp(-u*5)*math.cos(u*16),look=(.9,-.4),mk='wob',brow=(-.35,-8))
        for i in range(8): sd=1 if i%2 else -1; q=cl(u/.6); el(c,340+sd*(150+q*(90+i*22)),1550-q*20*(i%3),34*(1-q)+1,26*(1-q)+1); rgb(c,'#fff4dc',.9); c.fill()
        cyy=CY-330*math.sin(math.pi*cl(u/.85)); ck=dict(look=(0,.6),mk='open',mo=.9,pup=.34,brow=(-.2,-14),hl=(-95,-200),hr=(95,-200),legs=((-50,8),(50,8)),shadow=False) if u<.85 else dict(look=(-.9,-.1),mk='flat',lid=.4,brow=(.3,4))
    if t<14.9: chiku(c,cx0,cyy,CS,t,**ck)
    elif tower:
        u=ss((t-14.9)/.5); wob=.05*math.sin(t*9)*u; fall=ss((t-16.75)/.35); gx=430; tipw=(520+20*math.sin(t*9),1000)
        golu(c,gx,GY,GS,t,sq=-.05,look=(.4,-1),mk='teeth',brow=(-.3,-6),trunk=((50,-330),(110,-430),tw(gx,GY,*tipw)),wt=1.05)
        rch=abs(math.sin(t*7))*26; chiku(c,lerp(C0,tipw[0],u)+fall*230,lerp(CY,965-rch,u)-160*math.sin(math.pi*u)*(u<1)+fall*fall*600,CS,t,sq=-.10-.004*rch,rot=wob+fall*2.2,look=(.1,-1),mk='teeth' if fall==0 else 'open',brow=(-.35,-8),hl=(-20,-350) if fall==0 else(-95,-200),hr=(36,-368) if fall==0 else(95,-200),shadow=False)
    else:
        idea=17.35<t<18.1; inh=t>=18.1; q=cl((t-18.2)/1.6); st=q*4; puff=(min(int(st),3)+back((st-int(st))/.6))/4*1.7 if inh and q<1 else(1.7 if q>=1 else 0); puff=max(0,puff) if q>0 else 0
        gx=400
        golu(c,gx,GY,GS,t,tum=puff,look=(.3,-.9) if not inh else(.8,-.2),mk='grin' if idea else('flat' if inh else 'wob'),brow=(0,-18) if idea else((.3,6) if inh else(-.3,-6)),ear=.3*math.sin(t*20)*(inh and q<1),trunk=((60,-300),(170,-520),(250,-600)) if inh else None,wt=1+.15*(inh and q<1))
        if inh and q<1:
            R=random.Random(5); tx,ty=gx+250*GS,GY-620*GS
            for i in range(20):
                a=R.uniform(-2.4,-.1); d=1-((t*2+R.random())%1); r=50+d*330; c.move_to(tx+r*math.cos(a),ty+r*math.sin(a)); c.line_to(tx+(r+60*d+15)*math.cos(a),ty+(r+60*d+15)*math.sin(a)); rgb(c,'#ffffff',.9); c.set_line_width(9); c.stroke()
        if idea: bulb(c,gx,960,back((t-17.35)/.25))
        chiku(c,C0+30,CY,CS,t,look=(-.95,-.3),mk='open' if inh else 'flat',mo=.4+.5*q,pup=.55-.2*q,brow=(0,-14*q-2),ek='')
    c.restore()
    if 13.78<t<14.7: text(c,'THUD!',400,560,190,'#ffd23f',rot=-.06,sc=back((t-13.78)/.15)*(1-ss((t-14.5)/.2)))
    if 18.3<t<19.95: text(c,'FWOOOP!',540,430,160,'#7fe3ff',rot=.05,sc=back((t-18.3)/.2)*(1-ss((t-19.75)/.2)))
def duo(c,x,y,rot,t,tum=1.7,s=1,g={},k={},held=False):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(0,170)
    if held: balloon(c,235,-900+8*math.sin(t*3),(215,-560),t=t,rot=.12*math.sin(t*2.4))
    chiku(c,0,345,CS,t,shadow=False,hl=(-56,-328),hr=(56,-328),legs=((-30+12*math.sin(t*6),6),(30+12*math.sin(t*6),2)),**k)
    golu(c,0,0,GS,t,tum=tum,shadow=False,**{**dict(trunk=((60,-300),(190,-480),(268,-705))),**g}); c.restore()
def s4(c,t): # 20-28.3
    y=kf(t,(20,1390),(20.6,1370),(24.0,-620),(28.3,-680))+14*math.sin(t*2.4); x=kf(t,(20,400),(22,500),(24,440)); cy=kf(t,(20,1060),(20.6,1060),(24,-650),(28.3,-710)); z=kf(t,(20,1.0),(26.4,1.0),(27,1.05))
    c.save(); cam(c,kf(t,(20,500),(22,540)),cy,z); park(c,t)
    grab=t>24.2; hb=t<24.2
    if hb: balloon(c,700+18*math.sin(t*1.8),-1010+12*math.sin(t*2),(676+12*math.sin(t*2.2),-700),t=t)
    tick=26.7<t<28.3; gg=dict(look=(.5,-1) if t<24.2 else((.6,-.8) if t<25.9 else((.95,.0) if t<26.7 else(.3,.9))),mk='flat' if t<24.2 else('grin' if t<26 else 'wob'),brow=(0,-10),lid=0)
    tx=ss((t-23.5)/.7); 
    if tick: gg.update(ek='squeeze',mk='grin' if t<27.9 else 'teeth',brow=(-.2,-6),ear=.4*math.sin(t*30))
    if t>=23.4: gg['trunk']=((60,-300),(190,-480),(lerp(200,268,tx),lerp(-560,-705,tx)))
    else: gg['trunk']=((60,-300),(170,-440),(200,-560))
    lift=cl((t-20.4)/.5)
    kk=dict(look=(0,-1) if t<21.5 else((.1,.9) if t<23 else(.5,-1)),mk='open' if t<23 else 'grin',mo=.8,pup=.36 if t<23 else .55,brow=(-.25,-12),rot=.07*math.sin(t*3))
    if lift<1: # chiku runs in and grabs
        golu(c,x,y+170,GS,t,tum=1.7,shadow=False,**gg); chiku(c,lerp(820,x,lift),lerp(CY,y+515,lift)-120*math.sin(math.pi*lift),CS,t,look=(-.6,-1),mk='open',mo=.7,hl=(-56,-328*lift-80*(1-lift)),hr=(56,-328*lift-80*(1-lift)),shadow=lift==0)
    else: duo(c,x,y,.06*math.sin(t*1.7)+(.05*math.sin(t*34) if tick else 0),t,1.7,g=gg,k=kk,held=grab)
    if t>25.8:
        u=ss((t-25.8)/.8); bx=lerp(-200,x-235,u); byy=lerp(-900,y-30,u); p=12*abs(math.sin(t*22)) if tick else 0; bird(c,bx+p,byy,t if u<1 else (t if tick else 0),1.05)
    c.restore()
    if 24.4<t<25.8: text(c,'GOT IT!',540,1610,175,'#ffd23f',rot=-.05,sc=back((t-24.4)/.18)*(1-ss((t-25.6)/.2)))
    if 26.9<t<28.2: text(c,'HEE HEE HEE!',540,1640,125,'#ffffff',rot=.04+.02*math.sin(t*30),sc=back((t-26.9)/.2)*(1-ss((t-28.0)/.2)))
def path(u): # u 0..1 -> screen-space sky loops
    a=u*2*math.pi*2.2; return 540+330*math.sin(a*1.0+.0)*(.3+.7*u if u<1 else 1)-100*(1-u),-600+420*math.sin(a*1.5)
def s5(c,t): # 28.3-32
    if t<31.1:
        u=(t-28.3)/2.8; c.save(); cam(c,540,-600,1.0,7,t); park(c,t); x,y=path(u); x2,y2=path(u+.004)
        for i in range(16):
            v=u-i*.012-.02
            if v>0: q=path(v); el(c,q[0],q[1],52-i*2.6,42-i*2.2); rgb(c,'#ffffff',.9-.05*i); c.fill()
        duo(c,x,y,math.atan2(y2-y,x2-x)+1.2,t,1.7-1.2*u,.62,g=dict(ek='',look=(math.sin(t*20),math.cos(t*20)),mk='open',mo=1.1,pup=.34,brow=(-.3,-14),ear=.8*math.sin(t*36)),k=dict(ek='squeeze',mk='open',mo=1.2),held=True)
        c.restore(); text(c,'PFFFFFFT!',540,1500,165,'#7fe3ff',rot=-.05+.03*math.sin(t*36),sc=back((t-28.35)/.18)*(1-ss((t-30.8)/.25)))
    else:
        u=(t-31.1)/.75; hit=max(0,t-31.85); c.save(); cam(c,540,1100,1.05,30*max(0,1-hit*3) if hit>0 else 0,t); park(c,t,bushx=None)
        if hit==0: 
            for k in(-90,0,90): c.move_to(540+k,lerp(200,1200,u)-330); c.line_to(540+k,lerp(200,1200,u)-620)
            rgb(c,'#ffffff',.85); c.set_line_width(11); c.stroke(); duo(c,540,lerp(100,1330,u*u),2.9,t,.3,.8,g=dict(ek='squeeze',mk='open'),k=dict(ek='squeeze',mk='open'),held=False)
        balloon(c,760,lerp(-300,560,cl(u)) if hit==0 else 560+hit*160,None,t=t)
        bush(c,540,1500+ (0 if hit==0 else -14*math.sin(hit*40)*max(0,1-hit*2.2)),1.75)
        if hit>0:
            R=random.Random(8)
            for i in range(22): a=R.uniform(-3,-.14); q=hit*1.4; leaf(c,540+math.cos(a)*760*q,1330+math.sin(a)*820*q+q*q*760,a*3+t*8,1.3)
        c.restore()
        if hit>0: text(c,'FLOMP!',540,900,200,'#ffd23f',rot=-.05,sc=back(hit/.15))
def s6(c,t): # 32.3-41
    popt=35.3; aft=t-popt; z=kf(t,(32.3,1.05),(34.4,1.12),(35.2,1.3),(36.4,1.3),(37.0,1.05)); cy=kf(t,(32.3,1100),(34.4,1140),(35.2,1230),(36.4,1230),(37.0,1130),(38.0,1130),(38.8,980)); cx=kf(t,(34.4,540),(35.2,575),(36.4,575),(37.0,540))
    c.save(); cam(c,cx,cy,z,max(0,1-aft*4)*18 if aft>0 else 0,t); park(c,t)
    gx=300; bcx=780
    up=back((t-32.3)/.4)
    if t<popt:
        hop=abs(math.sin(t*7))*40 if 32.9<t<34.4 else 0; hug=ss((t-34.5)/.6)
        bx,by=lerp(690,735,hug),lerp(1020,1290,hug)-hop
        by=lerp(720,by,ss((t-32.3)/.5))
        balloon(c,bx,by,(bcx-62*CS,CY-hop-lerp(190,150,hug)*CS),t=t,rot=.05*math.sin(t*3)*(1-hug)) if hug<.05 else None
        golu(c,gx,GY-hop,GS*1,t,sq=.25*(1-up),look=(.9,-.1),ek='happy' if t<34.4 else '',mk='grin',brow=(0,-10),ear=.6*math.sin(t*14) if hop else 0); leaf(c,gx+10,GY-hop-610*GS,-.3,1.7)
        chiku(c,bcx,CY-hop,CS,t,sq=.25*(1-up),look=(-.6,-.3),ek='happy' if hug<.6 else 'heart',mk='grin',hl=(-62,-190) if hug<.05 else(-70,-150),hr=(60,-80) if hug<.05 else(40,-170),rot=-.1*hug); leaf(c,bcx-30,CY-hop-312*CS,.4,1.3)
        if hug>=.05: balloon(c,bx-10,by,None,.95*(1+.04*math.sin(t*9)),-.1)
    elif t<37.9:
        q=aft
        inh=cl((t-36.95)/.85); tum=1.7*(min(2,int(inh*3))+back((inh*3-int(inh*3))/.6))/3 if 0<inh<1 else(1.7 if inh>=1 else 0)
        golu(c,gx,GY,GS,t,tum=max(0,tum),look=(.95,-.1),mk='open' if q<1.1 else('grin' if inh==0 else 'flat'),mo=.5,pup=.36 if q<1.0 else .52,brow=(-.2,-12) if q<1.1 else(0,-14),trunk=((60,-300),(170,-520),(250,-600)) if inh>0 else None,wt=1+.15*(0<inh<1)); leaf(c,gx+10,GY-610*GS,-.3,1.7)
        bl=.0 if not(.5<q<.6 or .8<q<.9) else 1
        chiku(c,bcx,CY,CS,t,look=(0,.35) if q<1.0 else(-.95,-.1),lid=bl,pup=.3 if q<1.0 else .55,mk='flat' if q<.95 else('wob' if q<1.7 else 'open'),mo=.6,brow=(-.4,-8),hl=(-70,-150),hr=(40,-170)); leaf(c,bcx-30,CY-312*CS,.4,1.3)
        if q<.22: star(c,725,1290,360*back(q/.1)*(1-ss((q-.12)/.1)),'#ffffff',.2,9,.5); star(c,725,1290,250*back(q/.1)*(1-ss((q-.12)/.1)),'#ff4458',.2,9,.5)
        if q<1.2:
            R=random.Random(6)
            for i in range(10): a=R.uniform(-3,0); w=cl(q/1.0); x,y=725+math.cos(a)*330*(1-(1-w)**3),1290+math.sin(a)*250*(1-(1-w)**3)+w*w*330; el(c,x,y,18,11,a*3+q*5); fs(c,'#ff4458',4)
    else:
        u=t-37.9; r=ss(u/.9); gy=lerp(GY,1130,r)+16*math.sin(u*3)*r; gxx=lerp(gx,440,r); hop=abs(math.sin(u*8))*60
        hand=(bcx-62*CS,CY-hop-190*CS); c.new_path(); c.move_to(hand[0],hand[1]); c.curve_to(hand[0]-30,hand[1]-60,gxx+40,gy+150,gxx+10,gy-30); rgb(c,'#ffffff'); c.set_line_width(12); c.stroke_preserve(); rgb(c,OUT); c.set_line_width(6); c.stroke()
        golu(c,gxx,gy,GS,t,tum=1.7,shadow=False,look=(.8,.8),ek='happy' if u>.9 else '',mk='grin',brow=(0,-12),ear=.7*math.sin(t*16),trunk=((60,-300),(170,-430),(215+14*math.sin(t*9),-560)),slip=False); leaf(c,gxx+10,gy-610*GS,-.3,1.7)
        chiku(c,bcx,CY-hop,CS,t,look=(-.7,-.9),ek='heart' if u>.7 else '',mk='grin',hl=(-62,-190),hr=(90,-190),brow=(0,-8)); leaf(c,bcx-30,CY-hop-312*CS,.4,1.3)
        for i in range(4): v=(u*.7+i/4)%1; u>.7 and heart(c,630+60*math.sin(i*2+v*5),1100-v*420,30*math.sin(math.pi*v)+1)
    c.restore()
    if 0<aft<.75: text(c,'POP!',560,560,230,'#ff6b4a',rot=.06,sc=back(aft/.12)*(1-ss((aft-.55)/.2)))
    if t>39.6:
        q=ss((t-39.6)/.6); bx=540; by=lerp(1000,820,q); c.save(); c.translate(0,0); r=lerp(1700,525,q); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc(bx-10,lerp(1000,1010,q),r,0,2*math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>39.95: text(c,'GOLU & CHIKU',540,1680,122,'#ffd23f',rot=-.03,sc=back((t-39.95)/.25))
ep1.BREAKS=[0,5.2,12,20,28.3,32.3,41.2]; ep1.SC=[s1,s2,s3,s4,s5,s6]
def frame(t,scale=1):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,int(W*scale),int(H*scale)); c=cairo.Context(s); c.scale(scale,scale); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    i=max(k for k in range(6) if t>=ep1.BREAKS[k]-1e-6); ep1.SC[i](c,t); return s
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3].split(',')]; col=int(sys.argv[4]); sc=float(sys.argv[5]); w,h=int(W*sc),int(H*sc); S=cairo.ImageSurface(cairo.FORMAT_RGB24,col*w,-(-len(ts)//col)*h); c=cairo.Context(S)
        for i,t in enumerate(ts):
            c.set_source_surface(frame(t,sc),i%col*w,i//col*h); c.paint(); c.set_source_rgb(0,0,0); c.set_font_size(18); c.rectangle(i%col*w,i//col*h,54,22); c.fill(); c.set_source_rgb(1,1,1); c.move_to(i%col*w+4,i//col*h+17); c.show_text(str(t))
        S.write_to_png(sys.argv[2])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-g','60','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b): s=frame(n/FPS); s.flush(); p.stdin.write(s.get_data())
        p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o)

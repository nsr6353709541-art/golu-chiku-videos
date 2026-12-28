import inspect, ep1, ep2, ep3, ep4, ep5
from ep5 import *
G0_=ep4.G; K0_=ep4.K; _N=ep4._ns
def skin(u):
    "0 = normal blue, 1 = chilli red"
    for k,b,r in(('GB','#93a9e8','#ff6a4d'),('GD','#7a8fd4','#d8402f'),('GL','#c9d6ff','#ffc2a6')): _N[k]=mix(b,r,u) if u>0 else b
def beanie(c,x,y,hw,h,f,f2):
    c.save(); c.translate(x,y); c.new_path(); c.move_to(-hw,0); c.curve_to(-hw*.98,-h*1.3,hw*.98,-h*1.3,hw,0); c.close_path(); fs(c,f,7)
    for k in(-.5,0,.5): c.new_path(); c.move_to(k*hw*1.15,-h*.2); c.line_to(k*hw*.7,-h*.84+abs(k)*h*.22); rgb(c,f2); c.set_line_width(hw*.11); c.stroke()
    rr(c,-hw*1.08,-h*.22,hw*2.16,h*.36,h*.17); fs(c,f2,6); el(c,0,-h*1.08,h*.27,h*.27); fs(c,'#ffffff',6); c.restore()
def G(c,x,y,t,hat=1,rot=0,**k):
    G0_(c,x,y,t,rot=rot,**k)
    if hat: c.save(); c.translate(x,y); c.rotate(rot); s=k.get('sq',0); c.scale(GS*(1+s*.5),GS*(1-s)); c.translate(0,k.get('hd',0)); c.rotate(k.get('hrot',0)); beanie(c,0,-532,138,108,'#e8476a','#ffd23f'); c.restore()
def K(c,x,y,t,s=CS,hat=1,rot=0,**k):
    K0_(c,x,y,t,s,rot=rot,**k)
    if hat: q=k.get('sq',0); c.save(); c.translate(x,y-120*s); c.rotate(rot); c.translate(0,120*s); c.scale(s*(1+q*.5),s*(1-q)); beanie(c,0,-282,66,56,'#4a9be8','#ffffff'); c.restore()
def carrot(c,x,y,s=1,rot=0,chilli=0):
    "root end at x,y; tip points along +x"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if chilli:
        limb(c,-6,0,-30,-12,8,'#3f9f4d',0,5); c.new_path(); c.move_to(0,-20); c.curve_to(50,-26,90,-8,112,28); c.curve_to(70,26,30,30,0,20); c.curve_to(-10,10,-10,-10,0,-20); c.close_path(); fs(c,'#ec2f3a',6); c.new_path(); c.move_to(16,-9); c.curve_to(40,-13,60,-6,72,2); rgb(c,'#ff9a94'); c.set_line_width(6); c.stroke()
    else:
        for a in(-.5,0,.5): limb(c,-4,0,-34*math.cos(a),-34*math.sin(a),8,'#5cbb62',0,4)
        c.new_path(); c.move_to(0,-24); c.curve_to(30,-26,80,-12,112,0); c.curve_to(80,12,30,26,0,24); c.curve_to(-14,12,-14,-12,0,-24); c.close_path(); fs(c,'#ff8a2b',6)
        for q,w in((26,10),(54,7)): c.move_to(q,-w-4); c.line_to(q+3,w-6)
        rgb(c,'#d9641a'); c.set_line_width(5); c.stroke()
    c.restore()
def pail(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(-62,0); c.line_to(-46,-92); c.line_to(46,-92); c.line_to(62,0); c.close_path(); fs(c,'#8f6cd6',7); rr(c,-70,-14,140,24,11); fs(c,'#b49bf0',6); star(c,0,-50,24,'#ffd23f',.1,5,.5); c.restore()
def snowman(c,x,y,s=1,t=0,nose=None,melt=0,m='smile',blink=0,hop=0):
    "melt 0..1; nose None/'carrot'/'chilli'. nose at (x, y-262*s)"
    if melt>0: el(c,x,y,(150+150*melt)*s,(20+22*melt)*s); fs(c,'#8fd0f5',6); el(c,x-50*s,y-6*s,60*s*melt+1,7*s); rgb(c,'#ffffff',.8); c.fill()
    else: el(c,x,y+2,140*s,20*s); rgb(c,'#5b6fa8',.28); c.fill()
    k=1-melt
    if k<.04: return
    c.save(); c.translate(x,y-hop); c.scale(s*(1+.55*melt),s*max(.05,k)); W_='#ffffff'
    for q in(-1,1):
        c.save(); c.translate(q*104,-140); c.rotate(q*melt*1.1); limb(c,0,0,q*86,-46,9,'#9a5a30',0,5); limb(c,q*56,-30,q*66,-72,7,'#9a5a30',0,4); c.restore()
    el(c,0,-108,122,110); fs(c,W_,8); c.new_path(); c.arc(0,-108,98,.35,1.5); rgb(c,'#cfe2f5'); c.set_line_width(12); c.stroke()
    for b in(-128,-88,-48): el(c,0,b,10,10); fs(c,'#4a4058',0)
    el(c,0,-262,88,82); fs(c,W_,8); c.new_path(); c.arc(0,-262,68,.4,1.4); rgb(c,'#cfe2f5'); c.set_line_width(10); c.stroke()
    c.new_path(); c.move_to(-74,-204); c.curve_to(-30,-172,30,-172,74,-204); c.line_to(80,-180); c.curve_to(30,-146,-30,-146,-80,-180); c.close_path(); fs(c,'#1fa79a',6)
    c.new_path(); c.move_to(38,-174); c.line_to(66,-92); c.line_to(30,-88); c.line_to(10,-164); c.close_path(); fs(c,'#1fa79a',6)
    for q in(-1,1):
        if blink or m=='happy': c.new_path(); c.arc(q*32,-280,12,PI,2*PI); rgb(c,OUT); c.set_line_width(7); c.stroke()
        else: el(c,q*32,-284,12,14); rgb(c,OUT); c.fill(); el(c,q*32-4,-289,4,4); rgb(c,'#ffffff'); c.fill()
        el(c,q*56,-248,13,9); rgb(c,'#ff9db4'); c.fill()
        if m=='sad': c.move_to(q*20,-314); c.line_to(q*46,-302); rgb(c,OUT); c.set_line_width(6); c.stroke()
    if m=='sad': c.new_path(); c.arc(0,-208,18,PI+.4,2*PI-.4); rgb(c,OUT); c.set_line_width(6); c.stroke()
    elif m=='wow': el(c,0,-222,11,14); fs(c,'#8f2440',5)
    else: c.new_path(); c.arc(0,-240,28,.35,PI-.35); rgb(c,OUT); c.set_line_width(6); c.stroke()
    c.restore(); pail(c,x,y-hop-330*s*k-4,s,.1+.15*math.sin(melt*9)*(melt>0))
    if nose: carrot(c,x,y-hop-262*s*k,.8*s,.12,nose=='chilli')
def spine(c,x,y,s):
    c.rectangle(x-11*s,y-40*s,22*s,44*s); fs(c,'#9a5a30',5)
    for k in range(3):
        w=(92-22*k)*s; yy=y-(34+58*k)*s; c.new_path(); c.move_to(x-w,yy); c.line_to(x,yy-104*s); c.line_to(x+w,yy); c.close_path(); fs(c,['#2c8a7a','#35998a','#43a999'][k],6)
        a=.52; c.new_path(); c.move_to(x,yy-104*s); c.line_to(x+w*a,yy-104*s*(1-a))
        for j in range(4): q=a-(j+1)*a/2; q0=a-j*a/2; c.curve_to(x+w*(q0-.03),yy-104*s*(1-a)+16*s,x+w*(q+.03),yy-104*s*(1-a)+16*s,x+w*q,yy-104*s*(1-a)-3*s)
        c.close_path(); fs(c,'#ffffff',5)
def cabin(c,x,y,t,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(60,-400,52,110); fs(c,'#c8543f',7); rr(c,50,-418,72,30,13); fs(c,'#ffffff',6)
    c.rectangle(-150,-220,300,222); fs(c,'#c98a4a',7)
    for k in range(1,5): c.move_to(-146,-220+k*44); c.line_to(146,-220+k*44)
    rgb(c,'#9a5f2a'); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-196,-200); c.line_to(0,-372); c.line_to(196,-200); c.close_path(); fs(c,'#ffffff',7); c.new_path(); c.move_to(-128,-200); c.line_to(0,-306); c.line_to(128,-200); c.close_path(); fs(c,'#e2694f',6)
    rr(c,-118,-160,92,86,10); fs(c,'#ffe08a',6); c.move_to(-72,-158); c.line_to(-72,-76); c.move_to(-116,-117); c.line_to(-28,-117); rgb(c,OUT); c.set_line_width(5); c.stroke(); rr(c,22,-160,88,162,38); fs(c,'#2f7fd1',6); el(c,92,-76,7,7); fs(c,'#ffd23f',3); c.restore()
    for i in range(3): u=(t*.4+i/3)%1; puff(c,x+86*s+50*u,y-430*s,u,.55*s)
def sky(c,t,scr=0,x0=-1600,x1=2900):
    g=cairo.LinearGradient(0,-500,0,1250); g.add_color_stop_rgb(0,*hx('#5a8fe0')); g.add_color_stop_rgb(.6,*hx('#a9d3f7')); g.add_color_stop_rgb(1,*hx('#ffe9ef')); c.rectangle(x0,-2200,x1-x0,6000); c.set_source(g); c.fill()
    for r,a in((130,.3),(100,.5)): el(c,220,420,r,r); rgb(c,'#fff6c8',a); c.fill()
    el(c,220,420,72,72); fs(c,'#fff0a0',6)
    for i in range(7): cloud(c,(i*520-scr*.05)%3640-1300,300+(i*211%3)*150,.8+.15*(i%3))
    for sp,w,h,f in((.1,560,620,'#a3b4ea'),(.2,400,380,'#c0cdf5')):
        n=int((x1-x0)/w)+4; P=n*w
        for i in range(n):
            x=(i*w-scr*sp)%P+x0-w; hh=h*(.72+.28*((i*7)%5)/4); c.new_path(); c.move_to(x-w*.85,1262); c.line_to(x,1262-hh); c.line_to(x+w*.85,1262); c.close_path(); fs(c,f,6)
            q=.34; b=1262-hh*(1-q); c.new_path(); c.move_to(x,1262-hh); c.line_to(x+w*.85*q,b)
            for j,(u,dy) in enumerate(((.5,-34),(.1,16),(-.35,-30),(-1,0))): c.line_to(x+w*.85*q*u,b+dy)
            c.close_path(); fs(c,'#ffffff',5)
def ground(c,x0=-1600,x1=2900,y=1250):
    c.rectangle(x0,y,x1-x0,3500); rgb(c,'#dfeefb'); c.fill(); c.move_to(x0,y); c.line_to(x1,y); rgb(c,OUT); c.set_line_width(6); c.stroke()
def winter(c,t,cab=930):
    sky(c,t,3000); 
    for x,s in((-420,1.7),(-190,1.2),(40,1.6),(1280,1.5),(1480,1.9)): spine(c,x,1262,s)
    ground(c); 
    if cab: cabin(c,cab,1290,t,.95)
    for x,y,rx in((160,1400,260),(860,1470,300),(420,1830,420),(980,1800,240),(-300,1600,300),(1400,1650,300)): el(c,x,y,rx,rx*.13); rgb(c,'#ffffff',.9); c.fill()
    for x,y in((90,1500),(470,1370),(1010,1600),(240,1770),(760,1890)): star(c,x,y,17*abs(math.sin(t*2+x)),'#ffffff',0)
def flakes(c,t,n=46,x0=-300,x1=1380,v=1):
    R=random.Random(7)
    for i in range(n): a,p,r=R.uniform(x0,x1),R.random(),R.uniform(6,13); u=(p+t*v*R.uniform(.09,.16))%1; el(c,a+34*math.sin(t*1.3+i),-100+u*2150,r,r); rgb(c,'#ffffff',.95); c.fill()
def bits(c,x,y,q,s=1,n=26,seed=3):
    if not 0<q<1.3: return
    R=random.Random(seed)
    for i in range(n):
        a=R.uniform(-3.0,-.14); v=R.uniform(.5,1.2); r=R.uniform(16,44)*s*(1-q*.6); el(c,x+math.cos(a)*850*q*v*s,y+math.sin(a)*1150*q*v*s+1500*q*q*s,r,r); fs(c,'#ffffff',5)
SX,SY,SS=590,1640,1.15; NY=SY-262*SS; LX=250; PX=895
MOUTH=((30,-230),(120,-150),(-10,-300))
def TR(p,q,u): return tuple((lerp(a,b,u),lerp(d,e,u)) for (a,d),(b,e) in zip(p,q))
def tipw(tk,x,y): return x+tk[2][0]*GS,y+tk[2][1]*GS
REST=((0,-300),(20,-215),(96,-262))
def steal(t,a,g,e):
    "a reach start, g grab, e eat -> trunk, holding"
    R_=((40,-320),(170,-470),tr(LX,1560,GS,SX+70,NY-8))
    if t<g: return TR(REST,R_,ss((t-a)/(g-a))),False
    if t<e+.35: return TR(R_,MOUTH,ss((t-g)/(e-g))),True
    return TR(MOUTH,REST,ss((t-e-.35)/.25)),False
def basket(c,t):
    if t<7.0: carrot(c,755,1688,.8,1.3)
    if t<9.7: carrot(c,802,1686,.75,1.6,1)
    c.save(); c.translate(778,1800); c.new_path(); c.move_to(-80,-66); c.line_to(-60,0); c.line_to(60,0); c.line_to(80,-66); c.close_path(); fs(c,'#d99a4e',7); rr(c,-88,-78,176,22,11); fs(c,'#eab567',6); c.restore()
def s1(c,t): # 0-5
    z=kf(t,(0,1.75),(1.4,1.68),(2.0,1.04)); cx=kf(t,(0,SX),(1.4,SX),(2.0,555)); cy=kf(t,(0,1290),(1.4,1290),(2.0,1130)); c.save(); cam(c,cx,cy,z); winter(c,t)
    n=t>3.05 or t<1.5; gg=back((t-1.5)/.45); kk=back((t-1.65)/.45); pat=abs(math.sin(t*11))*(2<t<2.8)
    snowman(c,SX,SY,SS,t,'carrot' if n else None,m='smile' if n else 'wow',blink=.9<t<1.05 or 3.5<t<3.65); 
    if t<1.5: sparkles(c,SX,1330,240,t,8,34)
    joy=3.1<t<4.1; hop=abs(math.sin(t*9))*40*joy
    if t>1.45:
        G(c,lerp(-320,LX,gg),1560-hop,t,look=(.9,.2) if t>4 else(.8,-.1),mk='grin' if t<4.1 else 'open',mo=.35,ek='happy' if joy else('heart' if t>4.3 else ''),brow=(0,-12),ear=.5*math.sin(t*14)*joy,trunk=((40,-300),(150,-330),(200+30*pat,-300)) if 1.95<t<2.8 else None)
        u=ss((t-2.6)/.4); hx_,hy=(SX+20-lerp(1400,PX,kk))/CS,(NY-1590)/CS
        hl=(lerp(-62,hx_*.62,u),lerp(-190,-185,u)) if t<3.05 else((-88,-200) if joy else(-60,-80))
        K(c,lerp(1400,PX,kk),1590-hop*1.1,t,look=(-.8,-.1),mk='grin',ek='happy' if joy else '',hl=hl,hr=(88,-200) if joy else(60,-80),brow=(0,-6))
        if t<3.05: hxw=lerp(1400,PX,kk)+hl[0]*CS; carrot(c,lerp(hxw,SX+0,ss((t-2.8)/.25)),lerp(1590+hl[1]*CS,NY,ss((t-2.8)/.25)),.92,.12)
    if t>1.5: basket(c,t)
    if t>4.3:
        for i in range(2): u=((t-4.3)*.9+i*.5)%1; heart(c,LX+90+40*i,1080-u*170,22*math.sin(PI*u)+1,lw=4)
    flakes(c,t); c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,"THE SNOWMAN'S",540,380,110,'#ffffff',rot=-.04,sc=k); text(c,'NOSE!',540,560,235,'#ffd23f',rot=-.04,sc=k)
    if joy: text(c,'TA-DAAA!',540,480,180,'#ffd23f',rot=-.04,sc=pop(t,3.1,4.15))
def s2(c,t): # 5-10.6: two carrots vanish
    ST=[(5.15,5.7,6.05),(7.75,8.2,8.5)]; k=0 if t<7.3 else 1; a,g,e=ST[k]; tk,hold=steal(t,a,g,e) if t<e+.6 else(REST,False); put=[0,7.55,10.35][:]
    c.save(); cam(c,555,1140,kf(t,(5,1.04),(5.7,1.14),(6.5,1.08),(10.6,1.12))); winter(c,t)
    has=t<5.7 or 7.55<t<8.2; ch=t>10.3; crn=e<t<e+.75
    snowman(c,SX,SY,SS,t,'carrot' if has else('chilli' if ch else None),m='smile' if has or ch else('wow' if t<6.6 or 8.2<t<9 else 'sad'))
    away=t<6.35 or 7.62<t<8.75
    G(c,LX,1560,t,look=(.9,.1) if not crn and t<9 else((0,-.9) if t<9 else((.0,-.9) if t<10 else(.9,.0))),mk='chew' if crn or 9<t<9.4 else('teeth' if t<e else 'smile'),ek='happy' if e+.1<t<e+.7 else('heart' if t>10.4 else ''),brow=(0,-12),trunk=tk,tum=.12*(t>6.1)+.12*(t>8.6))
    if hold:
        x,y=tipw(tk,LX,1560); u=cl((t-e)/.3); 
        if u<1: carrot(c,x-20,y-6,.92*(1-.7*u),lerp(.12,PI-.3,ss((t-g)/(e-g))))
    if crn: crumbs(c,LX-30,1300,t,4)
    d=dict(look=(.9,.1),mk='smile',ek='shut' if t<6.3 else '',brow=(0,-6)) if away else dict(look=(-.9,-.1),mk='flat',brow=(.35,4),pup=.45)
    hl=(-60,-80)
    if 6.9<t<7.55: d=dict(look=(-.8,0),mk='smile',brow=(.1,0)); u=ss((t-7.15)/.35); hl=(lerp(-62,-165,u),-188)
    if away: d['rot']=.06*math.sin(t*8)
    if t>9.1: d=dict(look=(.2,.9),mk='flat',brow=(-.2,-6)) if t<9.65 else dict(look=(-.7,-.1),mk='grin',brow=(.35,4)); hl=(-60,-80) if t<9.65 else(lerp(-62,-165,ss((t-9.95)/.35)) if t<10.35 else -60,-188 if t<10.35 else -80)
    K(c,PX,1590,t,hl=hl,**d)
    basket(c,t)
    if 6.95<t<7.55: u=ss((t-7.35)/.2); carrot(c,lerp(PX+hl[0]*CS,SX,u),lerp(1590+hl[1]*CS,NY,u),.92,.12)
    if 9.7<t<10.35: u=ss((t-10.15)/.2); carrot(c,lerp(PX+hl[0]*CS,SX,u),lerp(1590+hl[1]*CS,NY,u),.92,.12,1)
    flakes(c,t); c.restore()
    for q,x in((6.05,380),(8.5,420)): 
        if q<t<q+.95: text(c,'CRUNCH!',x+120,500,170,'#ff8a2b',rot=-.06 if q<7 else .05,sc=pop(t,q,q+.95,.1))
    if 6.6<t<7.4: text(c,'HEY!',800,860,130,'#ffffff',rot=.07,sc=pop(t,6.6,7.0))
    if 9.7<t<10.6: text(c,'SPICY NOSE!',540,480,140,'#ff4458',rot=-.04,sc=pop(t,9.75,10.75))
def s3(c,t): # 10.6-16.4: chilli
    tk,hold=steal(t,10.75,11.15,11.5); red=ss((t-12.0)/1.1)*(1-ss((t-15.2)/.5)); hot=13.2<t<15.2; melt=ss((t-13.45)/1.6); jit=red*7*math.sin(t*60)
    c.save(); cam(c,kf(t,(11.5,555),(12.6,LX+60),(13.1,LX+60),(13.35,540)),kf(t,(11.5,1140),(12.6,1230),(13.1,1230),(13.35,1130)),kf(t,(10.6,1.12),(11.5,1.12),(12.6,1.6),(13.1,1.62),(13.35,1.0)),16*hot+3*red,t); winter(c,t)
    snowman(c,SX+20*hot*math.sin(t*30)*(1-melt),SY,SS,t,'chilli' if t<11.15 else None,melt,m='smile' if t<11.15 else 'wow')
    if melt>=.96: pail(c,SX,SY-4,SS,.1)
    base=dict(look=(.9,.1),mk='teeth',brow=(0,-12)) if t<11.5 else dict(look=(0,-.6),mk='chew',ek='happy',brow=(0,-12))
    if t>12.0: base=dict(look=(0,0),mk='flat',pup=.36,brow=(-.2,-14))
    if t>12.6: base=dict(look=(0,-.3),mk='wob',pup=.28,brow=(-.4,-18),ear=.3*math.sin(t*50))
    if hot: base=dict(ek='squeeze',mk='open',mo=1.3,brow=(-.3,-6),ear=.7+.4*math.sin(t*45),sq=.03*math.sin(t*50)); tk=((50,-330),(150,-400),(215+8*math.sin(t*50),-335))
    elif t>15.2: base=dict(look=(.8,.4),mk='wob' if t>15.6 else 'open',mo=.6,brow=(-.4,-10),pup=.4,ear=-.3); tk=REST
    skin(red); G(c,LX+jit,1560-(abs(math.sin(t*12))*70 if hot else 0),t,trunk=tk,**base); skin(0)
    if hold:
        x,y=tipw(tk,LX,1560); u=cl((t-11.5)/.3)
        if u<1: carrot(c,x-20,y-6,.92*(1-.7*u),lerp(.12,PI-.3,ss((t-11.15)/.35)),1)
    if t>12.7 and t<15.3:
        for q in(-1,1):
            for i in range(3): u=(t*1.8+i/3)%1; puff(c,LX+q*(170+190*u),1215-20*u,u,.62)
    if hot:
        for i in range(9): u=(t*1.7+i/9)%1; puff(c,LX+230+u*430,1300+60*u+30*math.sin(i*2.1),u,.95,['#ffffff','#ffe3d0','#ffc9b0'][i%3])
    if t>13.6 and melt<1: drips(c,SX,SY,130,220*(1-melt)+20,t,10)
    if t>15.2:
        for i in range(2): u=((t-15.2)*.8+i*.5)%1; puff(c,LX+80,1330,u,.4,'#e6e9f5')
    d=dict(look=(.8,0),mk='smile',ek='shut',rot=.05*math.sin(t*8)) if t<11.7 else dict(look=(-.9,-.1),mk='flat' if t<12.8 else 'open',mo=.7,brow=(-.2,-8),pup=.42)
    up=t>13.2 and t<15.2; basket(c,t)
    if t>15.2: d=dict(look=(-.8,.6),mk='open' if t<15.7 else 'wob',mo=.6,brow=(-.35,-8))
    K(c,PX+60*ss((t-13.2)/.4),1590,t,hl=(-88,-195) if up else(-60,-80),hr=(88,-195) if up else(60,-80),**d)
    flakes(c,t); c.restore()
    if 11.5<t<12.25: text(c,'CRUNCH!',540,500,170,'#ff8a2b',rot=-.05,sc=pop(t,11.5,12.3,.1))
    if 12.35<t<13.15: text(c,'UH-OH...',620,430,160,'#ffffff',rot=.04+.02*math.sin(t*30),sc=pop(t,12.35,13.2))
    if 13.25<t<15.1: text(c,'HOT! HOT! HOT!',540,430,108,'#ff4458',rot=-.04+.03*math.sin(t*36),sc=pop(t,13.25,15.15)*(1+.06*math.sin(t*22)))
    if 15.35<t<16.4: text(c,'OOPS...',540,470,170,'#7fe3ff',rot=.05,sc=pop(t,15.35,16.5))
def ball(c,x,y,r,a,o=8):
    el(c,x,y,r,r); fs(c,'#ffffff',o); c.save(); el(c,x,y,r-o/2,r-o/2); c.clip(); el(c,x-r*.12,y-r*.14,r*.98,r*.98); c.rectangle(x+2*r,y-2*r,-4*r,4*r); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#c7dcf3'); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.restore()
    c.save(); c.translate(x,y); c.rotate(a); c.new_path()
    for i in range(60): q=i*.2; k=r*.8*i/60; c.line_to(k*math.cos(q),k*math.sin(q))
    rgb(c,'#a9c6e6'); c.set_line_width(max(6,r*.035)); c.stroke()
    for q,k,f in((.6,.62,'#5cbb62'),(2.4,.7,'#9a5a30'),(4.2,.66,'#ffb02e'),(5.3,.4,'#5cbb62')): leaf(c,r*k*math.cos(q),r*k*math.sin(q),q*3,r/210) if f!='#9a5a30' else limb(c,r*k*math.cos(q),r*k*math.sin(q),r*(k+.18)*math.cos(q+.2),r*(k+.18)*math.sin(q+.2),r*.03,f,0,4)
    c.restore()
def slope(c,t,scr,an,px=540,py=1500):
    sky(c,t,scr*.6,-2200,3600); c.save(); c.translate(px,py); c.rotate(an); c.translate(-px,-py); ground(c,-2600,4000,1330)
    for i in range(12): x=(i*400-scr*.75)%4800-1900; spine(c,x,1345,[1.5,1.1,1.9,1.3][i%4])
def fore(c,scr,y=1590):
    c.rectangle(-2600,y,6600,3000); rgb(c,'#ffffff'); c.fill(); c.move_to(-2600,y); c.line_to(4000,y); rgb(c,OUT); c.set_line_width(7); c.stroke()
    for i in range(15): x=(i*420-scr)%6300-2300; el(c,x,y+110+(i%3)*110,150,17); rgb(c,'#d3e6f8'); c.fill()
    for i in range(9): x=(i*730-scr*1.1)%6570-2300; star(c,x,y+190+(i%2)*120,26,'#bcd8f3',0)
def s4(c,t): # 16.4-21.4: idea, roll
    if t<18.3:
        c.save(); cam(c,540,1140,kf(t,(16.4,1.08),(18.3,1.0))); winter(c,t); snowman(c,SX,SY,SS,t,None,1); pail(c,SX,SY-4-90*bump(t,17.35,17.7),SS,.1); idea=t>17.3
        G(c,LX,1560-(abs(math.sin(t*10))*40 if t>17.6 else 0),t,look=(.8,.5) if not idea else(.5,-.9),mk='wob' if not idea else 'grin',brow=(-.45,-4) if not idea else(0,-16),ear=-.4 if not idea else .4,ek='happy' if t>17.7 else '')
        if idea: bulb(c,LX,930,back((t-17.3)/.2))
        K(c,PX,1590-40*bump(t,17.35,17.7),t,look=(-.9,.6) if not idea else(-.9,-.2),mk='wob' if not idea else 'open',mo=.5,brow=(-.4,-6),ek='')
        if t<17.3:
            for i in range(2): v=(t*.9+i*.5)%1; el(c,PX+(-39 if i else 39)*CS,1370+v*130,10*(1-v*.4),15*(1-v*.4)); fs(c,'#6fd0ff',4)
        basket(c,t); flakes(c,t); c.restore()
        if t>17.35: text(c,'BIG IDEA!',540,460,170,'#ffd23f',rot=-.04,sc=pop(t,17.35,18.4))
        return
    u=cl((t-18.3)/2.7); r=lerp(70,250,u**.9); scr=900*(t-18.3)*(.5+.5*u); tip=ss((t-20.7)/.7)
    c.save(); cam(c,540,kf(t,(18.3,1180),(21.4,1100)),kf(t,(18.3,1.05),(21.4,.88)),4+10*tip,t); slope(c,t,scr,.16*tip); fore(c,scr); bx=520+90*u; by=1610-r; a=scr/r*.8
    st=math.sin(t*15); gx=bx-r-190+30*(1-u); gy=1625
    ball(c,bx,by,r,a)
    G(c,gx,gy,t,rot=.08,look=(.9,.1) if tip<.2 else(.8,.5),mk='grin' if t<20.7 else 'open',mo=.8,brow=(0,-12) if t<20.7 else(-.4,-18),pup=.5 if t<20.7 else .32,legs=(max(0,st)*50,max(0,-st)*50),trunk=((60,-300),(150,-330),tr(gx,gy,GS,bx-r*.8,by-r*.35)))
    ru=t*22; K(c,bx+15,by-r+8,t,s=.86,shadow=False,look=(-.5,.4) if t<20.7 else(.8,.5),mk='grin' if t<20.7 else 'open',mo=.8,pup=.55 if t<20.7 else .32,hl=(-88,-190),hr=(88,-190),rot=.09*math.sin(t*11),legs=((30*math.cos(ru),-10*max(0,math.sin(ru))),(-30*math.cos(ru),-10*max(0,-math.sin(ru)))))
    c.restore(); flakes(c,t); c.restore()
    if t<20.6: text(c,'ROLL!  ROLL!',540,420,155,'#ffffff',rot=.05*math.sin(t*9),sc=pop(t,18.5,20.65))
    if t>20.75: text(c,'TOO STEEP!',540,400,150,'#ff6b4a',rot=.04,sc=back((t-20.75)/.15))
def s5(c,t): # 21.4-27: downhill, both stuck in the ball
    q=t-21.4; r=lerp(255,380,ss(q/4.6)); scr=1500*q+150*q*q; a=scr/480; an=.3; b=46*abs(math.sin(t*7))
    c.save(); cam(c,540,1190,kf(t,(21.4,.8),(23,.68),(27,.6)),9,t); slope(c,t,scr,an)
    bx,by=540,1610-r-b
    for i in range(8): u=(t*3+i/8)%1; puff(c,bx-r*.5-u*560,1560-30*(i%3),u,1.0)
    c.save(); c.translate(bx,by); c.rotate(a)
    G(c,0,-r+215,t,shadow=False,look=(math.sin(t*9),math.cos(t*9)),mk='open',mo=1.15,pup=.32,brow=(-.4,-18),ear=.7+.4*math.sin(t*34),trunk=((60,-330),(190,-430),(250+20*math.sin(t*20),-560)))
    c.rotate(PI); K(c,0,-r+155,t,shadow=False,look=(math.cos(t*8),math.sin(t*8)),mk='open',mo=1.1,pup=.32,hl=(-100,-190),hr=(100,-190),brow=(-.4,-14)); c.restore()
    ball(c,bx,by,r,a); fore(c,scr); 
    for i in range(6): u=(t*2.6+i/6)%1; el(c,bx-60-u*640,1600-150*math.sin(PI*u)-i*8,26*(1-u)+6,26*(1-u)+6); fs(c,'#ffffff',5)
    c.restore(); speed(c,t,16,.7); c.restore()
    if 21.7<t<23.9: text(c,'WHOOOOAAA!',540,380,120,'#ffd23f',rot=.05+.03*math.sin(t*18),sc=pop(t,21.7,23.95))
    if 24.4<t<26.5: text(c,'SO DIZZYYY!',540,380,146,'#7fe3ff',rot=.16*math.sin(t*6),sc=pop(t,24.4,26.6))
CW=[('mouse',130,1850),('chick',345,1890),('frog',985,1850)]
def bank(c,x,y,s=1):
    P=((-230,0,130),(-110,-80,150),(40,-120,165),(190,-50,145),(300,20,110))
    for d in(7,0):
        for a,b,r in P: el(c,x+a*s,y+b*s,r*s+d,r*s+d); rgb(c,OUT if d else '#ffffff'); c.fill()
    for a,b,r in P[1:4]: el(c,x+(a+10)*s,y+(b+40)*s,r*.6*s,r*.45*s); rgb(c,'#e3eefa'); c.fill()
def crowd6(c,t):
    for i,(k,x,y) in enumerate(CW): j=bump(t,27.15+.05*i,27.6+.05*i); critter(c,k,x+(-60 if i<2 else 60)*ss((t-27.2)/.3),y-90*j,1.3,t,'wow',1 if j>0 else 0)
def s6(c,t): # 27-29.2: splat
    h=t-27.75; c.save(); cam(c,540,1130,.95,45*max(0,1-h*1.6) if h>0 else 5,t); winter(c,t,None); cabin(c,200,1290,t,.95)
    if h<0:
        u=(t-27)/.75; r=350; bx=lerp(-700,640,u); by=1610-r-120*abs(math.sin(u*PI*2)); a=t*11; c.save(); c.translate(bx,by); c.rotate(a); G(c,0,-r+215,t,shadow=False,ek='squeeze',mk='open',mo=1.1,trunk=((60,-330),(190,-430),(250,-560))); c.rotate(PI); K(c,0,-r+155,t,shadow=False,ek='squeeze',mk='open',hl=(-100,-190),hr=(100,-190)); c.restore(); ball(c,bx,by,r,a); bank(c,860,1660,1); crowd6(c,t)
    else:
        bank(c,640,1640,1.25); crowd6(c,t); bits(c,640,1400,h*.8,1.25,60,5)
        for i in range(12): an_=i*PI/6; q=cl(h/.55); el(c,640+math.cos(an_)*900*q,1350+math.sin(an_)*900*q,330*q+30,330*q+30); rgb(c,'#ffffff',.97); c.fill()
    c.restore()
    if h>0:
        rgb(c,'#f6fbff',ss((h-.35)/.3)); c.paint(); text(c,'POOOOF!',540,900,185,'#7fb8ff',rot=-.05,sc=pop(t,27.8,29.1,.12))
def bigman(c,x,y,t,blink=0,m='smile',nose=0,sq=0):
    c.save(); c.translate(x,y); c.scale(1+sq*.5,1-sq); el(c,0,4,250,34); rgb(c,'#5b6fa8',.28); c.fill(); el(c,0,-205,238,212); fs(c,'#ffffff',9); c.new_path(); c.arc(0,-205,200,.3,1.5); rgb(c,'#cfe2f5'); c.set_line_width(20); c.stroke()
    el(c,0,-480,182,164); fs(c,'#ffffff',9); c.new_path(); c.arc(0,-480,148,.35,1.4); rgb(c,'#cfe2f5'); c.set_line_width(16); c.stroke()
    for q in(-1,1):
        if blink: c.new_path(); c.arc(q*60,-508,20,PI,2*PI); rgb(c,OUT); c.set_line_width(10); c.stroke()
        else: el(c,q*60,-512,22,25); rgb(c,OUT); c.fill(); el(c,q*60-7,-521,8,8); rgb(c,'#ffffff'); c.fill()
        el(c,q*112,-456,24,16); rgb(c,'#ff9db4',.9); c.fill()
    if m=='chew': el(c,6*math.sin(t*16),-412,34,12+8*math.sin(t*16)); fs(c,'#8f2440',7)
    elif m=='smile': c.new_path(); c.arc(0,-448,48,.45,PI-.45); rgb(c,OUT); c.set_line_width(9); c.stroke()
    c.scale(GS*1.12,GS*1.12); beanie(c,0,-690,138,108,'#e8476a','#ffd23f'); c.restore()
    if nose: carrot(c,x,y-478,1.35,.1)
def scap(c,x,y,s): c.new_path(); c.move_to(x-46*s,y); c.curve_to(x-40*s,y-46*s,x+40*s,y-46*s,x+46*s,y); c.curve_to(x+20*s,y+14*s,x-20*s,y-6*s,x-46*s,y); c.close_path(); fs(c,'#ffffff',5)
def s7(c,t): # 29.2-36.6: the giant snowman
    bst=35.0; h=t-bst; X=360; c.save(); cam(c,540,kf(t,(29.2,1090),(34.2,1090),(36,1110)),kf(t,(29.2,.98),(33,.98),(34.4,1.08),(35.0,1.08),(35.1,.98)),34*max(0,1-h*2) if h>0 else 0,t); winter(c,t,None); cabin(c,870,1290,t,.95)
    pu=back((t-29.9)/.35); nose=33.05<t<33.65; mun=33.65<t<34.3; bk=30.95<t<31.1 or 31.25<t<31.4 or mun or 34.6<t<34.72 or 34.82<t<34.94
    if h<0:
        bigman(c,X,1660,t,bk,'chew' if mun else 'smile',0,.03*math.sin(t*18)*mun+(.02*math.sin(t*70) if h>-.35 else 0))
        if nose: carrot(c,X,1660-478,1.35*(1-.0),.1)
        if 33.65<=t<33.95: u=(t-33.65)/.3; carrot(c,X,1660-478+60*u,1.35*(1-u),.1+u)
    else:
        G(c,X,1600-120*bump(t,bst,bst+.45),t,look=(.8,0),mk='grin',ek='happy' if t>35.5 else '',ear=1.0*math.exp(-h*2)+.3*math.sin(t*14),brow=(0,-14),trunk=((60,-300),(190,-420),(210+18*math.sin(t*16),-560))); bits(c,X,1300,h*.9,1.05,46,9)
        for i in range(8): q=cl(h/.7); el(c,X+(1 if i%2 else -1)*(70+q*(80+i*34)),1590-20*(i%3)*q,60*(1-q)+1,48*(1-q)+1); rgb(c,'#ffffff',.95); c.fill()
    kx=790; climb=ss((t-32.45)/.35)*(1-ss((t-33.15)/.35)); lift=230*climb; ks=dict(look=(-.8,-.4),mk='open',mo=.6,brow=(0,-10))
    if t<30.7: ks=dict(look=(math.sin(t*12),math.cos(t*12)),mk='wob',brow=(-.2,-8))
    elif 31.0<t<33.1: ks=dict(look=(-.85,-.6),mk='grin',brow=(0,-12),ek='heart' if 31.0<t<31.9 else '')
    elif mun or 34.3<t<bst: ks=dict(look=(-.9,-.3),mk='flat' if t<34.35 else 'open',mo=.6,pup=.36,brow=(-.3,-12))
    elif h>0: ks=dict(look=(-.8,-.2),mk='open' if h<.45 else 'grin',mo=1,pup=.36 if h<.45 else .55,ek='' if h<.5 else 'happy',brow=(0,-14))
    up=31<t<31.9 or h>0; hl=(-88,-200) if up else(-60,-80); hr=(88,-200) if up else(60,-80)
    if 32.0<t<33.05: hl=(-62,-190) if t<32.5 else(lerp(-62,-120,climb),-215)
    hp=60*abs(math.sin(t*9)) if(31<t<31.9 or h>.5) else 0; kxx=lerp(kx,X+280,climb)
    if climb>0: bank(c,X+340,1780-60*climb,.62) if False else None
    K(c,kxx,lerp(1960,1620,pu)-hp-lift,t,shadow=pu>=1 and lift<5,hl=hl,hr=hr,**ks)
    if 32.0<t<33.05: u=ss((t-32.85)/.2); carrot(c,lerp(kxx+hl[0]*CS,X,u),lerp(1620-lift+hl[1]*CS,1660-478,u),1.15,lerp(-.5,.1,u))
    if t<30.9: bank(c,kx,1700+260*ss((t-30.2)/.6),.62); bits(c,kx,1560,(t-29.95)*.9,.5,18,4)
    for i,(k,x,y) in enumerate(CW): jy=70*abs(math.sin(t*9+i)) if h>.4 else 40*bump(t,bst,bst+.3); critter(c,k,x,y-jy,1.3,t,'happy' if t<33.7 or h>.4 else 'wow',1 if h>.4 or 31<t<32 else 0); t<bst and scap(c,x,y-1.3*(150 if k!='frog' else 185)+4,1.25)
    flakes(c,t,60); c.restore()
    if t<29.6: rgb(c,'#f6fbff',1-ss((t-29.2)/.4)); c.paint()
    if 31.05<t<32.2: text(c,'WOOOW!',560,430,170,'#ffd23f',rot=.04,sc=pop(t,31.05,32.2))
    if 33.65<t<34.45: text(c,'CRUNCH!',600,400,180,'#ff8a2b',rot=-.05,sc=pop(t,33.65,34.5,.1))
    if 34.45<t<bst: text(c,'?!',800,900,230,'#ffffff',rot=.08,sc=pop(t,34.45,35.1))
    if h>0: text(c,'SURPRISE!',540,400,170,'#ffd23f',rot=-.04+.02*math.sin(t*12),sc=back(h/.15))
def s8(c,t): # 36.6-43
    SXX,SYY=515,1690; joy=t<38.5; gx,kx=235,910; bp=back((t-39.75)/.3) if t>39.75 else 0; grab=40.15; crn=40.45; aft=t>=41.0
    c.save(); cam(c,540,1140,kf(t,(36.6,1.0),(38.5,1.02),(39.6,1.12),(40.9,1.12),(41.2,1.0))); winter(c,t,None); cabin(c,870,1290,t,.95)
    hop=abs(math.sin(t*8.5))*55*joy; amz=40.1<t<41.0
    if bp>0: # bunny pops up behind the snowman
        y=lerp(1760,1560,bp) ; critter(c,'bunny',710,y,1.5,t,'happy' if t>40.45 else 'wow',0)
    snowman(c,SXX,SYY,1.05,t,'carrot' if t<grab else None,m='happy' if joy or aft else('smile' if t<grab else 'wow'),blink=39.0<t<39.1,hop=hop*.25)
    nx,ny=SXX,SYY-262*1.05
    if grab<=t<crn+.7:
        u=ss((t-grab)/.25); k=cl((t-crn)/.65); carrot(c,lerp(nx,745,u),lerp(ny,1560-100*1.5,u),.88*(1-.8*k),lerp(.12,PI+.1,u)); 
        if t>crn: crumbs(c,705,1420,t,6)
    tempt=38.6<t<39.6; g=dict(look=(.8,-.1),mk='grin',ek='happy',brow=(0,-12),ear=.5*math.sin(t*15)) if joy else dict(look=(.85,.1),mk='wob',brow=(-.3,-8),pup=.66,trunk=TR(REST,((40,-300),(130,-400),(190,-370)),bump(t,38.6,39.5)))
    if t>=39.35: g=dict(look=(-.6,-.5),mk='smile',ek='shut',brow=(0,-14))
    if amz: g=dict(look=(.9,.0),mk='open',mo=.9,pup=.34,brow=(-.1,-18))
    if aft: g=dict(mk='grin',ek='happy',brow=(0,-12),sq=.04*math.sin(t*24),ear=.3*math.sin(t*15))
    k=dict(look=(-.7,0),mk='grin',ek='happy',hl=(-88,-200),hr=(88,-200)) if joy else dict(look=(-.9,-.2),mk='flat' if t<39.35 else 'grin',brow=(.35,4) if t<39.35 else(0,-8))
    if amz: k=dict(look=(-.7,.3),mk='open',mo=.9,pup=.34,brow=(-.1,-16),hl=(-84,-185),hr=(84,-185))
    if aft: k=dict(mk='grin',ek='happy',sq=-.04*math.sin(t*24))
    G(c,gx,1560-hop,t,**g); K(c,kx,1600-hop*1.1,t,**k)
    for i,(kk,x,y) in enumerate(CW): critter(c,kk,x,y-hop*.8*abs(math.sin(t*3+i)),1.3,t+i,'wow' if amz else 'happy',1 if joy or aft else 0)
    if joy:
        for i in range(4): u=((t-36.8)*.6+i/4)%1; heart(c,400+i*110+20*math.sin(t*3+i),1180-u*330,24*math.sin(PI*u)+1,lw=4)
    flakes(c,t,60); c.restore()
    if 36.85<t<38.4: text(c,'NEW FRIEND!',540,440,150,'#ffd23f',rot=-.04+.02*math.sin(t*10),sc=pop(t,36.85,38.45))
    if 38.7<t<39.35: text(c,'HMMM...',410,730,120,'#ffffff',rot=-.05,sc=pop(t,38.7,39.4))
    if crn<t<41.5: text(c,'CRUNCH!',550,440,175,'#ff8a2b',rot=.05,sc=pop(t,crn,41.5,.1))
    if t>41.9:
        q=ss((t-41.9)/.55); r=lerp(1700,560,q); c.save(); c.rectangle(0,0,W,1920); c.new_sub_path(); c.arc(540,1330,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>42.2: text(c,'LADDOO GANG',540,560,122,'#ffd23f',rot=-.03,sc=back((t-42.2)/.25))
ep1.BREAKS=[0,5,10.6,16.4,21.4,27,29.2,36.6,43.4]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7,s8]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

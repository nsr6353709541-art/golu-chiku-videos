import inspect, ep1, ep2, ep3
from ep3 import *
# Laddoo with stretchable ears: EAR=(x,y) scale
EAR=[1,1]
_src=inspect.getsource(ep1.golu).replace("c.rotate(sx*(ear*.5+.12));","c.rotate(sx*(ear*.5+.12)); c.scale(*EAR);"); assert 'EAR' in _src
_ns=dict(vars(ep1)); _ns['EAR']=EAR; exec(_src,_ns); golu=_ns['golu']
def G(c,x,y,t,**k): golu(c,x,y,GS,t,**k)
def K(c,x,y,t,s=CS,**k): chiku(c,x,y,s,t,**k)
def mix(a,b,u): return '#'+''.join('%02x'%round(255*lerp(p,q,cl(u))) for p,q in zip(hx(a),hx(b)))
def pop(t,a,b,q=.15): return back((t-a)/q)*(1-ss((t-b+.2)/.2))
HOUSES=[(-420,300,560,'#f6a5a0','#b8505a'),(-120,280,700,'#ffd98a','#c8703a'),(160,300,520,'#9fd8c8','#3f8f86'),(460,270,660,'#c9b6f2','#7a5cb8'),(730,310,540,'#ffbf94','#b85a3a'),(1040,290,690,'#a9d4f5','#4a78b8'),(1330,280,560,'#f6a5a0','#b8505a')]
def lane(c,t,sun=0,wet=1):
    g=cairo.LinearGradient(0,-700,0,1250); g.add_color_stop_rgb(0,*hx(mix('#6f86a8','#5db4f5',sun))); g.add_color_stop_rgb(1,*hx(mix('#c3d0df','#e4f8ff',sun))); c.rectangle(-900,-1500,3000,2900); c.set_source(g); c.fill()
    if sun>.6:
        for i,f in enumerate(['#ff6b6b','#ffa94d','#ffe066','#69db7c','#4dabf7','#9775fa']):
            c.new_path(); c.arc(540,1180,860-i*34,PI,PI+PI*ss((sun-.6)*2.5)); rgb(c,f,.85); c.set_line_width(35); c.stroke()
    if sun>.02:
        for r,a in((140,.3),(110,.5)): el(c,930,lerp(-200,330,sun),r,r); rgb(c,'#fff2a0',a); c.fill()
        el(c,930,lerp(-200,330,sun),80,80); fs(c,'#ffdf4d',7)
    if sun<1:
        for i in range(9):
            x=-450+i*250+25*math.sin(t*.6+i); y=130+(i%3)*75-sun*900; s=1.3+.2*(i%2)
            for a,b,r in((-90,10,55),(-35,-25,72),(40,-18,64),(98,14,48),(0,20,64)): el(c,x+a*s,y+b*s,r*s,r*.8*s); rgb(c,['#8fa0b8','#a4b3c8','#97a8bf'][i%3]); c.fill()
    for i,(x,w,h,f,r) in enumerate(HOUSES):
        y=1300-h; f=mix(mix(f,'#8494ad',.18),f,sun); r=mix(mix(r,'#6a7890',.15),r,sun)
        c.rectangle(x,y,w,h); fs(c,f,7)
        c.new_path(); c.move_to(x-22,y+10); c.line_to(x+w*.5,y-150); c.line_to(x+w+22,y+10); c.close_path(); fs(c,r,7)
        for k in range(1,4): q=k/4; c.move_to(x+w*.5-(w*.5+22)*q,y-150+160*q); c.line_to(x+w*.5+(w*.5+22)*q,y-150+160*q)
        rgb(c,OUT,.35); c.set_line_width(5); c.stroke()
        for wx in(x+w*.25,x+w*.72):
            rr(c,wx-38,y+70,76,100,34); fs(c,mix('#ffe9a8','#bfeaff',sun),6); c.move_to(wx,y+72); c.line_to(wx,y+168); c.move_to(wx-36,y+122); c.line_to(wx+36,y+122); rgb(c,OUT); c.set_line_width(5); c.stroke()
            rr(c,wx-48,y+168,96,22,6); fs(c,r,5)
            for k in(-28,0,28): el(c,wx+k,y+162,11,11); fs(c,['#ff7aa8','#ffd23f','#ffffff'][(i+k//28)%3],3)
        dx=x+w*(.3 if i%2 else .62); rr(c,dx-50,1300-190,100,192,44); fs(c,r,6); el(c,dx+30,1210,7,7); fs(c,'#ffd23f',3)
        c.rectangle(x+w*.08 if i%2==0 else x+w*.62,1300-150,70,80); fs(c,mix('#ffe9a8','#bfeaff',sun),5)
    c.rectangle(-900,1296,3000,1900); rgb(c,mix('#a99fae','#e2c79f',sun)); c.fill(); c.move_to(-900,1296); c.line_to(2100,1296); rgb(c,OUT); c.set_line_width(7); c.stroke()
    c.rectangle(-900,1300,3000,40); fs(c,mix('#c9c0cb','#f2dfbd',sun),5)
    R=random.Random(5); yy=1385
    for row in range(10):
        hh=34+row*7
        for i in range(-6,16):
            w=150+row*14; x=540+(i-5)*(w+16)+(row%2)*w*.5; rr(c,x,yy,w,hh,hh*.45); rgb(c,mix(['#9a90a2','#b3a9b6','#a39aab'][R.randrange(3)],['#d6b88c','#ecd3a9','#dfc398'][R.randrange(3)],sun)); c.fill()
        yy+=hh+13
    for x,y,a in((250,1760,190),(860,1850,220),(560,1660,130)):
        el(c,x,y,a*wet,a*.2*wet); fs(c,mix('#7fb0d8','#9fdcff',sun),5); el(c,x-a*.3,y-4,a*.3*wet,a*.05*wet); rgb(c,'#ffffff',.6); c.fill()
def rain(c,t,am=1,zones=(),x0=-350,x1=1430):
    R=random.Random(9); c.set_line_width(7); zz=[z for z in zones if z]
    for i in range(int(150*am)):
        a,ph,v=R.uniform(x0,x1+100),R.random(),R.uniform(1.0,1.35); u=(ph+t*v)%1; yb=R.uniform(1400,1950); y=-250+u*(yb+250); x=a-y*.05
        if any(p<x<q and y>top for p,q,top in zz): continue
        if u>.96: el(c,x,yb,26*(u-.94)*18,7); rgb(c,'#ffffff',.8); c.set_line_width(5); c.stroke(); continue
        c.move_to(x,y); c.line_to(x-3,y+58); rgb(c,'#d8efff',.85); c.set_line_width(7); c.stroke()
    for p,q,top in zz:
        for k in range(int((q-p)/28)):
            u=(t*3.1+k*.37)%1; x=lerp(p,q,((k*.618)+int(t*3.1+k*.37)*.31)%1); el(c,x,top-6-26*math.sin(PI*u),7*(1-u)+2,7*(1-u)+2); rgb(c,'#e6f6ff',.95); c.fill()
def umb(c,x,y,s=1,rot=0,o=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.new_path(); c.move_to(0,-262); c.line_to(0,28); c.curve_to(0,60,40,60,38,30)
    rgb(c,OUT); c.set_line_width(20); c.stroke_preserve(); rgb(c,'#c98a4a'); c.set_line_width(9); c.stroke()
    w,h=lerp(26,140,o),lerp(150,128,o); y0=lerp(-90,-222,o); n=4
    c.new_path(); c.move_to(-w,y0); c.curve_to(-w*.95,y0-h*1.25,w*.95,y0-h*1.25,w,y0)
    for i in range(n): c.curve_to(w-i*2*w/n-w*.12,y0-24*o,w-i*2*w/n-w*.38,y0-24*o,w-(i+1)*2*w/n,y0)
    c.close_path(); fs(c,'#ff5d7e',7); top=y0-h*.94
    for i in(0,2):
        a,b=-w+i*2*w/n,-w+(i+1)*2*w/n; c.new_path(); c.move_to(a,y0); c.curve_to(a*1.0,y0-h*.6,a*.6,top+8,0,top); c.curve_to(b*.6,top+8,b,y0-h*.6,b,y0); c.curve_to(b-w*.12,y0-24*o,a+w*.12,y0-24*o,a,y0); c.close_path(); fs(c,'#ffe14a',5)
    c.move_to(0,top); c.line_to(0,top-20); rgb(c,OUT); c.set_line_width(12); c.stroke(); c.restore()
def frog(c,x,y,s=1,t=0,face=1,mk=0,ek=0):
    c.save(); c.translate(x,y); c.scale(s*face,s); puff=1+.12*mk
    for q in(-1,1): el(c,q*46,-10,30,14); fs(c,'#4fae4a',6)
    el(c,0,-42,58,44); fs(c,'#6fce5c',6); el(c,0,-26,36*puff,24*puff); rgb(c,'#e2f7b8'); c.fill()
    for q in(-1,1):
        el(c,q*30,-88,21,21); fs(c,'#6fce5c',6)
        if ek: c.new_path(); c.arc(q*30,-84,11,PI,2*PI); rgb(c,OUT); c.set_line_width(6); c.stroke()
        else: el(c,q*30,-88,13,13); rgb(c,'#ffffff'); c.fill(); el(c,q*30+4,-87,7,8); rgb(c,OUT); c.fill()
    c.new_path(); c.arc(0,-62,26,.25,PI-.25); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for q in(-1,1): el(c,q*42,-54,8,6); rgb(c,'#ff9db4'); c.fill()
    c.restore()
def drips(c,x,y,w,h,t,n=9):
    for i in range(n): v=(t*1.3+i*.37)%1; el(c,x+w*(((i*.618)%1)*2-1),y-h*(1-v),8*(1-v*.3),13*(1-v*.3)); fs(c,'#8fdcff',3)
def bleaf(c,x,y,rot=0,sag=0,water=0,t=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); L=440
    c.new_path(); c.move_to(-L,-50); c.curve_to(-L*.6,30+sag*1.33,L*.6,30+sag*1.33,L,-50)
    c.curve_to(L*.5,-120+sag*.6,-L*.5,-120+sag*.6,-L,-50); c.close_path(); fs(c,'#3f9f4d',8)
    if water>0: w=L*.62*water**.5; yy=-38+sag*.45; el(c,0,yy,w,26*water**.5+3*math.sin(t*20)*water); fs(c,'#6fc3f5',5); el(c,-w*.3,yy-5,w*.35,6); rgb(c,'#ffffff',.7); c.fill()
    c.new_path(); c.move_to(-L,-50); c.curve_to(-L*.6,30+sag*1.33,L*.6,30+sag*1.33,L,-50); c.curve_to(L*.6,75+sag*1.4,-L*.6,75+sag*1.4,-L,-50); c.close_path(); fs(c,'#66c46b',8)
    for i in range(-6,7): u=i/7; yy=2+sag*(1-u*u)-45*u*u; c.move_to(u*L,yy+4); c.line_to(u*L+(10 if i>0 else -10),yy+22*(1-u*u)+10)
    rgb(c,'#2f8240'); c.set_line_width(6); c.stroke(); c.restore()
def splash(c,x,y,q,s=1,n=26,seed=3):
    if not 0<q<1.2: return
    R=random.Random(seed)
    for i in range(n):
        a=R.uniform(-2.9,-.24); v=R.uniform(.5,1.2); px=x+math.cos(a)*820*q*v*s; py=y+math.sin(a)*1150*q*v*s+1500*q*q*s
        if py<y+120: r=R.uniform(14,38)*s*(1-q*.6); el(c,px,py,r*.85,r*1.1); fs(c,['#8fdcff','#6fc3f5','#c9f0ff'][i%3],5)
def item(c,n,x,y,rot=0,t=0): # origin = bottom centre
    c.save(); c.translate(x,y); c.rotate(rot)
    if n=='basket':
        c.new_path(); c.move_to(-120,-92); c.line_to(-92,0); c.line_to(92,0); c.line_to(120,-92); c.close_path(); fs(c,'#d99a4e',7)
        for k in range(-3,4): c.move_to(k*32,-88); c.line_to(k*26,-4)
        c.move_to(-110,-46); c.line_to(110,-46); rgb(c,'#a8692c'); c.set_line_width(7); c.stroke(); rr(c,-130,-104,260,24,12); fs(c,'#eab567',6)
    elif n=='pot':
        c.new_path(); c.move_to(-56,-112); c.curve_to(-140,-80,-120,0,-60,0); c.line_to(60,0); c.curve_to(120,0,140,-80,56,-112); c.close_path(); fs(c,'#d9693f',7); rr(c,-70,-130,140,26,12); fs(c,'#ee8455',6)
        for k in range(-3,4): star(c,k*28,-56,13,'#ffe9c0',0,4,.5)
    elif n=='tub':
        c.new_path(); c.move_to(-150,-84); c.line_to(-118,0); c.line_to(118,0); c.line_to(150,-84); c.close_path(); fs(c,'#4a9be8',7); rr(c,-162,-98,324,26,13); fs(c,'#7cc0ff',6)
        el(c,0,-38,22,22); fs(c,'#ffffff',4)
    elif n=='hat':
        el(c,0,-14,170,24); fs(c,'#ffe08a',7); c.new_path(); c.move_to(-86,-20); c.curve_to(-80,-120,80,-120,86,-20); c.close_path(); fs(c,'#ffe08a',7); c.new_path(); c.move_to(-88,-20); c.line_to(-84,-48); c.line_to(84,-48); c.line_to(88,-20); c.close_path(); fs(c,'#ff5d7e',5)
    elif n=='leaf': bleaf(c,0,-40,0,0,0,t,.62)
    elif n=='umb': umb(c,0,-34,.85)
    c.restore()
HT=dict(basket=96,pot=122,tub=92,hat=100,leaf=48,umb=0)
def s1(c,t): # 0-5
    z=kf(t,(0,1.5),(1.45,1.45),(2.0,1.06)); cy=kf(t,(0,1290),(1.45,1290),(2.0,1140)); wet=ss((t-4.1)/.9); sun=1-ss((t-2.6)/1.4)
    c.save(); cam(c,540,cy,z); lane(c,t,sun*.6,.35+.65*wet)
    gg=back((t-1.55)/.45); kk=back((t-1.7)/.4); up=t>3.25; pl=bump(t,3.2,3.5)
    if t>1.5: G(c,lerp(-300,290,gg),1560,t,look=(.8,.2) if not up else(.1,-.95),mk='grin' if not up else('open' if t<4.1 else 'wob'),mo=.5,ek='heart' if 2.1<t<2.9 else('shut' if 3.2<t<3.4 else ''),brow=(0,-10) if not up else(-.3,-14),sq=.06*pl)
    if t<1.55: umb(c,540,1530+8*math.sin(t*6),1.15,.12*math.sin(t*5)); sparkles(c,540,1330,200,t,9,34)
    else:
        v=ss((t-1.55)/.3); kx=lerp(1400,800,kk)
        umb(c,lerp(540,kx-65,v),lerp(1530,1385,v)-(abs(math.sin(t*8))*30 if t<3 else 0),lerp(1.15,1,v),-.12+.1*math.sin(t*4),1-ss((t-1.6)/.3)*.0)
        K(c,kx,1585-(abs(math.sin(t*8))*30 if t<3 else 0),t,look=(-.7,.1) if not up else(-.1,-.95),mk='grin' if not up else 'flat',ek='happy' if 2<t<2.9 else '',hl=(-62,-190))
    if 2.75<t<3.22: u=(t-2.75)/.47; el(c,290+18,lerp(200,1085,u*u),20,32); fs(c,'#8fdcff',6)
    if 3.2<t<3.7: splash(c,300,1080,(t-3.2)*1.3,.35,12)
    if t>3.9: rain(c,t,ss((t-3.9)/1),[(800-65-150-20,800-65+110,1150)] if t>2 else [])
    c.restore()
    if t<1.6: k=back(t/.25+.35)*(1-ss((t-1.35)/.22)); text(c,'THE TINY',540,360,150,'#ffffff',rot=-.04,sc=k); text(c,'UMBRELLA!',540,530,172,'#ffd23f',rot=-.04,sc=k)
    if 3.25<t<4.1: text(c,'PLIP!',330,560,170,'#7fe3ff',rot=-.06,sc=pop(t,3.25,4.1))
def s2(c,t): # 5-11.4
    c.save(); cam(c,540,1140,kf(t,(5,1.06),(6.9,1.0),(11.4,1.04))); lane(c,t); gx=310; kx=800; have=t>6.9
    phase=int((t-7.35)/.85) if t>7.35 else -1; head=phase%2==0
    if not have:
        G(c,gx,1560,t,look=(.9,-.3) if t>5.8 else(.2,-.8),mk='wob',lid=.2,ear=-.35,brow=(-.4,-4),pup=.6)
        hx_,hy=(kx-65,1385) if t<6.5 else(lerp(kx-65,gx+190,ss((t-6.5)/.4)),lerp(1385,1300,ss((t-6.5)/.4))); umb(c,hx_,hy,1,-.12+.08*math.sin(t*4)); K(c,kx,1585,t,look=(-.6,0),mk='grin',ek='happy' if t<6.0 else '',hl=(-62,-190) if t<6.5 else(-110,-190)); Z=[(hx_-170,hx_+110,hy-250)]
        drips(c,gx,1500,130,380,t)
    else:
        a=ss((t-7.35-max(phase,0)*.85)/.16) if phase>=0 else 1; H=(110,-585,-.32); B=(200,-40,-1.1); 
        p,q=((B,H) if head else(H,B)) if phase>0 else((190,-420,-.2),H); hand=[lerp(m,n,a) for m,n in zip(p,q)]
        if phase<0: hand=[190,-420,-.2]
        wx,wy=gx+hand[0]*GS,1560+hand[1]*GS
        dry=phase in(0,2)
        G(c,gx,1560,t,look=(0,-.9) if head else(.2,.9),mk='grin' if a<1 or phase==0 else 'teeth',brow=(-.2,-12),trunk=((90,-300),(230,-330 if head else -200),(hand[0],hand[1])),sq=.03*math.sin(t*20)*(phase>=0))
        umb(c,wx,wy,.92,hand[2]*.8)
        cx=wx+math.sin(hand[2]*.8)*205; Z=[(cx-130,cx+130,wy-(270 if head else 200))]
        K(c,kx,1585,t,look=(-.9,-.2),mk='flat' if t<9.6 else 'grin',brow=(.0,-6),hl=(-60,-80) if t<9.6 else(-40,-165),ek='' if t<9.6 else 'happy')
        drips(c,kx,1560,70,250,t,6); drips(c,gx,1500,140,(200 if head else 420),t,9)
        if phase>=0:
            if head: splash(c,gx-20,1400,((t*1.5)%1)*.6,.22,8,phase)
            else: splash(c,gx,1090,((t*1.5)%1)*.6,.22,8,phase)
    rain(c,t,1,Z); c.restore()
    if 5.05<t<6.3: text(c,'BRRR!',300,500,150,'#7fe3ff',rot=.03*math.sin(t*40),sc=pop(t,5.15,6.3))
    if 0<=phase<=3 and t<10.75: s=['HEAD?','TUMMY?'][phase%2]; text(c,s,540,480,175,['#ffd23f','#ffffff'][phase%2],rot=[-.05,.05][phase%2],sc=back((t-7.35-phase*.85)/.14))
    if t>10.75: text(c,'TOO TINY!',540,480,170,'#ff6b4a',rot=-.04,sc=back((t-10.75)/.15))
def s3(c,t): # 11.4-17.8
    c.save(); tip=t-15.2; fill=ss((t-12.8)/2.2); strain=ss((t-13.6)/1.4)
    cam(c,540,kf(t,(11.4,1120),(15.2,1080),(16.2,1140)),kf(t,(11.4,.95),(15.1,1.0),(16.4,1.0),(17.0,1.18)),(8*strain if tip<0 else 34*max(0,1-tip*2)),t); lane(c,t)
    inn=back((t-11.4)/.5); gx=lerp(-600,400,inn); kx=700
    if tip<0:
        K(c,kx,1590,t,look=(-.2,-.95),mk='grin' if fill<.45 else 'open',mo=.8,ek='happy' if 12<t<13.2 else '',brow=(0,-8),pup=.55 if fill<.45 else .36,hl=(-60,-80) if fill<.45 else(-85,-200),hr=(60,-80) if fill<.45 else(85,-200))
        G(c,gx,1560,t,look=(.5,-.9) if fill>.3 else(.8,.0),mk='grin' if fill<.45 else 'teeth',brow=(0,-12) if fill<.45 else(-.4,-12),pup=.5 if fill<.45 else .34,sq=.1*strain+.012*math.sin(t*50)*strain,trunk=((130,-330),(230,-520),(150,-665+60*strain)),legs=(0,0))
        ly=1560-575+45*strain; bleaf(c,gx+130,ly,.02*math.sin(t*3)+.03*strain*math.sin(t*22),95*fill,fill,t)
        if fill>.5: frog(c,gx+130+70*math.sin(t*2),ly+16,.75,t)
        rain(c,t,1,[(gx-300,gx+560,ly-60)])
    else:
        d=t>15.75
        G(c,400,1560,t,look=(0,0),mk='open' if not d else 'flat',mo=1,ek='squeeze' if not d else '',lid=0 if not d else .42,brow=(-.3,-6) if not d else(0,4),ear=-.6,sq=.2*math.exp(-tip*6)*math.cos(tip*16))
        K(c,kx,1590,t,look=(0,0) if t<16.6 else(-.8,-.8),mk='open' if not d else 'flat',ek='squeeze' if not d else '',lid=0 if not d or t>16.6 else .42,brow=(0,2),sq=.2*math.exp(-tip*6)*math.cos(tip*16))
        drips(c,400,1530,150,420,t,16); drips(c,kx,1580,80,300,t,10)
        bleaf(c,530+tip*900,1100+tip*300+900*tip*tip,1.2*ss(tip/.4)+tip*2,40,0,t)
        if tip<.75:
            y1=min(1700,1050+tip*4200); y0=min(y1-20,960+tip*300+2600*max(0,tip-.2)**1.5)
            for d in(1,0):
                for i in range(9):
                    b=y1+[10,70,30,95,50,85,20,75,0][i]+12*math.sin(t*30+i); a=y0+[60,20,45,0,25,10,40,15,65][i]
                    if b>a+30: w=62+d*8; c.new_path(); rr(c,185+i*88-w,a-d*8,2*w,b-a+d*16,w); rgb(c,OUT if d else '#6fc3f5'); c.fill()
            for i in range(8):
                b=y1-40-(i%3)*60; a=y0+110+(i%2)*50
                if b>a: limb(c,230+i*88,a,230+i*88,b,12,'#c9f0ff',0,0)
        splash(c,540,1500,tip*.9,1.1,40); 
        fy=min(1088,600+1400*max(0,tip-.1)**2) if tip<1 else 1088-(20*abs(math.sin(t*9)) if 16.7<t<17.2 else 0); frog(c,400,fy,.95,t,mk=1 if 16.7<t<17.1 else 0)
        rain(c,t,1)
    c.restore()
    if 11.75<t<12.9: text(c,'BIG LEAF!',540,400,160,'#8be36b',rot=-.04,sc=pop(t,11.75,12.9))
    if 13.9<t<15.1: text(c,'UH-OH...',540,400,150,'#ffffff',rot=.04+.02*math.sin(t*30),sc=pop(t,13.9,15.1))
    if 0<tip<1.15: text(c,'SPLOOOSH!',540,420,148,'#7fe3ff',rot=-.05,sc=pop(t,15.22,16.35))
    if t>16.7: text(c,'RIBBIT!',540,430,130,'#8be36b',rot=.05,sc=back((t-16.7)/.15))
IT=['basket','tub','pot','hat','leaf','umb']; ST=[18.5,19.25,19.95,20.6,21.2,22.6]
def tower(t,gx=430,gy=1560,sw=0):
    y=gy-462; o=[]
    for i,n in enumerate(IT): h=gy-462-y; o.append((n,gx+sw*(h/420)**1.6,y,sw*.0016*(h/420))); y-=HT[n]
    return o
def s4(c,t): # 17.8-25.4
    n=sum(t>q+.35 for q in ST); w=ss((t-23)/2.2); sw=(10*math.sin(t*3)*(t>19)+w*150*math.sin((t-23)*5.2)) if t>18 else 0
    c.save(); cam(c,540,kf(t,(17.8,1140),(18.6,1140),(21.8,985),(25.4,960)),kf(t,(17.8,1.0),(18.6,1.0),(21.8,.8),(25.4,.8)),10*w,t); lane(c,t)
    gx=430+(-40*w*math.sin((t-23)*5.2)); land=max([bump(t,q+.33,q+.55) for q in ST]); T=tower(t,gx,1560,sw)
    full=n>=5; cov=[(200,660,1000)] if n>=2 else []
    G(c,gx,1560,t,look=(.8,-.2) if t<18.5 else(.1,-.95),mk='grin' if w<.1 else 'open',ek='happy' if 21.65<t<22.5 else '',mo=1,brow=(.35,2) if t<18.5 else((0,-12) if w<.1 else(-.4,-16)),pup=.5 if w<.1 else .32,sq=.07*land,ear=0 if w<.1 else .4*math.sin(t*18),legs=(0,0) if w<.1 else(28*max(0,math.sin(t*14)),28*max(0,-math.sin(t*14))))
    for i,(nm,x,y,r) in enumerate(T):
        u=(t-ST[i])/.35
        if u<=0: continue
        if u<1: sx,sy=860,1400; x,y,r=lerp(sx,x,u),lerp(sy,y,u)-420*math.sin(PI*u)*(1 if i<5 else 1.1),(1-u)*2
        item(c,nm,x,y,r,t)
    nx=next((i for i,q in enumerate(ST) if t<q),None); thr=max([bump(t,q-.1,q+.25) for q in ST])
    K(c,860,1590,t,look=(-.6,-.8) if t<22.9 else(-.6,-1),mk='grin' if w<.1 else 'open',mo=.9,pup=.55 if w<.1 else .34,ek='happy' if 21.65<t<22.4 else '',hl=(-70,-90-130*thr) if w<.1 else(-90,-205),hr=(62,-90-100*thr) if w<.1 else(90,-205),brow=(0,-8))
    if t<18.5: frog(c,700,1700,.95,t)
    else: frog(c,640,1720,.95,t)
    rain(c,t,1,cov+([(gx-250,gx+250,T[4][2]-60)] if full else []),-600,1700); c.restore()
    if 17.95<t<18.9: text(c,'BIG IDEA!',540,400,160,'#ffd23f',rot=-.04,sc=pop(t,17.95,18.9))
    if 21.65<t<22.6: text(c,'TA-DAAA!',760,330,135,'#ffd23f',rot=.05,sc=pop(t,21.65,22.6)) if False else text(c,'TA-DAAA!',540,1690,160,'#ffd23f',rot=-.04,sc=pop(t,21.65,22.6))
    if 22.97<t<23.6: text(c,'TINK!',540,1690,130,'#ffffff',rot=.04,sc=pop(t,22.97,23.6))
    if t>23.8: text(c,'WHOOOA!',540,1690,165,'#ff6b4a',rot=.03*math.sin(t*20),sc=back((t-23.8)/.15))
def s5(c,t): # 25.4-30
    q=t-25.4; c.save(); cam(c,kf(t,(26.6,540),(28.0,560)),kf(t,(25.4,1000),(26.3,1150)),kf(t,(25.4,.8),(26.3,1.0),(28.4,1.0),(29.0,1.12)),38*max(0,1-q*1.2),t); lane(c,t)
    REST=[(170,1300,0),(120,1880,.12),(930,1330,0),(500,1905,.0),(300,1350,.1),(0,0,0)]
    ox=955; umbu=ss((t-26.4)/1.0)
    T=tower(25.4,470,1560,-120)
    def fly(i):
        nm,x,y,r=T[i]; X,Y,Rr=REST[i]; u=cl(q/(.5+.07*i)); item(c,nm,lerp(x,X,u),lerp(y,Y,u**2)-260*math.sin(PI*u),r+(Rr+2*PI*(1 if i%2 else -1)-r)*u if u<1 else Rr,t)
    for i in(0,2,4): fly(i)
    dn=ss(q/.3); sad=t>26.5
    G(c,400,1590,t,sq=.16*dn+.12*math.exp(-q*4)*math.cos(q*18),legs=(16*dn,16*dn),ek='squeeze' if not sad else '',look=(0,0) if t<28.5 else(.95,.1),lid=.3 if sad and t<28.5 else 0,mk='wob' if t<28.5 else 'open',mo=.45,brow=(-.4,-4),ear=-.6,pup=.55)
    if q<1.3 and q>.3: dizzy(c,400,1130,t,150)
    ac=bump(t,28.3,28.6); shv=math.sin(t*55)*5*sad
    K(c,690+shv,1600,t,ek='squeeze' if not sad or 28.1<t<28.7 else '',lid=.28 if sad else 0,look=(-.2,.6),mk='open' if 27.9<t<28.6 else 'wob',mo=.5+.6*(t>28.3),hl=(18,-120),hr=(-18,-105),brow=(-.4,-6),sq=.12*ac,rot=-.2*ac)
    drips(c,400,1560,150,420,t,14); drips(c,690,1590,80,280,t,9)
    for i in(1,3): fly(i)
    splash(c,470,1560,q*.85,1.2,44,6)
    uy=lerp(300,1655,umbu); uxx=ox+50*math.sin(t*4)*(1-umbu); fk=t>27.5
    frog(c,ox-14,1720,1.0,t,mk=0,ek=fk); umb(c,ox+52 if umbu>=1 else uxx+52*umbu,uy,.95,-.15+.25*math.sin(t*4)*(1-umbu))
    rain(c,t,1,[(ox-110,ox+155,uy-270)]); c.restore()
    if q<1.1: text(c,'CRASH!',540,430,195,'#ff6b4a',rot=-.05,sc=pop(t,25.42,26.5))
    if 28.3<t<29.4: text(c,'ACHOO!',640,470,140,'#ffffff',rot=.05,sc=pop(t,28.3,29.4))
def earz(o): EAR[0],EAR[1]=1+1.15*o,1+.1*o
def s6(c,t,sun=0): # 30-36.2
    o=back((t-31.5)/.35) if t>31.5 else 0; c.save(); cam(c,540,kf(t,(30,1200),(31.4,1140)),kf(t,(30,1.3),(31.4,1.0),(36.2,1.04)),20*max(0,1-abs(t-31.6)*4),t); lane(c,t)
    cozy=t>33; hop=ss((t-32)/.4); gx=500
    bob=8*math.sin(t*5)*cozy
    earz(o); G(c,gx,1520,t,ear=-.0-1.05*o,look=(.9,.1) if t<30.9 else((0,-.8) if t<31.5 else(.3,.3)),ek='heart' if 30.2<t<30.9 else('happy' if cozy else ''),mk='open' if t<30.9 else 'grin',mo=.4,brow=(-.3,-8) if t<30.9 else(0,-14),sq=.05*bump(t,31.45,31.8),hd=bob); earz(0)
    if 30.95<t<31.5: bulb(c,gx,960,back((t-30.95)/.2))
    kx=lerp(880,745,hop); ky=1680-150*math.sin(PI*hop); shv=0 if hop>0 else math.sin(t*55)*5
    v=ss((t-32.6)/1.3); snail(c,lerp(-250,320,v),1690,1.0,t); 
    for j,(sx,dx) in enumerate(((1250,860),(-200,120))): b=ss((t-32.7-.3*j)/.7); bird(c,lerp(sx,dx,b),lerp(900,1655 if j else 1650,b)-(abs(math.sin(t*9+j))*16 if cozy else 0),t if b<1 else 0,.85,-1 if j==0 else 1)
    K(c,kx,ky,t,s=.98,look=(-.7,.0) if hop<1 else(-.5,-.7),mk='wob' if t<31.6 else 'grin',ek='happy' if cozy else '',hl=(18,-120) if t<31.6 else((-85,-190) if hop<1 or cozy else(-60,-80)),hr=(-18,-105) if t<31.6 else((85,-190) if hop<1 or cozy else(60,-80)),brow=(-.3,-6) if t<31.6 else(0,-8)); 
    f2=ss((t-33)/.8); frog(c,500,1760+(1-f2)*700,1,t,ek=cozy and t>34)
    if t>33.4:
        for i in range(4): u=((t-33.4)*.45+i/4)%1; heart(c,300+i*150+20*math.sin(t*3+i),1000-u*330,24*(1-u*.4)*cl(u*8),lw=4)
    rain(c,t,1,[(80,920,1040)] if o>.5 else []); c.restore()
    if 31.52<t<32.6: text(c,'FWOOMP!',540,420,180,'#ffd23f',rot=-.05,sc=pop(t,31.52,32.6))
    if 33.5<t<35.9: text(c,'SO COZY!',540,430,165,'#ffffff',rot=-.03+.02*math.sin(t*5),sc=pop(t,33.5,35.9))
def s7(c,t): # 36.2-43.4
    sun=ss((t-36.2)/.9); joy=36.9<t<38.4; cl_=ss((t-38.2)/.9); gx=360; kx=770; um=t>40.55; fin=t>40.9
    c.save(); cam(c,kf(t,(41.4,540),(42.2,560)),1140,kf(t,(36.2,1.04),(38.2,1.0),(41.4,1.03),(42.3,1.0))); lane(c,t,sun)
    o=1-ss((t-36.5)/.3); hop=abs(math.sin(t*8))*55 if joy else 0; m=ss((t-36.3)/.5)
    earz(o); wetr=39.05<t
    gl=(.8,.0) if t<38.7 else((0,-1) if t<39.7 else((0,0) if t<40.15 else(.5,-.7)))
    kw=dict(trunk=((90,-300),(210,-420),(110,-575))) if um else {}
    G(c,lerp(500,gx,m),lerp(1520,1560,m)-hop,t,ear=-1.05*o+(.5*math.sin(t*16) if joy else 0),look=gl,ek='happy' if joy or fin else '',mk='grin' if t<38.7 or um else('open' if t<39.2 else 'flat'),mo=.6,lid=.4 if 39.7<t<40.15 else 0,brow=(0,-10) if t<39.2 or um else(-.1,2),sq=.04*math.sin(t*22) if fin and t<41.6 else 0,**kw); earz(0)
    gv=ss((t-40.2)/.35); hold=39.75<t and not um
    snail(c,150,1760,.95,t); bird(c,930,1740-(abs(math.sin(t*9))*20 if joy or fin else 0),0,.85,-1); 
    K(c,lerp(745,kx,m),lerp(1680,1590,m)-hop*1.1,t,s=lerp(.98,CS,m),look=(-.5,0) if t<38.6 else(-.8,-.7),ek='happy' if joy or fin else '',mk='grin' if t<38.8 or t>39.75 else 'open',mo=.7,hl=(-95,-215) if joy or fin else((-85,-190) if hold else(-60,-80)),hr=(95,-215) if joy or fin else(60,-80),sq=-.04*math.sin(t*22) if fin and t<41.6 else 0)
    frog(c,585,1765,.95,t,ek=joy or fin)
    if hold: u=back((t-39.75)/.2); umb(c,lerp(kx-88,gx+95,gv),lerp(1390,1100,gv),.95*u,-.12)
    if um: umb(c,gx+88,1100,.95,-.3)
    if cl_>0:
        x=lerp(1350,gx+15,cl_); y=690+10*math.sin(t*3); s=.95
        for d in(1,0):
            for a,b,r in((-90,10,50),(-35,-25,68),(40,-18,60),(98,14,44),(0,20,60)): el(c,x+a*s,y+b*s,(r+7*d)*s,(r*.82+7*d)*s); rgb(c,OUT if d else '#a9b8cc'); c.fill()
        for q in(-1,1): el(c,x+q*26,y+2,7,10); rgb(c,OUT); c.fill(); el(c,x+q*46,y+20,10,7); rgb(c,'#ff9db4'); c.fill()
        c.new_path(); c.arc(x,y+12,13,.2,PI-.2); rgb(c,OUT); c.set_line_width(5); c.stroke()
        if wetr:
            bot=(lambda a:860) if um else(lambda a:1090+(a/100)**2*60)
            for i in range(16):
                a=-95+(i*.618%1)*190; u=(t*2.2+i*.29)%1; yy=y+60+u*(bot(a)-y-60)
                if t-39.05<u/2.2: continue
                c.move_to(x+a,yy); c.line_to(x+a,yy+30); rgb(c,'#4aa8e8'); c.set_line_width(8); c.stroke()
                if u>.85: el(c,x+a*1.15,bot(a)+18-(u-.85)*160,7,7); c.fill()
            if not um: drips(c,gx,1520,130,400,t,9)
    c.restore()
    if joy: text(c,'YAAAY!',540,470,185,'#ffd23f',rot=-.04+.02*math.sin(t*10),sc=pop(t,36.95,38.4))
    if 39.1<t<40.1: text(c,'OH, COME ON!',650,320,112,'#ffffff',rot=.04,sc=pop(t,39.1,40.1))
    if 40.7<t<41.9: text(c,'PERFECT FIT!',540,330,140,'#ffd23f',rot=-.04,sc=pop(t,40.7,42.1))
    if t>41.9:
        q=ss((t-41.9)/.6); r=lerp(1700,560,q); c.save(); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc(540,1080,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>42.2: text(c,'LADDOO GANG',540,370,122,'#ffd23f',rot=-.03,sc=back((t-42.2)/.25))
ep1.BREAKS=[0,5,11.4,17.8,25.4,30,36.2,43.4]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7]
frame=ep3.frame
if __name__=='__main__': exec(inspect.getsource(ep3).split("if __name__=='__main__':")[1].replace('\n    ','\n').strip())

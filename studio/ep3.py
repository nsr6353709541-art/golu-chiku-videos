
import ep1, ep2
from ep2 import *
PI=math.pi
def helmet(c,x,y,hw,h,f='#ffd23f',f2='#ff6b4a'):
    c.save(); c.translate(x,y); c.new_path(); c.move_to(-hw,0); c.curve_to(-hw*.98,-h*1.32,hw*.98,-h*1.32,hw,0); c.close_path(); fs(c,f,7)
    for k in(-.45,0,.45): c.new_path(); c.move_to(k*hw*.75,-h*.88+abs(k)*h*.2); c.line_to(k*hw*1.15,-h*.22); rgb(c,f2); c.set_line_width(hw*.15); c.stroke()
    rr(c,-hw*1.08,-h*.14,hw*2.16,h*.24,h*.11); fs(c,f2,6); c.restore()
def gh(c,x,y,s=GS,sq=0): c.save(); c.translate(x,y); c.scale(s*(1+sq*.5),s*(1-sq)); helmet(c,0,-524,146,112); c.restore()
def ch(c,x,y,s=CS,rot=0,sq=0): c.save(); c.translate(x,y-120*s); c.rotate(rot); c.translate(0,120*s); c.scale(s*(1+sq*.5),s*(1-sq)); helmet(c,0,-280,68,56,'#7fe3ff','#2f7fd1'); c.restore()
def G(c,x,y,t,hat=1,**k): golu(c,x,y,GS,t,**k); hat and gh(c,x,y,sq=k.get('sq',0))
def K(c,x,y,t,s=CS,hat=1,rot=0,**k): chiku(c,x,y,s,t,rot=rot,**k); hat and ch(c,x,y,s,rot,k.get('sq',0))
def bike(c,x,y,s=1,ang=0,sag=0):
    c.save(); c.translate(x,y); c.scale(s,s); r=84
    for wx in(-155,155):
        c.save(); c.translate(wx,-r); c.set_line_width(22); el(c,0,0,r-10,r-10); rgb(c,OUT); c.stroke(); el(c,0,0,r-24,r-24); rgb(c,'#e9eef3'); c.set_line_width(7); c.stroke()
        for i in range(4): a=ang+i*PI/4; c.move_to(-60*math.cos(a),-60*math.sin(a)); c.line_to(60*math.cos(a),60*math.sin(a))
        rgb(c,'#aab6c2'); c.set_line_width(5); c.stroke(); el(c,0,0,13,13); fs(c,'#ffd23f',5); c.restore()
    P=dict(a=(-155,-r),b=(-20,-r+4),d=(-58,-190+sag),e=(112,-196+sag),f=(155,-r))
    for w,col in((30,OUT),(17,'#ff4458')):
        for u,v in(('a','b'),('a','d'),('d','b'),('b','e'),('d','e'),('e','f')): c.move_to(*P[u]); c.line_to(*P[v])
        rgb(c,col); c.set_line_width(w); c.stroke()
    limb(c,112,-196+sag,100,-250+sag,13,'#aab6c2',0,6); limb(c,100,-250+sag,150,-262+sag,17,'#2f7fd1',0,6)
    el(c,-20,-r+4,25,25); fs(c,'#ffd23f',6); 
    for q in(0,PI): px,py=-20+44*math.cos(ang*.6+q),-r+4+44*math.sin(ang*.6+q); c.move_to(-20,-r+4); c.line_to(px,py); rgb(c,OUT); c.set_line_width(11); c.stroke(); rr(c,px-20,py-7,40,14,6); fs(c,'#2f7fd1',5)
    c.restore()
def rider(c,x,y,rot,t,ang=0,g={},k=None,shadow=True,sag=0,chy=0):
    if shadow: el(c,x,y+4,260,24); rgb(c,'#2b3a1f',.25); c.fill()
    c.save(); c.translate(x,y); c.rotate(rot); d=dict(look=(.9,0),mk='grin',brow=(0,-10)); d.update(g); p=ang*.6
    d.setdefault('trunk',((50,-290),(140,-250),(188,-196+sag)))
    G(c,-24,-88+sag,t,shadow=False,legs=(26+24*math.sin(p),26-24*math.sin(p)),**d)
    bike(c,0,0,1,ang,sag)
    if k is not None: K(c,-24,-88-612*GS+sag+chy,t,s=.84,shadow=False,**k)
    c.restore()
def dizzy(c,x,y,t,r=150):
    for i in range(5): a=t*5+i*2*PI/5; star(c,x+r*math.cos(a),y+r*.32*math.sin(a),30,'#ffd23f',a,5,.5)
def tree(c,x,y,s=1):
    limb(c,x,y,x-8*s,y-280*s,60*s,'#9a5a30'); T=((-85,-350,100),(15,-420,130),(105,-340,110),(5,-300,110))
    for a,b,r in T: el(c,x+a*s,y+b*s,r*s+7,r*s+7); rgb(c,OUT); c.fill()
    for a,b,r in T: el(c,x+a*s,y+b*s,r*s,r*s); rgb(c,'#46a854'); c.fill()
    el(c,x-15*s,y-440*s,70*s,50*s); rgb(c,'#66c46b'); c.fill()
def road(c,t,sc,slope=0):
    g=cairo.LinearGradient(0,-300,0,1300); g.add_color_stop_rgb(0,*hx('#6cc4f7')); g.add_color_stop_rgb(1,*hx('#d6f4ff')); c.rectangle(-900,-900,3000,4200); c.set_source(g); c.fill()
    el(c,200,420,110,110); rgb(c,'#fff2a0',.45); c.fill(); el(c,200,420,82,82); fs(c,'#ffdf4d',7)
    for i in range(6): cloud(c,(i*420-sc*.08)%2520-600,430+(i%3)*150,.8+.15*(i%3))
    c.save(); c.translate(540,1600); c.rotate(slope); c.translate(-540,-1600)
    for i in range(9): el(c,(i*420-sc*.25)%3780-1300,1270,330,150+50*(i%3)); fs(c,['#9bd98a','#8ccf80','#a9e096'][i%3],6)
    c.rectangle(-1600,1250,4300,3000); rgb(c,'#7ccb5e'); c.fill(); c.move_to(-1600,1250); c.line_to(2700,1250); rgb(c,OUT); c.set_line_width(6); c.stroke()
    for i in range(10):
        x=(i*430-sc*.7)%4300-1500; (tree(c,x,1340,.9) if i%2 else bush(c,x,1340,.75))
    c.rectangle(-1600,1470,4300,270); fs(c,'#e9c88b',7)
    for i in range(20): rr(c,(i*230-sc)%4600-1700,1592,110,18,9); rgb(c,'#fff3d6'); c.fill()
    for i in range(16): flower(c,(i*290-sc*1.15)%4640-1700,1850+(i*67)%130,['#ff7aa8','#ffffff','#b58bff'][i%3],t)
    c.restore()
def speed(c,t,n=22,a=.8):
    R=random.Random(4)
    for i in range(n): y=R.uniform(250,1850); x=1300-((t*R.uniform(1.4,2.4)+R.random())%1)*1800; c.move_to(x,y); c.line_to(x+R.uniform(140,330),y)
    rgb(c,'#ffffff',a); c.set_line_width(9); c.stroke()
def snail(c,x,y,s,t,bk=0):
    c.save(); c.translate(x,y); c.scale(s,s); lift=0
    if bk>0: bike(c,0,0,.42*bk,t*22); lift=-88*bk
    c.translate(-6,lift); c.new_path(); c.move_to(-78,0); c.curve_to(-40,-26,10,-30,30,-34); c.curve_to(34,-90,86,-92,82,-44); c.curve_to(80,-6,50,0,30,0); c.close_path(); fs(c,'#ffe1a8',6)
    for q in(46,70): c.move_to(q,-74); c.line_to(q+6,-108); rgb(c,OUT); c.set_line_width(7); c.stroke(); el(c,q+7,-114,12,13); fs(c,'#ffffff',5); el(c,q+11,-114,5,6); rgb(c,OUT); c.fill()
    c.new_path(); c.arc(62,-46,11,.2,PI-.3); rgb(c,OUT); c.set_line_width(5); c.stroke()
    el(c,-16,-56,48,46); fs(c,'#ff8fb5',6); c.new_path()
    for i in range(40): a=i*.32; r=38*(1-i/42); c.line_to(-16+r*math.cos(a),-56+r*math.sin(a))
    rgb(c,'#c94f7f'); c.set_line_width(7); c.stroke()
    if bk>0: helmet(c,58,-76,26,22)
    c.restore()
def s1(c,t): # 0-4.8
    z=kf(t,(0,1.75),(1.45,1.65),(2.1,1.06)); cy=kf(t,(0,1420),(1.45,1420),(2.1,1140)); c.save(); cam(c,540,cy,z); park(c,t)
    gg=back((t-1.6)/.45); kk=back((t-1.8)/.45); hop=abs(math.sin(t*8))*34 if t<3 else 0; on=t>3.55; gx,kx=lerp(-300,255,gg),lerp(1380,850,kk)
    golu(c,gx,1500-hop,GS,t,look=(.8,.6) if t<3 else(.5,-.7),ek='heart' if 2<t<2.9 else('happy' if t>3.9 else ''),mk='grin',brow=(0,-10),ear=.4*math.sin(t*9) if t<3 else 0)
    if 3.0<t: u=ss((t-3.0)/.55); gh(c,gx,1500-(1-u)*330+(10*bump(t,3.55,3.75)))
    K(c,kx,1510-hop,t,look=(-.7,.5) if t<3 else(-.9,-.3),mk='grin',ek='happy' if t>3.9 else '',hl=(-62,-190) if t>2.9 else(-60,-80),brow=(0,-6))
    bike(c,555,1735,1.05); sparkles(c,555,1600,230,t,8,38); c.restore()
    if t<1.75: k=back(t/.25+.35)*(1-ss((t-1.45)/.25)); text(c,'LADDOO LEARNS',540,400,112,'#ffffff',rot=-.04,sc=k); text(c,'CYCLING!',540,560,184,'#ffd23f',rot=-.04,sc=k)
    if 3.55<t<4.6: text(c,'CLICK!',400,560,150,'#ffd23f',rot=-.06,sc=back((t-3.55)/.15)*(1-ss((t-4.4)/.2)))
def s2(c,t): # 4.8-11.3
    th=max(0,1-(t-10.2)*2.3) if t>10.2 else 0
    c.save(); cam(c,kf(t,(4.8,440),(9.4,440),(10.2,560)),1140,.93,th*30,t); park(c,t,bushx=None)
    mv=ss((t-6.9)/2.6); x=lerp(300,390,mv); fall=cl((t-9.5)/.7)**2.4; mt=cl((t-4.95)/.55); sag=26*math.exp(-max(0,t-5.5)*5)*math.cos((t-5.5)*20)+14 if t>5.5 else 0
    wob=(.05+.09*mv)*math.sin(t*6.5) if t>6.6 else 0
    if t<5.5:
        bike(c,x,1640); G(c,lerp(20,x-24,mt),lerp(1560,1552,mt)-250*math.sin(PI*mt),t,look=(.9,.5),mk='teeth',shadow=mt==0)
    else:
        down=t>10.2
        gk=dict(look=(.9,.1),mk='teeth',brow=(-.35,-10),pup=.42) if t<9.5 else(dict(look=(.2,-1),mk='open',mo=1.1,brow=(-.35,-14),pup=.35,ear=.5) if not down else dict(ek='squeeze',mk='wob',brow=(-.2,-6)))
        if down: gk['sq']=.18*math.exp(-(t-10.2)*6)
        rider(c,x,1640,lerp(wob,1.47,fall)-.06*math.exp(-max(0,t-10.2)*5)*down,t,mv*14+(t-10.2)*6*down,gk,sag=sag,shadow=fall<.3)
        if down: 
            dizzy(c,x+430,1520,t,130)
            for i in range(9): q=cl((t-10.2)/.6); el(c,x+90+i*75,1640-q*70*(i%3)*.6,40*(1-q)+1,30*(1-q)+1); rgb(c,'#fff4dc',.9); c.fill()
    if t<6.6: K(c,20,1610,t,face=-1,look=(.8,-.2),mk='grin' if t<5.5 else 'open',mo=.6,brow=(0,-8),hr=(62,-190))
    elif t<9.4: h=abs(math.sin(t*12)); K(c,x-268,1625,t,face=-1,rot=.26,look=(.8,-.3),mk='teeth',brow=(.35,4),hl=(-92,-160),hr=(-40,-150),legs=((-46-14*math.sin(t*12),-14*h),(14+14*math.sin(t*12),-14*(1-h))))
    else: K(c,x-268,1625-60*bump(t,10.2,10.6),t,face=-1,look=(.9,0),mk='open',mo=.9,pup=.36,brow=(-.3,-14),hl=(-90,-200),hr=(90,-200))
    c.restore()
    if 5.5<t<6.6: text(c,'CREEEAK!',560,470,150,'#ff6b4a',rot=.05+.015*math.sin(t*40),sc=back((t-5.5)/.15)*(1-ss((t-6.4)/.2)))
    if 7.2<t<9.2: text(c,'WOBBLE WOBBLE',540,460,108,'#ffffff',rot=.09*math.sin(t*6.5),sc=back((t-7.2)/.2)*(1-ss((t-9)/.2)))
    if t>10.2: text(c,'THUD!',540,520,200,'#ffd23f',rot=-.05,sc=back((t-10.2)/.15)*(1-ss((t-11.1)/.2)))
def s3(c,t): # 11.3-14.5
    hit=t-12.45; c.save(); cam(c,540,1140,1.02,max(0,1-hit*2.5)*28 if hit>0 else 0,t); park(c,t,bushx=None)
    if hit<0: u=(t-11.3)/1.15; rider(c,lerp(-420,560,u**1.3),1640,.14*math.sin(t*13),t,t*16,dict(look=(.9,.1),mk='open',mo=1,pup=.34,brow=(-.35,-14),ear=.5*math.sin(t*22)))
    else:
        up=back((t-13.15)/.4) if t>13.15 else 0
        if up>0: G(c,640,lerp(2050,1590,up),t,look=(0,-.95) if t>13.8 else((.5,.3) if t<13.5 else(-.5,.3)),mk='wob',lid=.25,brow=(-.3,-6),shadow=False,sq=0); leaf(c,560,lerp(2050,1590,up)-330,.5,1.4); leaf(c,740,lerp(2050,1590,up)-290,-.6,1.2)
        if t>13.7: v=ss((t-13.7)/.35); bird(c,lerp(1150,650,v),lerp(700,1590-690*GS,v),t if v<1 else 0,1,-1)
    kx=250; (t>12.6) and K(c,lerp(-200,kx,back((t-12.6)/.4)),1600,t,look=(.95,-.2),mk='open' if t<13.6 else 'flat',mo=.7,brow=(-.3,-10),hl=(-80,-215) if t<13.6 else(-60,-80),hr=(80,-215) if t<13.6 else(60,-80))
    bush(c,680,1590+(-16*math.sin(hit*38)*max(0,1-hit*1.8) if hit>0 else 0),1.45)
    if hit>0: 
        c.save(); c.translate(960,1530-60*bump(t,12.45,12.9)); c.rotate(t*5*math.exp(-hit*.6)); el(c,0,0,66,66); rgb(c,OUT); c.set_line_width(20); c.stroke()
        for i in range(4): a=i*PI/4; c.move_to(-58*math.cos(a),-58*math.sin(a)); c.line_to(58*math.cos(a),58*math.sin(a))
        rgb(c,'#aab6c2'); c.set_line_width(6); c.stroke(); c.restore()
        R=random.Random(8)
        for i in range(24): a=R.uniform(-3,-.14); q=hit*R.uniform(.7,1.7); leaf(c,680+math.cos(a)*700*q,1420+math.sin(a)*850*q+q*q*760,a*3+t*8,1.3)
    c.restore()
    if 0<hit<1: text(c,'KRUNCH!',540,520,185,'#ffd23f',rot=-.05,sc=back(hit/.15)*(1-ss((hit-.8)/.2)))
    if t>14.05: text(c,'TWEET?',600,600,110,'#ffffff',rot=.05,sc=back((t-14.05)/.15))
def s4(c,t): # 14.5-17.8
    z=kf(t,(14.5,1.2),(16.2,1.25),(17.8,1.38)); c.save(); cam(c,kf(t,(16.2,500),(17.8,430)),kf(t,(14.5,1270),(16.2,1270),(17.8,1230)),z); park(c,t); ok=t>16.4
    bike(c,560,1745,.9)
    G(c,330,1560,t,sq=.1 if not ok else -.03*bump(t,16.4,16.8),look=(.1,.9) if t<15.5 else((.95,-.0) if not ok else(.5,.0)),lid=.35 if t<15.5 else(0 if not ok else .22),mk='wob' if t<15.5 else('flat' if not ok else 'grin'),brow=(-.45,-4) if not ok else(.42,8),ear=-.5 if not ok else .35*back((t-16.4)/.3),pup=.66 if not ok else .5)
    if t<15.7:
        for i in range(2): v=(t*.8+i*.5)%1; el(c,330+(-66 if i else 66)*GS,1240+v*170,12*(1-v*.4),18*(1-v*.4)); fs(c,'#6fd0ff',4)
    pat=abs(math.sin(t*8)) if 15.1<t<16.2 else 0
    K(c,690,1580-(40*abs(math.sin(t*9)) if ok else 0),t,look=(-.9,-.2),mk='grin' if t>15 else 'flat',ek='happy' if t>16.4 else '',brow=(-.2,-6),hl=(-120,-150-24*pat) if 15<t<16.3 else((-70,-230) if ok else(-60,-80)),hr=(70,-230) if ok else(60,-80))
    c.restore()
    if 15.2<t<17.5: text(c,'YOU CAN',600,440,125,'#ffffff',rot=-.04,sc=back((t-15.2)/.2)*(1-ss((t-17.3)/.2))); text(c,'DO IT!',600,590,165,'#ffd23f',rot=-.04,sc=back((t-15.45)/.2)*(1-ss((t-17.3)/.2)))
def scr(t): return 420*max(0,t-17.8)+140*max(0,t-19)**2 if t<22.4 else 3560+1900*(t-22.4)+160*(t-22.4)**2
def s5(c,t): # 17.8-22.4
    c.save(); cam(c,540,1160,kf(t,(17.8,1.1),(20,1.0),(22.4,.96))); sc=scr(t); road(c,t,sc); x=kf(t,(17.8,470),(22.4,520)); steady=ss((t-18.6)/1.2); b=10*abs(math.sin(t*11))*(t>20)
    on=cl((t-19.5)/.6); joy=t>20.1
    rider(c,x,1650-b,.11*math.sin(t*7)*(1-steady),t,sc/84,dict(look=(.9,.0),mk='teeth' if t<19.4 else 'grin',ek='happy' if joy and t<21.8 else '',brow=(-.3,-8) if t<19.4 else(0,-14),ear=.45*math.sin(t*12)*joy),
        k=dict(look=(.8,0),mk='grin',ek='happy' if t<21.8 else '',hl=(-95,-215),hr=(95,-215),brow=(0,-8),tail=20) if on>=1 else None)
    if on<1:
        h=math.sin(t*15); K(c,lerp(x-262,x-24,on),lerp(1640,1650-88-612*GS,on)-260*math.sin(PI*on),t,s=lerp(CS,.84,on),face=-1 if on<.5 else 1,rot=.24*(1-on),look=(.8,-.3),mk='grin',hl=(-92,-160) if on<.5 else(-95,-215),hr=(-40,-150) if on<.5 else(95,-215),legs=((-34-20*h,-22*max(0,h)),(24+20*h,-22*max(0,-h))),shadow=on==0)
        if on==0:
            for k in range(3): q=(t*3+k/3)%1; el(c,x-330-q*80,1640-q*36,22*(1-q)+4,16*(1-q)+3); rgb(c,'#fff4dc',.9*(1-q)); c.fill()
    if t>20.4: speed(c,t,9,.55)
    c.restore()
    if t>20.2: text(c,'WHEEEEE!',540,430,175,'#ffd23f',rot=-.05+.02*math.sin(t*14),sc=back((t-20.2)/.2)*(1-ss((t-22.2)/.2)))
def s6(c,t): # 22.4-27.3
    sl=.34*ss((t-22.6)/.7); c.save(); cam(c,540,1130,kf(t,(22.4,.96),(23.4,.92),(27.3,1.02)),kf(t,(23,0),(26,9),(27.3,16)),t); sc=scr(t); road(c,t,sc,sl)
    c.save(); c.translate(540,1600); c.rotate(sl); c.translate(-540,-1600); b=30*abs(math.sin(t*13))*ss((t-23.2)/1)
    rmp=ss((t-26.7)/.6)
    if t>26.6: xx=lerp(1900,640,cl((t-26.6)/.6)); c.new_path(); c.move_to(xx-240,1660); c.curve_to(xx,1650,xx+120,1580,xx+190,1500); c.line_to(xx+190,1660); c.close_path(); fs(c,'#c07040',7)
    rider(c,500,1650-b-rmp*70,-.35*rmp,t,sc/60,dict(look=(.9,.3),mk='open' if t>23.1 else 'wob',mo=1+.15*math.sin(t*25),pup=.3,brow=(-.42,-18),ear=.5+.35*math.sin(t*38)),k=dict(look=(.9,.2),rot=-.18,mk='open',mo=1.1+.2*math.sin(t*28),pup=.3,brow=(-.4,-14),hl=(-34,-8),hr=(34,-8),tstretch=((-10,-50),(-120,-60),(-190,-120+20*math.sin(t*30)),(-300,-130+34*math.sin(t*26)))),shadow=b<8)
    c.restore(); speed(c,t,26); c.restore()
    if 22.75<t<23.9: text(c,'UH-OH...',540,430,150,'#ffffff',rot=.05,sc=back((t-22.75)/.2)*(1-ss((t-23.7)/.2)))
    if 24.1<t<26.9: text(c,'TOO FAAAST!',540,420,142,'#ff6b4a',rot=-.05+.03*math.sin(t*40),sc=back((t-24.1)/.2)*(1-ss((t-26.7)/.2))*(1+.05*math.sin(t*30)))
def chute(c,x,y,o,t):
    c.save(); c.translate(x,y); w=430*o; h=300*o
    for k in(-1,-.5,0,.5,1): c.move_to(0,430); c.line_to(k*w*.95,0)
    rgb(c,OUT); c.set_line_width(6); c.stroke()
    c.new_path(); c.move_to(-w,0); c.curve_to(-w*.95,-h*1.35,w*.95,-h*1.35,w,0)
    for i in range(4): c.curve_to(w-i*w/2-w*.12,-46*o,w-i*w/2-w*.38,-46*o,w-(i+1)*w/2,0)
    c.close_path(); fs(c,'#ff8a2b',8)
    for k in(-.5,0,.5): c.new_path(); c.move_to(k*w,-4); c.curve_to(k*w*1.02,-h*.5,k*w*.7,-h*.85,0,-h); rgb(c,'#ffb85c'); c.set_line_width(10); c.stroke()
    c.restore()
def s7(c,t): # 27.3-32
    y=kf(t,(27.3,-60),(28.3,-560)) if t<28.3 else(-560+(6*math.sin(t*30) if t<28.9 else 0) if t<28.9 else(-560+520*((t-28.9)/.6)**2 if t<29.5 else kf(t,(29.5,-40),(32.0,1640))))
    x=kf(t,(27.3,300),(28.3,540)) if t<29.5 else 540+90*math.sin((t-29.5)*2.5)*(1-ss((t-31.2)/.8)); o=back((t-29.4)/.3) if t>29.4 else 0; cy=kf(t,(27.3,-560),(28.9,-760),(29.5,-560),(32,1140)) 
    rot=kf(t,(27.3,-.4),(28.3,0)) if t<29.5 else .12*math.sin((t-29.5)*2.5+1.2)*(1-ss((t-31.4)/.5))
    c.save(); cam(c,540,cy,.92); park(c,t,bushx=None); 
    if o>0: c.save(); c.translate(x,y); c.rotate(rot); chute(c,-24,-88-430*1.0-420-330,o,t) if False else chute(c,-24,-1010,o,t); c.restore()
    fl=28.9<t<29.5; sad=28.3<=t<28.9
    rider(c,x,y,rot,t,t*7,dict(look=(.1,.95) if sad else((.7,.2) if t<28.3 else((.1,.9) if fl else(.2,-.6 if t<30.4 else .3))),mk='wob' if sad else('open' if t<29.5 else 'grin'),mo=1.2,pup=.32 if t<29.6 else .52,brow=(-.4,-16) if t<29.6 else(0,-10),ear=1.0 if fl else .2*math.sin(t*6)),
        k=dict(look=(.1,.95) if sad else((0,.9) if t<29.6 else(.2,-.6)),mk='flat' if sad else('open' if t<29.5 else 'grin'),mo=1.1,pup=.32 if t<29.6 else .55,brow=(-.3,-12),hl=(-95,-215) if not sad else(-40,-20),hr=(95,-215) if not sad else(40,-20),chy=0) if False else dict(look=(.1,.95) if sad else((0,.9) if t<29.6 else(.2,-.6)),mk='flat' if sad else('open' if t<29.5 else 'grin'),mo=1.1,pup=.32 if t<29.6 else .55,brow=(-.3,-12),hl=(-95,-215) if not sad else(-40,-20),hr=(95,-215) if not sad else(40,-20)),shadow=False,chy=-70*ss((t-28.95)/.4) if fl else 0)
    c.restore()
    if 28.35<t<28.9: text(c,'GULP!',540,1640,150,'#ffffff',rot=.04,sc=back((t-28.35)/.15))
    if 29.45<t<30.6: text(c,'FWUMP!',540,1640,185,'#ffd23f',rot=-.05,sc=back((t-29.45)/.15)*(1-ss((t-30.4)/.2)))
def s8(c,t): # 32-41
    st=32.75; q=cl((t-32)/(st-32)); x=lerp(540-240,400,1-(1-q)**2) if False else lerp(540,400,0); 
    x=lerp(230,400,1-(1-q)**2); z=kf(t,(32,.92),(34,1.0),(36.0,1.0),(36.5,1.7),(37.5,1.7),(37.9,1.0),(39.3,1.0)); cx=kf(t,(36.0,540),(36.5,800),(37.5,800),(37.9,540),(39.4,540),(40.2,430)); cy=kf(t,(36.0,1140),(36.5,1480),(37.5,1480),(37.9,1140))
    c.save(); cam(c,cx,cy,z,14*(1-q),t); park(c,t,bushx=None)
    brk=t<st; phew=st<=t<33.9; joy=33.9<=t<36.2; sh=t>=37.9
    dn=t>=33.9
    if brk:
        for i in range(6): v=(t*4+i/6)%1; el(c,x-190-v*140,1640-v*50,34*(1-v)+3,26*(1-v)+3); rgb(c,'#fff4dc',.9*(1-v*.5)); c.fill()
    if not dn: rider(c,x,1640,.13*(1-q) if brk else -.0,t,0 if t>st else q*3,dict(look=(.95,.6),mk='teeth' if brk else 'open',mo=.5,pup=.36 if brk else .5,brow=(-.35,-12),sq=.0),k=dict(look=(.8,.8),mk='teeth' if brk else 'open',mo=.5,brow=(-.3,-10),hl=(-40,-20),hr=(40,-20),rot=.2*(1-q)))
    else:
        hop=abs(math.sin(t*8))*60 if joy else 0; w=cl((t-37.9)/.1)
        lk=(.95,.5) if not joy else(.7,-.1); amz=t>=36.6; dirx=(.95,.4)
        bike(c,300,1720,.8) if False else None
        hh=t>39.0
        G(c,280,1560-hop,t,look=dirx if amz else lk,ek='happy' if joy or hh else '',mk='open' if amz and not hh else 'grin',mo=1.2,pup=.32 if amz and not hh else .52,brow=(0,-20) if amz else(0,-10),ear=.6*math.sin(t*16) if joy or hh else 0,sq=.05*math.sin(t*24) if hh else 0)
        K(c,590,1575-hop*1.1,t,look=dirx if amz else(-.5,-.2),ek='happy' if joy or hh else '',mk='open' if amz and not hh else 'grin',mo=1.1,pup=.32 if amz and not hh else .55,brow=(0,-14) if amz else(0,-6),hl=(-95,-215) if joy or amz else(-60,-80),hr=(95,-215) if joy or amz else(60,-80),sq=-.05*math.sin(t*24) if hh else 0)
        bike(c,330,1770,.8)
        if joy:
            R=random.Random(3)
            for i in range(26): v=((t-33.9)*.55+R.random())%1; xx=R.uniform(0,1080); c.save(); c.translate(xx+30*math.sin(v*9+i),350+v*1300); c.rotate(v*12+i); c.rectangle(-13,-8,26,16); rgb(c,['#ff4458','#ffd23f','#7fe3ff','#b58bff'][i%4]); c.fill(); c.restore()
    bk=back((t-36.75)/.3) if t>36.75 else 0; go=max(0,t-37.35); sx=800+(go**2)*900 if go>0 else 800+4*(t-32)
    if sx<1500:
        c.save(); c.translate(sx,1700); c.rotate(-.35*ss(go/.25)*(go<.8)); snail(c,0,0,1.15,t,max(0,bk)); c.restore()
        if go>0:
            for i in range(5): v=(t*4+i/5)%1; el(c,sx-90-v*120,1695-v*30,20*(1-v)+2,15*(1-v)+2); rgb(c,'#fff4dc',.9); c.fill()
    c.restore()
    if brk or t<33.2: text(c,'SKREEEE!',540,440,165,'#ff6b4a',rot=-.05+.02*math.sin(t*40),sc=back((t-32.05)/.15)*(1-ss((t-33.0)/.2)))
    if 33.35<t<33.95: text(c,'PHEW!',760,960,120,'#ffffff',rot=.05,sc=back((t-33.35)/.15))
    if joy: text(c,'YOU DID IT!',540,460,155,'#ffd23f',rot=-.04+.02*math.sin(t*10),sc=back((t-33.95)/.2)*(1-ss((t-35.95)/.2)))
    if 36.8<t<37.8: text(c,'RING RING!',540,380,140,'#7fe3ff',rot=.05*math.sin(t*36),sc=back((t-36.8)/.15)*(1-ss((t-37.6)/.2)))
    if t>39.7:
        q=ss((t-39.7)/.6); r=lerp(1700,490,q); c.save(); c.rectangle(0,0,W,H); c.new_sub_path(); c.arc(540,1150,r,0,2*PI); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgb(c,'#2b1740'); c.fill(); c.restore()
        if t>40.0: text(c,'LADDOO GANG',540,500,122,'#ffd23f',rot=-.03,sc=back((t-40.0)/.25))
ep1.BREAKS=[0,4.8,11.3,14.5,17.8,22.4,27.3,32.0,41.2]; ep1.SC=[s1,s2,s3,s4,s5,s6,s7,s8]
def frame(t,scale=1):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,int(W*scale),int(H*scale)); c=cairo.Context(s); c.scale(scale,scale); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    i=max(k for k in range(len(ep1.SC)) if t>=ep1.BREAKS[k]-1e-6); ep1.SC[i](c,t); return s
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

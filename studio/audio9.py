import os
D=43.6
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audio5.py')).read(); exec(_s.split('# 1 title')[0].replace('D=43.0','D=43.6'))
def pip(ns,t0,st=.08,g=.28,lead=marim): [put(mus,t0+i*st,lead(m,.6),g) for i,m in enumerate(ns)]
def wob(t0,d,g=.2,p=190,dep=90,r=2.39,env=None): # jelly wobble
    q=T(d); e=np.sin(np.pi*q/d)**.6 if env is None else env(q); put(fx,t0,sweep(p+dep*np.sin(2*np.pi*r*2*q),e,(1,.55,.25,.1)),g)
def bigboing(t0,g=.5,p=150): q=T(.7); put(fx,t0,sweep(p+260*np.exp(-q*3)*np.abs(np.sin(2*np.pi*7*q))+260*q,np.exp(-q*4.2),(1,.5,.2)),g); thump(t0,.55); plip(t0+.03,.3,420)
def oom(t0,t1,bpm,chs,mel,g=.16): # tuba-like bounce: comic waltz-march
    b=60/bpm; i=0; t=t0
    while t<t1-.03:
        ch=chs[(i//4)%len(chs)]
        if i%2==0: put(mus,t,bass((ch[0] if i%4==0 else ch[2]-12)-12,.35),g*1.0); put(mus,t,tabla(True),g*.9)
        else: [put(mus,t,pizz(m,.22),g*.42) for m in ch]; put(mus,t,shaker(),g*.7)
        m=mel[i%len(mel)]
        if m: put(mus,t,marim(m),g*1.15); put(mus,t+.004,pizz(m-12,.3),g*.5)
        t+=b/2; i+=1
WM=[72,0,76,0,79,78,79,0,81,0,77,0,72,71,72,0,74,0,77,0,83,81,79,0,76,79,84,0,79,0,0,0]
HM=[84,0,79,81,79,76,72,0,81,81,84,0,81,77,79,0,83,0,79,83,86,83,79,0,84,88,86,83,84,0,0,0]
# 1
pip((72,76,79,84),.05,.09,.24,bell); oom(.45,2.0,120,[C,F_],WM); nz(.9,.4,800,3000,.12); whoosh(1.5,.35,400,1100,.18)
for i in range(6): put(mus,2.12+i*.1,tabla(i%2==0),.2+.05*i)
nz(2.45,.3,800,3000,.16); plip(2.75,.7,380); thump(2.75,.4); whoosh(2.77,.4,300,900,.18); wob(2.85,1.0,.2,env=lambda q:np.exp(-q*2.2))
pip((79,84,88,91),2.9,.07,.26,bell); V(3.0,.6,380,560,AA,.3,15); V(3.05,.6,1000,1300,EE,.2,15)
whoosh(3.75,.2,700,300,.12); oom(3.9,4.75,150,[G],HM,.15)
for k in range(3): V(4.05+k*.13,.3,420+90*k,520+90*k,AA,.18)
# 2
oom(5.0,8.7,118,[C,F_,G,C],WM,.17)
for i,tt in enumerate((5.0,5.4,5.8,6.15,6.55,6.95,7.3,7.7,8.1,8.45)): thump(tt,.18); wob(tt,.38,.09+.016*i,170+8*i,40+9*i)
wob(6.9,2.4,.17,230,130); wob(7.6,1.6,.13,420,170); V(7.0,.9,380,340,AA,.2,60); V(7.75,.9,900,850,EE,.16,140)
for k in range(8): put(mus,8.0+k*.14,bell(79+(k%2)*3,.4),.06)
nz(9.3,.55,2500,9000,.5,lambda q:np.exp(-((q-.12)/.18)**2)); put(mus,10.05,pizz(60,.6),.25); put(mus,10.3,pizz(64,.6),.25)
# 3
for i,m in enumerate((91,88,86,84,83,79,76,74,72,71)): put(mus,10.95+i*.155,bell(m,.9),.09)
nz(10.9,1.6,1500,5000,.05); put(fx,12.52,marim(96,.2),.35)
q=T(.55); put(fx,13.15,sweep(260-60*q/.55,np.sin(np.pi*q/.55),(1,.5,.2)),.28); wob(13.3,1.0,.26,200,120); V(13.2,1.0,360,620,OO,.36,25); V(13.3,.95,900,1300,EE,.22,40)
q=T(.5); put(fx,14.3,sweep(700-560*(q/.5)**.6,np.exp(-q*4),(1,.6,.3)),.45); nz(14.3,.3,300,2500,.5,lambda q:np.exp(-q*10)); thump(14.45,.5)
for k in range(5): plip(14.65+k*.13,.14,350+90*(k%3))
for k in range(4): nz(15.0+k*.15,.07,900,4500,.3,lambda q:np.exp(-q*40))
V(15.2,.45,850,1100,EE,.2,8); pip((76,79,84),15.2,.08,.16,bell); wob(15.5,.4,.2,160,60)
plip(15.9,.9,350); thump(15.9,.7); whoosh(15.92,.5,500,1500,.18); V(15.95,.45,950,1350,AA,.24); boing(16.52,.25); pip((79,84,88),16.6,.07,.18)
# 4
oom(17.0,18.0,160,[C,G],HM,.16); put(fx,18.0,tabla(True),.8); thump(18.0,.6); whoosh(18.02,.7,300,1500,.24); V(18.05,.65,420,700,AA,.34,15); V(18.1,.6,1000,1350,EE,.24,15)
oom(18.75,22.6,152,[C,Am,F_,G],HM,.17)
for i,b in enumerate((19.15,19.95,20.75,21.55,22.35)): bigboing(b,.42,140+18*i)
for i in range(22): thump(18.8+i*.172,.1)
for tt in(19.4,20.9): V(tt,.4,400,560,AA,.2,20); V(tt+.35,.35,1000,1250,EE,.15,20)
# 5
whoosh(22.7,.5,900,200,.2); thump(23.25,1.1); nz(23.25,.4,200,3500,.9,lambda q:np.exp(-q*11)); plip(23.33,.4,250); V(23.4,.5,480,330,OO,.28)
put(mus,23.8,pizz(55,.7),.25); put(mus,24.05,pizz(54,.7),.25)
bigboing(24.35,.6,170); wob(24.4,.8,.24,260,140,env=lambda q:np.exp(-q*2.5)); pip((72,76,79,84),24.4,.06,.22)
oom(25.05,28.6,160,[C,F_,G,C],HM,.19)
for i,b in enumerate((25.05,25.8,26.55,27.3,28.05)): bigboing(b,.42,150+15*i); boing(b+.25,.2,330); i and boing(b+.4,.15,430)
for tt in(25.75,26.5,27.25,28.0): V(tt+.05,.55,430,760,EE,.2,10); V(tt+.2,.5,900,1450,EE,.15,10)
# 6
for i,tt in enumerate((29.2,29.6,30.0)): put(mus,tt,bell(76+4*i,1),.28); put(fx,tt,tabla(False),.5)
for k in range(12): put(mus,28.75+k*.13,tabla(k%2==0),.1+.012*k)
pip((79,84,88,91,96),30.4,.06,.24,bell); [put(mus,30.45,pizz(m,.9),.2) for m in(48,60,64,67,72)]; oom(30.6,34.4,140,[C,F_,G,C],HM,.16)
nz(30.5,2.0,1200,6000,.16,lambda q:(.6+.4*rng.random(len(q)))*np.sin(np.pi*q/2.0)); V(30.5,.7,380,560,AA,.28,20); V(30.55,.7,1000,1300,EE,.2)
# 7
pip((84,88,91,96),32.95,.07,.2,bell); V(33.1,.6,420,560,AA,.24)
wob(34.7,1.35,.26,240,130); put(mus,34.72,pizz(51,.8),.3); V(35.0,.4,340,470,OO,.26); put(mus,35.85,pizz(60,.5),.25); put(mus,36.0,pizz(67,.5),.25)
q=T(.8); put(fx,36.15,sweep(220+900*(q/.8)**2+50*np.sin(2*np.pi*13*q),np.sin(np.pi*q/.8)**.5,(1,.5,.2)),.3); nz(36.15,.8,600,3500,.4,lambda q:.5+.5*np.sin(2*np.pi*11*q))
plip(37.0,.6,260); thump(37.03,.6); put(mus,37.45,pizz(48,.8),.25); put(mus,37.7,pizz(47,.8),.25)
wob(38.0,1.3,.26,170,90); V(38.3,.6,420,320,OO,.24,40); wob(39.2,3.0,.17,300,150); wob(39.9,2.6,.11,480,200)
oom(39.7,42.0,150,[C,F_,G,C],WM,.15)
for k in range(10): V(39.9+k*.17,.13,390+70*(k%2),370,AA,.24); V(39.98+k*.17,.13,1030+160*(k%2),1050,EE,.14)
pip((84,88,91,96),42.1,.07,.16,bell); [put(mus,42.25,pizz(m,.9),.2) for m in(48,60,64,67,72)]; boing(42.65,.25,300)
exec('r=T(.5); ir='+_s.split('r=T(.5); ir=')[1])

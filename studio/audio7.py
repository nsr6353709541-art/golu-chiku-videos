import os
D=43.6
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audio5.py')).read(); exec(_s.split('# 1 title')[0].replace('D=43.0','D=43.6'))
def crunch(t0,g=.8):
    for k in range(3): nz(t0+k*.13,.1,900,6000,g*(1-.2*k),lambda q:np.exp(-q*38)); put(fx,t0+k*.13,tabla(False),.25)
def pip(ns,t0,st=.08,g=.28,lead=marim): [put(mus,t0+i*st,lead(m,.6),g) for i,m in enumerate(ns)]
def giggle(t0,n=4,g=.2): [V(t0+k*.13,.11,950+150*(k%2),1050,EE,g) for k in range(n)]
def burp(t0,d=.75,g=.7): q=T(d); put(fx,t0,voice(95+35*np.sin(np.pi*q/d)+9*np.sin(2*np.pi*23*q),AA,br=.15),g); thump(t0,.35)
def crick(t0,t1,g=.035):
    while t0<t1:
        for k in range(3): q=T(.05); put(fx,t0+k*.075,np.sin(2*np.pi*4300*q)*np.exp(-q*50),g)
        t0+=1.05
def sneak(t0,t1,notes=(48,0,51,0,53,51,48,47),st=.21,g=.26):
    i=0
    while t0<t1:
        m=notes[i%len(notes)]
        if m: put(mus,t0,pizz(m,.35),g); put(mus,t0,pizz(m+12,.25),g*.4)
        if i%2: put(mus,t0,shaker(),.09)
        t0+=st; i+=1
M7=[72,0,76,79,0,76,81,79,77,0,81,84,0,81,79,0,74,77,0,83,81,0,79,77,76,79,84,0,79,0,0,0]
MD=[81,0,81,84,0,81,79,76,77,0,77,81,0,77,76,72,79,0,79,83,0,79,86,83,84,81,79,76,81,0,81,0]
Dm=(62,65,69)
crick(0,12); crick(28.9,34); crick(37.2,42)
# 1
pip((69,72,76,81,84),.05,.08,.26); loop(.45,2.2,126,[Am,F_],M7,g=.13); whoosh(1.5,.35,400,1100,.18)
loop(2.2,5.0,132,[C,F_,G,C],M7,g=.15); V(2.35,.35,300,420,OO,.36); V(2.7,.5,430,340,OO,.36,10); V(2.75,.5,950,1250,EE,.2)
[boing(3.6+k*.35,.12,260) for k in range(3)]; V(3.7,.5,360,520,AA,.3,20); pip((79,83,86),4.66,.1,.22,bell)
# 2
V(5.65,.5,260,360,OO,.3,8); sneak(5.3,6.9); giggle(6.35,3,.12); whoosh(6.55,.4,250,600,.13); crunch(7.0)
V(7.5,.4,320,480,AA,.36); boing(7.5,.16,300); sneak(8.0,9.7); V(8.0,.35,900,1050,OO,.22); whoosh(8.72,.32,400,900,.14); plip(9.05,.3)
whoosh(9.4,.4,250,600,.13); crunch(9.85); V(10.0,.4,900,1350,EE,.28); V(10.3,.45,320,460,AA,.32); giggle(10.6,3,.16)
[put(mus,11.0+k*.12,tabla(False),.25) for k in range(3)]; burp(11.35)
# 3
sneak(12.2,14.0,(45,0,48,0,50,0,51,0)); whoosh(12.6,.25,350,700,.14); boing(13.1,.15,260); whoosh(13.55,.25,250,500,.14); V(12.4,.6,230,280,OO,.28,6)
loop(14.05,14.95,150,[C,G],MD,g=.17); [V(14.12+k*.26,.2,500+90*k,520+90*k,AA,.26) for k in range(3)]
put(mus,14.97,pizz(43,.5),.4); nz(14.95,.08,1000,5000,.4,lambda q:np.exp(-q*40)); plip(15.1,.15)
loop(15.45,16.4,150,[F_,G],MD,g=.17); q=T(.8); put(fx,15.6,sweep(500+700*np.sin(np.pi*q/.8),np.sin(np.pi*q/.8),(1,.2)),.22); V(15.65,.6,800,1200,EE,.2)
put(mus,16.45,pizz(43,.5),.45); nz(16.45,.08,1000,5000,.4,lambda q:np.exp(-q*40)); V(16.55,.25,420,560,AA,.42); V(16.85,.5,560,400,AA,.4,10); pip((76,79,84,88),16.55,.06)
# 4 disco dance
loop(17.8,22.7,153,[Am,F_,Dm,G],MD,g=.2); loop(22.7,24.0,214,[Am,G],MD,g=.2)
for i in range(16): put(mus,17.8+i*60/153*.996,tabla(True),.5) if i<12 else None
for i in range(int(4.9/.392)): nz(17.8+i*.392+.196,.09,1500,8000,.22,lambda q:np.exp(-q*30))
V(18.0,.6,420,560,AA,.24); [V(19.1+k*.39,.2,380+40*k,480,AA,.26) for k in range(3)]; whoosh(20.45,.7,400,1500,.22); V(20.6,.8,850,1200,AA,.2,20); boing(21.15,.25,250); V(21.95,.3,400,500,AA,.26); [V(22.9+k*.28,.18,520,430,AA,.24) for k in range(4)]
# 5
put(mus,24.0,pizz(43,.5),.4); V(24.2,.45,360,520,AA,.42,15); [put(mus,24.05+k*.09,tabla(k%2==0),.3) for k in range(7)]; whoosh(24.65,.5,350,1100,.25)
thump(25.15,1.0); nz(25.15,.7,200,3500,.6,lambda q:np.exp(-q*6)); boing(25.25,.22,180)
loop(25.5,28.25,184,[Am,Dm,G,C],M,g=.17); [V(25.6+k*.62,.4,380+30*k,480,OO,.28,25) for k in range(4)]; [V(25.75+k*.62,.35,1000,1250,EE,.17) for k in range(4)]
thump(28.45,1.0); nz(28.45,.8,200,3000,.55,lambda q:np.exp(-q*5)); [nz(t_,.05,2000,8000,.25,lambda q:np.exp(-q*50)) for t_ in(28.95,29.05,29.15)]; q=T(.6); put(fx,29.15,sweep(700-450*q/.6,np.exp(-q*4),(1,.2)),.18)
# 6
V(30.1,.35,320,300,OO,.3); V(30.45,.45,300,230,OO,.3,8); [plip(t_,.12,900) for t_ in(30.35,30.55)]
pip((60,64,67,72,76,79,84,88,91),31.0,.12,.17,bell); whoosh(31.0,1.0,250,700,.12)
for i,m in enumerate((76,74,72,69,0,72,71,67)): m and put(mus,32.0+i*.17,bell(m,1.2),.17)
[put(mus,31.9+i*.7,bass(m,.9),.16) for i,m in enumerate((45,41,43))]; V(32.35,.7,300,240,OO,.26,8); whoosh(33.6,.5,900,500,.14); pip((79,84,88,91),33.85,.07,.2,bell); plip(34.1,.35); V(34.15,.45,300,420,OO,.34,8)
loop(34.6,37.1,153,[C,F_,G,C],M7,g=.19); V(34.75,.6,380,540,AA,.32,20); V(34.8,.6,1000,1250,EE,.2); giggle(35.8,5,.15); V(36.2,.4,400,520,AA,.25)
# 7
for i,m in enumerate((84,79,76,72,0,79,76,72,67)): m and put(mus,37.25+i*.16,bell(m,1.2),.13)
q=T(.7); [put(fx,37.7+k*1.25,fade(bp(rng.standard_normal(len(q)),120,700)*np.sin(np.pi*q/.7)*(.6+.4*np.sin(2*np.pi*26*q))),.35) for k in range(2)]
sneak(38.55,39.8,(48,51,53,54,56,57),.2); giggle(38.65,3,.13); whoosh(39.35,.4,250,600,.13); crunch(39.85); put(mus,40.4,pizz(55,.4),.3); put(mus,40.65,pizz(54,.4),.3); boing(40.4,.1,340)
burp(41.0,.85,.8); [V(41.6+k*.16,.13,380+70*(k%2),370,AA,.3) for k in range(5)]; giggle(41.62,6,.17)
pip((84,88,91,96),42.0,.07,.14,bell); [put(mus,42.35,pizz(m,.8),.2) for m in(48,60,64,67,72)]; put(mus,42.4,bell(96,1),.12)
_e='r=T(.5); ir='+_s.split('r=T(.5); ir=')[1].replace('range(0,43,2)','range(0,42,2)'); exec(_e)

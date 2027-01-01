import os
D=45.0
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audio5.py')).read(); exec(_s.split('# 1 title')[0].replace('D=43.0','D=45.0'))
def pip(ns,t0,st=.08,g=.28,lead=marim): [put(mus,t0+i*st,lead(m,.6),g) for i,m in enumerate(ns)]
def V2(t0,d,F,fa,fb,g,br=.03): # one syllable, pitch curve F(u), formants gliding fa->fb
    q=T(d); u=q/d; f0=F(u); e=np.clip(q/.03,0,1)*np.clip((d-q)/.07,0,1); put(fx,t0,(voice(f0,fa,br=br)*(1-u)+voice(f0,fb,br=br)*u)*e,g)
LA=((700,1),(1150,.7),(2600,.3))
def up_(fm,k): return tuple((a*k,b) for a,b in fm)
# who: 'g' Laddoo, 'k' Phudki, 'p' the parrot (high, raspy, squeaky)
WHO=dict(g=(210,1.0,.34,0),k=(430,1.25,.27,0),p=(720,1.45,.26,1))
def say(t0,syl,who='g',g=1,pit=1,sp=1):
    b,k,a,ras=WHO[who]
    for off,d,p0,p1,fa,fb in syl:
        F=lambda u:b*pit*(p0+(p1-p0)*u)*(1+(.05*np.sin(2*np.pi*34*u*d) if ras else .02*np.sin(2*np.pi*6*u*d)))
        V2(t0+off*sp,d*sp,F,up_(fa,k),up_(fb,k),a*g,.14 if ras else .03)
    if ras: nz(t0,.05,2500,7000,.14*g)
HELLO=[(0,.17,1,1.15,EE,AA),(.19,.34,1.5,.95,LA,OO)]; HELLOQ=[(0,.17,1,1.05,EE,AA),(.19,.38,1.1,1.75,LA,OO)]
HEE=[(i*.17,.12,1.5-.08*i,1.3-.08*i,EE,EE) for i in range(4)]
ONE=[(0,.34,1.0,1.25,OO,AA)]; TWO=[(0,.34,1.15,1.35,EE,OO)]; THREE=[(0,.38,1.3,1.65,EE,EE)]; READY=[(0,.17,1.4,1.5,EE,AA),(.19,.3,1.2,1.7,AA,EE)]
FOUND=[(0,.28,1.1,1.5,AA,OO),(.32,.4,1.7,1.25,EE,OO)]; PHU=[(0,.2,1.2,1.1,OO,OO),(.24,.34,1.2,1.9,EE,EE)]
GANG=[(0,.15,1.2,1.3,AA,AA),(.17,.16,1.3,1.1,OO,OO),(.37,.3,1.5,1.0,AA,AA)]; AAH=[(0,.5,1.0,1.5,AA,AA)]; AAAH=[(0,.62,1.2,2.1,AA,AA)]
def flap(t0,n=5): [nz(t0+i*.075,.06,300,1600,.3,lambda q:np.exp(-q*40)) for i in range(n)]
def baz(t0,t1,bpm,mel,g=.15,lead=pizz): # bazaar tune: plucked lead, tabla, shaker
    b=60/bpm; i=0; t=t0; CH=[(62,66,69),(62,66,69),(67,71,74),(69,73,76)]
    while t<t1-.03:
        ch=CH[(i//8)%4]
        if i%4==0: put(mus,t,bass(ch[0]-12),g*.9)
        if i%4==2: put(mus,t,bass(ch[2]-24),g*.7)
        if i%2: [put(mus,t,pizz(m,.2),g*.28) for m in ch]
        m=mel[i%len(mel)]
        if m: put(mus,t,lead(m,.45),g*1.5); put(mus,t,marim(m+12,.3),g*.45)
        put(mus,t,shaker(),g*.5)
        if i%8 in(0,3,6): put(mus,t,tabla(True),g*1.4)
        if i%8 in(2,4,5,7): put(mus,t,tabla(False),g*.7)
        t+=b/2; i+=1
BM=[74,0,78,79,81,0,79,78,74,0,81,0,79,78,76,0,79,0,83,81,79,78,79,0,81,85,88,85,81,0,0,0]
B2=[86,85,86,81,0,78,81,0,86,88,90,88,86,0,81,0,83,86,91,86,83,0,79,0,85,88,93,88,85,81,79,78]
# 1 hello
pip((74,78,81,86),.05,.09,.24,bell); baz(.45,2.35,124,BM); say(.75,[(0,.2,1,1.5,EE,EE)],'p',.8); whoosh(1.5,.35,400,1100,.18); thump(1.9,.25)
say(2.45,HELLO,'g',1.15); say(3.1,HELLO,'p',1.1); pip((81,86),3.62,.08,.16)
for a,who in((3.95,'g'),(4.55,'p')):
    if who=='g': toot(a,.2,.3); toot(a+.25,.3,.3,.06)
    else: [say(a+o,[(0,d,1.0,1.1,OO,OO)],'p',1.2) for o,d in((0,.18),(.24,.3))]
say(5.1,HEE,'g',.9); say(5.18,HEE,'k',.7); pip((86,90,93),5.1,.07,.14,bell)
# 2 counting
walk(5.9,9.0,(50,57,54,57,50,57,55,57),.19,.26)
for a,s,m in((6.0,ONE,74),(7.1,TWO,78),(8.2,THREE,81)): say(a,s,'k',1.15); say(a+.5,s,'p',1.0); put(mus,a,bell(m,.9),.2); put(mus,a+.5,bell(m+12,.7),.1)
say(9.02,READY,'k',1.2); say(9.45,READY,'p',.9,sp=.8)
# 3 melons
walk(9.85,11.4,(50,54,57,54,55,59,57,54),.19,.26); flap(10.5,6); plip(11.0,.2,500)
say(11.5,HEE,'g',.55,.9); say(12.35,HEE,'p',1.15); say(12.35+.42,HEE[:2],'p',1.0); put(mus,13.1,pizz(61,.5),.25); put(mus,13.28,pizz(60,.5),.25)
say(13.5,FOUND,'k',1.25); thump(13.5,.6); pip((74,78,81,86),13.5,.06,.2,bell)
for i in range(6): thump(13.75+i*.13,.3-.03*i); 
baz(13.9,15.55,140,B2,.13); say(14.45,FOUND,'p',1.0)
# 4 rug
walk(15.65,17.05,(50,54,57,54,55,59,57,54),.19,.26); flap(16.2,6); plip(16.7,.2,500)
def rumble(t0,d,g,p=70,who=0): q=T(d); put(fx,t0,sweep(p+p*.3*np.sin(2*np.pi*9*q)+p*.3*q/d,np.sin(np.pi*q/d)**.7*(.6+.4*np.sin(2*np.pi*17*q)),(1,.7,.5,.3)),g)
rumble(17.1,.8,.6); q=T(.85); put(fx,18.0,voice(430+120*np.sin(2*np.pi*3*q)+60*np.sign(np.sin(2*np.pi*24*q)),up_(AA,1.4),br=.15)*(.55+.45*np.sign(np.sin(2*np.pi*24*q))),.36)
say(18.5,[(0,.2,1.2,1.7,AA,AA)],'k',.9); flap(18.95,4)
q=T(1.15); put(fx,19.0,sweep(380+520*(q/1.15)+90*np.sin(2*np.pi*(5*q)),np.sin(np.pi*q/1.15)**.5,(1,.3)),.26); whoosh(19.0,1.1,300,900,.2)
for i in range(12): put(mus,19.0+i*.092,pizz([74,78,81,86][i%4]+i//4*2,.25),.2)
boing(20.15,.3); [put(mus,20.25+i*.1,bell([98,95,91,88,86][i],.7),.08) for i in range(5)]; say(20.25,FOUND,'k',1.2); say(20.75,FOUND,'p',1.0,sp=.8); say(20.7,[(0,.5,1.2,.8,OO,OO)],'g',.6)
# 5 statue
for i,m in enumerate((74,78,81,79,78,74,76,69,74)): put(mus,21.5+i*.19,pizz(m-12,.4),.22)
for i in range(18): plip(21.45+i*.125+.03*rng.random(),.07,900+300*rng.random())
flap(22.5,6); [put(mus,23.2+i*.07,bell(93+2*(i%2),.3),.07) for i in range(7)]
say(23.7,AAH,'g',1.2); say(24.2,AAH,'p',.95); say(24.65,AAAH,'g',1.35); say(25.15,AAAH,'p',1.05,sp=.85)
for k in range(16): put(mus,24.2+k*.095,tabla(k%2==0),.07+.022*k)
thump(25.75,1.3); nz(25.75,1.1,250,5500,1.0,lambda q:np.exp(-q*3.6)); V2(25.75,.75,lambda u:330-170*u,AA,OO,.6); V2(25.77,.6,lambda u:950-400*u,up_(AA,1.4),up_(OO,1.4),.36,.1); whoosh(26.0,.9,300,1500,.25)
for i in range(6): thump(25.95+i*.14,.22)
# 6 sky
baz(26.95,29.25,150,B2,.17); nz(26.9,2.4,400,1800,.14); say(27.15,[(0,.9,1.2,2.0,EE,EE)],'k',1.0); say(28.2,[(0,.7,1.5,2.2,EE,EE)],'k',.9); say(27.6,HEE,'k',.5,1.3)
q=T(.8); put(fx,29.38,sweep(1500-1100*q/.8,np.clip(q/.1,0,1)*.9,(1,.15)),.2); plip(30.15,.9,300); thump(30.17,.9); [put(fx,30.52+.11*i,marim(90-2*i,.15),.35/(i+1)) for i in range(4)]
# 7 where
put(mus,31.1,pizz(57,.7),.25); say(31.5,PHU,'g',1.2); say(32.2,PHU,'p',1.05); put(mus,32.75,pizz(62,.6),.2)
say(33.0,HEE,'k',.5); [put(fx,33.05+i*.1,marim(88,.1),.12) for i in range(6)]; flap(33.5,6); say(33.95,HEE,'p',1.15); say(34.4,HEE[:3],'p',1.0)
whoosh(34.5,.4,300,900,.2); plip(34.95,.7,400); say(35.0,[(0,.25,1.2,1.9,AA,AA)],'k',1.0); pip((74,78,81,86,90),34.98,.06,.24,bell)
baz(35.35,37.4,140,B2,.15); say(35.35,FOUND,'g',1.25); say(36.2,FOUND,'p',1.0); say(36.3,HEE,'k',.6)
# 8 copycats
[put(mus,37.6,pizz(m,.9),.2) for m in(50,62,66,69,74)]; say(37.6,[(0,.2,1,1.2,OO,OO),(.22,.5,1.3,1.8,AA,EE)],'g',1.2); say(37.63,[(0,.2,1,1.2,OO,OO),(.22,.5,1.2,1.5,AA,EE)],'k',1.0); flap(37.75,4)
put(mus,38.5,pizz(61,.6),.28); put(mus,38.68,pizz(60,.7),.28); say(39.05,HELLOQ,'g',1.15)
for i,a in enumerate((39.75,40.15,40.4,40.62,40.8,40.95,41.08,41.2,41.3,41.5)): say(a,HELLO,'p',.95-.04*i,[1,.8,1.15,1.3,.9,1.4,.75,1.2,1.05,1.35][i]); plip(a,.25,500+70*i); put(mus,a,bell(74+[0,4,7,9,12,14,16,19,21,24][i],.6),.14)
baz(41.9,43.0,160,B2,.19); [say(42.0+.03*i,HELLO,'p',.6,p) for i,p in enumerate((1,.8,1.25,1.5))]; say(42.5,HEE,'g',.7); say(42.5,HEE,'k',.6)
pip((86,90,93,98),42.95,.07,.16,bell); [put(mus,43.05,pizz(m,.9),.22) for m in(50,62,66,69,74)]; plip(43.45,.4,500); say(43.6,GANG,'p',1.25); boing(44.3,.2,300)
exec('r=T(.5); ir='+_s.split('r=T(.5); ir=')[1].replace('range(0,43,2)','range(0,45,2)'))

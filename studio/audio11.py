import os
D=45.0
_d=os.path.dirname(os.path.abspath(__file__)); _t=open(os.path.join(_d,'audio10.py')).read(); _s=open(os.path.join(_d,'audio5.py')).read()
exec(_s.split('# 1 title')[0].replace('D=43.0','D=45.0')); exec(_t[_t.index('def pip'):_t.index('# 1 hello')])
WHO['l']=(150,.88,.5,0) # the lift: deep jolly voice
def giggle(t0,n=4,g=1,st=.16,p=1.5,up=0): say(t0,[(i*st,st*.75,p+up*i-.05*i,p*.78+up*i,AA if i%2 else EE,AA) for i in range(n)],'l',g)
def ha(t0,t1,g=1,st=.19,p=1.3):
    i=0
    while t0+i*st<t1: giggle(t0+i*st,1,g,st,p+.18*(i%3)); i+=1
def ding(t0,g=.34): put(fx,t0,bell(88,1.5),g); put(fx,t0+.02,bell(95,1.2),g*.5)
def door(t0,g=.16): whoosh(t0,.28,260,520,g); nz(t0,.28,800,3000,g*.8)
def clang(t0,g=.5): thump(t0,g); put(fx,t0,tabla(False),.5); put(fx,t0,marim(50,.2),.5)
def rum(t0,d,g,p=70): q=T(d); put(fx,t0,sweep(p+p*.3*np.sin(2*np.pi*9*q)+p*.3*q/d,np.sin(np.pi*q/d)**.7*(.6+.4*np.sin(2*np.pi*17*q)),(1,.7,.5,.3)),g)
def whizz(t0,t1,a=200,b=900,g=.14): d=t1-t0; q=T(d); put(fx,t0,sweep(a+(b-a)*(q/d)+40*np.sin(2*np.pi*13*q),np.clip(q/.1,0,1)*np.clip((d-q)/.1,0,1),(1,.3)),g); nz(t0,d,300,1800,g*1.6)
M1=[72,0,76,79,84,0,79,76,77,0,81,84,86,84,81,0,79,0,83,86,88,86,83,79,84,0,79,76,72,0,0,0]
M2=[84,88,91,88,84,88,91,96,86,89,93,89,91,95,98,95]
SNK=(48,51,55,54,53,51,50,48)
# 1 title, hungry, ding
giggle(.3,5,1.0); pip((72,76,79,84,88),.05,.07,.18,bell); loop(1.5,2.75,138,[C,F_,G],M1,g=.13); whoosh(1.5,.35,400,1100,.14)
rum(2.8,.9,.55); say(3.25,AAH,'g',.7); ding(3.9); door(4.05); walk(4.35,4.95,(60,64,67,72),.15,.26)
# 2 pressing five
pip((67,71),5.2,.12,.2); whoosh(5.6,.5,300,700,.1); plip(6.2,.4,600); giggle(6.35,5,1.15); put(mus,7.3,pizz(61,.6),.28); put(mus,7.5,pizz(66,.6),.28); whoosh(7.95,.3,300,700,.1)
for p in(8.3,8.55,8.8,9.05): plip(p,.36,650)
ha(8.4,9.95,1.2); door(9.5); thump(9.8,.4); boing(10.0,.25,160); whoosh(10.28,.35,300,1500,.25)
loop(10.6,11.9,184,[C,F_],M2,g=.13); whizz(10.6,11.9); ha(10.7,11.8,1.0,.17,1.5)
# 3 balls
ding(12.0); door(12.15); pip((72,76),12.4,.12,.2); rum(12.6,.9,.6,60); nz(12.95,1.1,200,2500,.5,lambda q:np.sin(np.pi*np.clip(q/1.1,0,1))**.6)
for i in range(26): put(fx,12.95+i*.055+.03*rng.random(),marim(62+rng.integers(0,24),.15),.2)
say(13.25,AAAH,'g',.9); say(13.1,AAAH,'k',.7)
loop(13.95,15.6,150,[C,F_,G],M1,g=.15); say(14.1,HEE,'k',.9)
for i in range(4): plip(14.25+i*.35,.25,500)
giggle(15.5,6,1.1); [put(fx,15.5+i*.07,marim(70+rng.integers(0,20),.12),.13) for i in range(18)]; door(16.3); thump(16.6,.4)
# 4 dress-up
ding(17.05,.2); door(17.2); put(mus,17.5,pizz(60,.5),.25)
for a,ns in((17.75,(72,76,79,84)),(18.95,(74,78,81,86)),(20.2,(76,80,83,88))): clang(a+.1,.7); q=T(.3); put(fx,a,sweep(600+2200*q/.3,np.exp(-q*6),(1,.3)),.16); pip(ns,a+.3,.05,.22,bell)
toot(18.15,.16,.14); toot(18.34,.4,.16)
for i,m in enumerate((72,70,69,67,72,70,69,67)): put(mus,19.3+i*.1,marim(m,.25),.28)
q=T(.25); [put(fx,a,sweep(330-90*q/.25,None,(1,.6,.4)),.2) for a in(19.35,19.7)]
put(mus,20.6,pizz(54,.5),.3); put(mus,20.78,pizz(60,.5),.3); say(21.0,AAAH,'g',1.2); say(21.03,AAAH,'k',1.0); say(21.7,HEE,'g',.9); say(21.7,HEE,'k',.9); giggle(21.75,3,.7); door(22.2)
# 5 back at one, the idea
ding(22.7); door(22.8); [put(mus,23.42+i*.17,pizz(m,.6),.32) for i,m in enumerate((60,59,55))]
rum(24.0,.85,.6); say(24.3,[(0,.6,1.3,.8,AA,OO)],'g',.7); ding(24.78,.25); pip((79,84,91),24.8,.07,.26,bell); boing(25.1,.24,260); plip(25.58,.3,400)
walk(25.65,27.4,SNK,.11,.2)
for i in range(13): q=T(.1); put(fx,25.95+i*.125,bp(rng.standard_normal(len(q)),3000,9000)*np.sin(np.pi*q/.1),.3)
giggle(26.2,2,.9); ha(26.55,27.8,1.35,.17,1.35); say(26.9,HEE,'k',.5); say(27.0,HEE,'g',.5); door(27.55); boing(27.78,.3,140); whoosh(28.0,.3,300,1500,.25)
# 6 zoom and BOING
loop(28.2,29.85,200,[Am,F_,G],M2,g=.16); whizz(28.2,29.95,250,1700,.17); ha(28.25,29.8,1.2,.15,1.7)
for i in range(9): put(mus,28.25+i*.19,bell(76+2*i,.5),.14)
thump(30.0,1.2); nz(30.0,.8,250,5000,.7,lambda q:np.exp(-q*5))
for i in range(5): boing(30.02+i*.5,.42*(1-.14*i),170+20*i)
loop(30.35,32.4,160,[C,F_,G,C],M2,g=.17); say(30.9,[(0,.8,1.2,1.9,EE,EE)],'g',.9); say(31.0,[(0,.9,1.2,1.9,EE,EE)],'k',.9); ha(31.2,32.3,.7,.19,1.5); whoosh(32.4,.5,1300,300,.22); thump(32.95,.5)
# 7 snacks and slurp
ding(33.1); door(33.25); pip((72,76,79,84,88,91),33.5,.06,.24,bell); say(33.85,HEE[:2],'k',.9); say(33.95,[(0,.3,1,1.4,AA,AA),(.34,.4,1.6,1.2,EE,AA)],'g',1.1); whoosh(34.05,.4,300,800,.14); thump(34.55,.5); loop(34.1,35.2,150,[C,G],M1,g=.15)
put(mus,35.3,pizz(53,.6),.3); put(mus,35.5,pizz(52,.7),.3)
q=T(.85); put(fx,35.9,sweep(260+900*(q/.85)**2+70*np.sin(2*np.pi*18*q),np.clip(q/.08,0,1)*np.clip((.85-q)/.05,0,1),(1,.5,.25)),.26); nz(35.9,.85,600,5000,.3)
[plip(35.98+i*.055,.2,500+45*i) for i in range(12)]; clang(36.73,1.0)
for i in range(5): nz(36.86+i*.16,.1,700,4500,.55,lambda q:np.exp(-q*30)); put(fx,36.86+i*.16,tabla(True),.45)
q=T(.55); put(fx,37.65,voice(105-30*q/.55+14*np.sign(np.sin(2*np.pi*27*q)),AA,br=.2)*(.7+.3*np.sign(np.sin(2*np.pi*27*q))),1.0); thump(37.65,.7)
# 8 sorry, cake, tickled back
rum(38.35,.7,.6); say(38.55,[(0,.45,1.5,1.0,OO,OO)],'l',1.1); [put(mus,38.5+i*.16,pizz(m,.6),.26) for i,m in enumerate((60,57,54))]
whizz(39.12,39.45,300,1900,.3); put(mus,39.6,pizz(64,.4),.2); put(mus,39.75,pizz(64,.4),.2); whoosh(39.85,.25,1500,300,.24); thump(40.05,1.0); ding(40.12); door(40.35)
pip((72,76,79,84,88,91,96),40.55,.06,.26,bell); loop(40.9,42.3,160,[C,F_,G,C],M2,g=.19); say(40.9,[(0,.2,1,1.2,OO,OO),(.22,.55,1.3,1.8,AA,EE)],'g',1.1); say(40.93,[(0,.2,1,1.2,OO,OO),(.22,.55,1.2,1.5,AA,EE)],'k',1.0); whoosh(41.3,.32,400,1000,.14)
for i in range(4): nz(41.6+i*.15,.1,700,4500,.35,lambda q:np.exp(-q*30))
giggle(42.1,2,.6,p=1.2); q=T(.3); put(fx,42.42,sweep(300+500*q/.3,np.sin(np.pi*q/.3),(1,.3)),.25)
[say(42.6+i*.42,[(j*.1,.085,1.5+.15*(j%2),1.3,EE,AA) for j in range(4)],'g',1.25) for i in range(3)]; say(43.0,HEE,'k',.7)
for i in range(10): q=T(.09); put(fx,42.55+i*.11,bp(rng.standard_normal(len(q)),3000,9000)*np.sin(np.pi*q/.09),.2)
pip((84,88,91,96),43.55,.07,.16,bell); [put(mus,43.62,pizz(m,.9),.22) for m in(48,60,64,67,72)]; giggle(43.95,4,1.0)
exec('r=T(.5); ir='+_s.split('r=T(.5); ir=')[1].replace('range(0,43,2)','range(0,45,2)'))

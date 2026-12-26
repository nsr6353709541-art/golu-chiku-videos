import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100; D=43.4; N=int(SR*D); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); rng=np.random.default_rng(1)
T=lambda d: np.arange(int(d*SR))/SR
def put(b,t,x,g=1): i=int(t*SR); x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=g*x
f=lambda m:440*2**((m-69)/12)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,fs=SR,output='sos'),x)
def fade(x,a=.005,b=.02):
    n,m=int(a*SR),int(b*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def pizz(m,d=.45,g=1):
    t=T(d); F=f(m); return g*fade(sum(np.sin(2*np.pi*F*k*t)*np.exp(-t*(7+4*k))/k for k in range(1,6)),.002)
def bell(m,d=1.4): t=T(d); F=f(m); return fade((np.sin(2*np.pi*F*t)+.4*np.sin(2*np.pi*F*2.76*t)*np.exp(-t*6)+.2*np.sin(2*np.pi*F*5.4*t)*np.exp(-t*12))*np.exp(-t*3.2),.002)
def marim(m,d=.4): t=T(d); F=f(m); return fade((np.sin(2*np.pi*F*t)+.35*np.sin(2*np.pi*4*F*t)*np.exp(-t*30))*np.exp(-t*9),.002)
def bass(m,d=.3): t=T(d); F=f(m); return fade(np.tanh(2*np.sin(2*np.pi*F*t))*np.exp(-t*7),.004)
def sweep(F,amp=None,h=(1,)):
    ph=2*np.pi*np.cumsum(F)/SR; x=sum(a*np.sin((i+1)*ph) for i,a in enumerate(h)); return fade(x*(1 if amp is None else amp),.01,.03)
def shaker(): t=T(.07); return bp(rng.standard_normal(len(t)),5000,12000)*np.exp(-t*60)
def tabla(lo=True): t=T(.25); F=(75+60*np.exp(-t*25)) if lo else (330+30*np.exp(-t*40)); return fade(np.sin(2*np.pi*np.cumsum(F)/SR)*np.exp(-t*(14 if lo else 22)),.002)
def voice(F,forms,d=None,br=.02):
    ph=np.cumsum(F)/SR; src=(ph%1)*2-1+br*rng.standard_normal(len(F)); src=lp(src,5000)
    return fade(sum(g*bp(src,c*.88,c*1.13,1) for c,g in forms),.03,.06)
AA=((750,1),(1200,.7),(2600,.3)); OO=((400,1),(850,.6),(2400,.15)); EE=((420,1),(2100,.7),(3000,.4))
def loop(t0,t1,bpm,chords,mel,g=.16,drums=True,lead=marim):
    b=60/bpm; n=int(round((t1-t0)/b*2))
    for i in range(n):
        t=t0+i*b/2; ch=chords[(i//4)%len(chords)]
        if i%4==0: put(mus,t,bass(ch[0]-12),g*.8)
        elif i%4==2: put(mus,t,bass(ch[2]-24),g*.6)
        if i%2: [put(mus,t,pizz(m,.25),g*.3) for m in ch]
        m=mel[i%len(mel)]
        if m: put(mus,t,lead(m),g*1.25)
        if drums:
            put(mus,t,shaker(),g*.5)
            if i%8 in(0,3,6): put(mus,t,tabla(True),g*1.2)
            if i%8 in(2,5,7): put(mus,t,tabla(False),g*.6)
C,F_,G,Am=(60,64,67),(65,69,72),(67,71,74),(69,72,76)
MEL=[79,0,76,79,81,79,76,0,77,0,81,84,81,77,79,0,79,83,86,0,84,83,81,79,84,0,79,76,72,0,0,0]

M=[72,76,79,0,81,79,76,72,74,77,81,0,79,77,74,0,76,79,84,0,83,81,79,76,77,74,71,74,72,0,0,0]
def nz(t0,d,a,b,g,env=None): q=T(d); put(fx,t0,fade(bp(rng.standard_normal(len(q)),a,b)*(np.sin(np.pi*q/d) if env is None else env(q))),g)
def boing(t0,g=.3,p=230): q=T(.45); put(fx,t0,sweep(p+170*np.exp(-q*5)*np.sin(2*np.pi*11*q)+120*q,np.exp(-q*6),(1,.35)),g)
def plip(t0,g=.25,p=700): q=T(.13); put(fx,t0,sweep(p+1100*(q/.13)**2,np.exp(-q*14),(1,.2)),g)
def ribbit(t0,g=.4):
    for d,p in((0,210),(.17,260)): q=T(.15); put(fx,t0+d,voice(p+60*q/.15,EE)*(.5+.5*np.sign(np.sin(2*np.pi*42*q))),g)
def thump(t0,g=.8): q=T(.6); put(fx,t0,sweep(120*np.exp(-q*5)+42,np.exp(-q*7)),g)
def V(t0,d,f0,f1,form,g,vib=0): q=T(d); put(fx,t0,voice(f0+(f1-f0)*q/d+vib*np.sin(2*np.pi*8*q),form),g)
def whoosh(t0,d,a,b,g): q=T(d); put(fx,t0,sweep(a+(b-a)*q/d,np.sin(np.pi*q/d),(1,.15)),g)
# soft rain bed
q=T(33.2); r_=bp(rng.standard_normal(len(q)),1200,7000)*np.clip(q/1.2,0,1)*np.clip((33.2-q)/.9,0,1); put(fx,3.8,r_,.055)
R=np.random.default_rng(7)
for tt in np.arange(4,36.6,.31): plip(tt+R.uniform(0,.2),.035,R.uniform(600,1400))
# 1 title
for i,m in enumerate((84,88,91,96)): put(fx,.05+i*.06,bell(m),.13)
loop(0,3.1,132,[C,F_,G,C],M); whoosh(1.5,.3,400,1100,.2); V(2.15,.5,360,460,AA,.28)
plip(3.2,.6); V(3.3,.35,330,250,OO,.4); put(mus,3.35,pizz(55,.9),.3); put(mus,3.75,pizz(51,.9),.3)
# 2 head tummy
loop(5.0,7.2,112,[Am,G],[69,0,72,0,71,0,67,0],g=.13,lead=pizz)
for k in range(4): V(5.2+k*.22,.16,300-40*(k%2),260,OO,.28,25)
whoosh(6.5,.4,500,1200,.12)
for k in range(4): boing(7.35+k*.85,.28,[300,190][k%2]); V(7.45+k*.85,.28,[360,270][k%2],[470,340][k%2],AA,.3)
loop(7.35,10.75,141,[C,G,F_,G],[84,0,83,0,72,0,71,0,86,0,84,0,74,0,72,0],g=.14)
for k in range(9): plip(7.5+k*.38,.16)
for m in(47,53,59): put(mus,10.78,pizz(m,1.0),.32)
V(10.8,.5,300,200,OO,.4)
# 3 leaf
whoosh(11.35,.45,250,900,.2)
for i,m in enumerate((67,72,76,79,84)): put(mus,11.75+i*.07,marim(m,.6),.28)
loop(12.1,13.6,140,[F_,C],M,g=.15); V(12.0,.45,340,480,AA,.32)
for k in range(14): plip(12.9+k*.16,.12,400+k*25)
for i in range(10): put(mus,13.65+i*.155,pizz(48+i,.25),.3)
q=T(1.5); w=170+60*q+14*np.sin(2*np.pi*6*q); put(fx,13.7,fade(bp(((np.cumsum(w)/SR)%1*2-1)*(.5+.5*np.sign(np.sin(2*np.pi*19*q))),400,2200)),.13); V(14.2,.9,290,380,OO,.26,22)
nz(15.2,1.3,250,5000,1.0,lambda q:np.exp(-q*3.6)); thump(15.35,.8); V(15.25,.6,420,300,AA,.3)
for k in range(8): plip(16.0+k*.09,.2*(1-k/10),900-k*50)
whoosh(15.75,.35,1200,500,.1); boing(16.12,.2,320); ribbit(16.72,.6)
# 4 tower
for i,m in enumerate((72,76,79,84)): put(mus,17.95+i*.08,bell(m,.9),.13)
V(18.0,.45,330,480,AA,.34)
loop(18.5,22.55,150,[C,C,F_,G],M,g=.14)
for i,tt in enumerate((18.5,19.25,19.95,20.6,21.2)): whoosh(tt,.33,400,1100,.13); put(fx,tt+.35,marim(60+i*4,.4),.5); boing(tt+.37,.2,200+i*45); put(fx,tt+.35,tabla(True),.6)
V(21.65,.55,400,560,AA,.34); V(21.7,.5,900,1150,EE,.2)
for i,m in enumerate((76,79,84,88)): put(mus,21.65+i*.07,marim(m,.6),.26)
whoosh(22.6,.35,600,1500,.1); put(fx,22.97,bell(100,1.6),.4)
for i in range(15): put(mus,23.3+i*.14,pizz(52+i,.22),.28); i%2 or put(mus,23.3+i*.14,tabla(True),.3)
q=T(1.6); put(fx,23.8,voice(330+140*q/1.6+45*np.sin(2*np.pi*4*q),AA),.36); put(fx,23.85,voice(950+300*q/1.6+60*np.sin(2*np.pi*5*q),EE),.18)
# 5 crash
thump(25.42,1.1); nz(25.42,.9,250,6000,.9,lambda q:np.exp(-q*5))
for k,(m,d) in enumerate(((60,.1),(67,.22),(55,.34),(72,.46),(64,.6),(79,.78))): put(fx,25.42+d,marim(m,.4),.4); put(fx,25.42+d,tabla(k%2==0),.4)
for k in range(6): put(fx,25.8+k*.14,bell(88+(k%3)*3,.5),.06)
for i,m in enumerate((69,67,64,60)): put(mus,26.75+i*.27,bell(m,1.3),.12)
whoosh(26.4,1.0,1200,500,.06); ribbit(27.5,.3)
V(27.75,.5,700,1050,AA,.26); nz(28.28,.3,1500,8000,.45,lambda q:np.exp(-q*14)); V(28.3,.3,1200,700,OO,.4)
for i,m in enumerate((64,67)): put(mus,29.2+i*.3,bell(m,1.2),.1)
# 6 ears
for i,m in enumerate((72,76)): put(mus,30.1+i*.25,bell(m,1),.12)
V(30.2,.6,260,300,OO,.3)
for m in(84,91): put(fx,30.97,bell(m,1.2),.18)
nz(31.45,.45,150,1800,.85,lambda q:np.exp(-q*8)); q=T(.4); put(fx,31.45,sweep(180*np.exp(-q*6)+70,np.exp(-q*8)),.6); boing(31.6,.22)
whoosh(32.0,.4,500,1300,.13); V(32.4,.4,850,1150,EE,.24)
loop(32.6,36.2,116,[F_,C,G,C],[81,0,84,0,79,0,76,79,83,0,86,83,84,0,0,0],g=.13,lead=bell)
for tt in(33.2,33.35,33.5,34.6,34.75): q=T(.1); put(fx,tt,sweep(2300+900*np.sin(np.pi*q/.1)),.07)
ribbit(34.2,.26); V(33.6,.7,280,330,OO,.3,8)
# 7 sun
for i,m in enumerate((60,64,67,72,76,79,84,88,91,96)): put(mus,36.25+i*.06,bell(m,1.8),.11)
loop(36.9,38.55,152,[C,F_,G],[84,88,91,88,86,89,93,89,91,95,98,95],g=.17)
V(36.95,.65,400,560,AA,.38,30); V(37.0,.65,1000,1300,EE,.22,40)
for i in range(4): put(mus,38.6+i*.13,pizz(60-i*3,.3),.25)
for k in range(8): plip(39.05+k*.17,.24,650+60*(k%3))
V(39.2,.75,330,200,OO,.42); put(mus,39.3,pizz(48,.9),.3)
put(fx,39.75,sweep(np.linspace(500,1200,int(.1*SR))),.3); whoosh(40.2,.35,500,1100,.13); V(39.85,.3,900,1150,EE,.22)
for k in range(9): plip(40.55+k*.2,.09,1100)
for i,m in enumerate((72,76,79,84,88)): put(mus,40.7+i*.06,marim(m,.6),.3)
loop(40.95,42.2,160,[F_,G,C],[81,84,88,84,83,86,91,86],g=.15)
for k in range(6): V(40.95+k*.17,.14,370+70*(k%2),370+70*(k%2),AA,.3); V(41.0+k*.17,.14,1000+160*(k%2),1050,EE,.17)
for i,m in enumerate((84,88,91,96)): put(mus,42.2+i*.07,bell(m,1),.14)
for m in(48,60,64,67,72): put(mus,42.42,pizz(m,.8),.18)
r=T(.5); ir=rng.standard_normal(len(r))*np.exp(-r*11); ir/=np.sqrt((ir**2).sum())
def finish(x,w): x=x[:N]; return x+w*fftconvolve(x,ir)[:N]
m,s=finish(mus,.18),finish(fx,.10)
mix=np.tanh((m*1.15+s*.95)*1.1); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); mix*=.89/np.abs(mix).max()
import sys
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a4.wav',SR,(mix*32767).astype(np.int16))
for i in range(0,43,2): print(i,round(20*np.log10(np.sqrt((mix[i*SR:(i+2)*SR]**2).mean())+1e-9),1),end=' | ')

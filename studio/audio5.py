import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100; D=43.0; N=int(SR*D); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); rng=np.random.default_rng(1)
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

M=[76,79,84,79,76,79,86,0,84,81,77,81,79,0,76,0,74,77,81,77,83,79,83,0,86,84,83,79,84,0,0,0]
def nz(t0,d,a,b,g,env=None): q=T(d); put(fx,t0,fade(bp(rng.standard_normal(len(q)),a,b)*(np.sin(np.pi*q/d) if env is None else env(q))),g)
def boing(t0,g=.3,p=230): q=T(.45); put(fx,t0,sweep(p+170*np.exp(-q*5)*np.sin(2*np.pi*11*q)+120*q,np.exp(-q*6),(1,.35)),g)
def plip(t0,g=.25,p=700): q=T(.13); put(fx,t0,sweep(p+1100*(q/.13)**2,np.exp(-q*14),(1,.2)),g)
def thump(t0,g=.8): q=T(.6); put(fx,t0,sweep(120*np.exp(-q*5)+42,np.exp(-q*7)),g)
def V(t0,d,f0,f1,form,g,vib=0): q=T(d); put(fx,t0,voice(f0+(f1-f0)*q/d+vib*np.sin(2*np.pi*8*q),form),g)
def whoosh(t0,d,a,b,g): q=T(d); put(fx,t0,sweep(a+(b-a)*q/d,np.sin(np.pi*q/d),(1,.15)),g)
def hic(t0,g=.75,p=300,big=1):
    whoosh(t0-.24,.22,220,420,.12)
    q=T(.17); put(fx,t0,voice(p+520*(q/.17)**.7,EE),g); put(fx,t0,sweep(p*1.2+700*(q/.17),np.exp(-q*9),(1,.4)),g*.4)
    boing(t0+.1,.26*big,180); put(fx,t0+.02,tabla(True),.7*big)
def chuff(t0,g=.3): nz(t0,.16,300,3500,g,lambda q:np.exp(-q*22))
def toot(t0,d=.35,g=.13,up=0):
    q=T(d); e=np.clip(q/.04,0,1)*np.clip((d-q)/.08,0,1)
    for k in(523,659,784): put(fx,t0,sweep(np.full(len(q),k*(1+up*.0))+up*k*q/d,e,(1,.35,.15)),g*.6)
    nz(t0,d,2000,7000,g*.35)
def walk(t0,t1,notes,step=.155,g=.28):
    for i in range(int((t1-t0)/step)): put(mus,t0+i*step,pizz(notes[i%len(notes)],.3),g)
# 1 title
toot(.08,.28); toot(.42,.55); loop(0,3.4,146,[C,F_,G,C],M,g=.14)
for i in range(6): chuff(.1+i*.22,.2)
whoosh(1.45,.35,400,1100,.18); V(2.0,.4,360,470,AA,.3)
for i,tt in enumerate((2.45,2.8,3.15)): whoosh(tt,.25,500,1000,.1); q=T(.16); put(fx,tt+.26,sweep(420-240*q/.16,np.exp(-q*8),(1,.3)),.45)
V(3.42,.3,280,340,OO,.3); hic(3.9); V(4.1,.3,900,1200,EE,.22); put(mus,4.4,pizz(51,.9),.32); put(mus,4.6,pizz(48,.9),.32)
# 2 pump
walk(5.0,7.3,[48,55,52,55,53,57,55,59]); 
for k in range(4): 
    q=T(.24); put(fx,5.35+k*.46,sweep(240+60*k+90*np.sin(2*np.pi*9*q),np.exp(-q*4),(1,.3)),.4); nz(5.5+k*.46,.12,900,2500,.18)
V(7.35,.4,330,250,AA,.3); hic(7.95,.8); nz(8.0,.9,600,7000,.5,lambda q:np.exp(-q*3)); thump(8.0,.4)
for k in range(7): plip(8.4+k*.07,.18,900-k*40)
V(8.5,.3,500,340,OO,.3)
# 3 boo
walk(8.95,9.7,[45,46,47,48,49]); 
for k in range(5): put(fx,9.22+k*.09,tabla(False),.4)
boing(9.75,.3,320); V(9.8,.55,560,420,OO,.55,20)
put(mus,10.15,pizz(60,.5),.25); put(mus,10.4,pizz(55,.8),.28); hic(11.0,.8); put(fx,11.26,marim(48,.2),.7); put(fx,11.26,tabla(True),.8); whoosh(11.05,.65,500,1300,.14); boing(11.75,.22,260)
for i,m in enumerate((64,60,57)): put(mus,11.85+i*.2,pizz(m,.6),.28)
# 4 breakdown
toot(12.75,.22); toot(13.05,.45)
for i in range(6): chuff(12.9+i*.2,.34); put(mus,12.9+i*.2,pizz(55+i,.25),.26)
nz(14.05,1.1,300,2500,.4,lambda q:np.exp(-q*3)); q=T(1.0); put(fx,14.05,sweep(500*np.exp(-q*1.8)+60,np.exp(-q*2),(1,.4)),.2); put(fx,14.55,sweep(140+30*np.sin(2*np.pi*22*T(.25)),None,(1,.5,.3)),.2)
for i,m in enumerate((67,65,64,60)): put(mus,14.5+i*.27,bell(m,1.2),.12)
# 5 push
walk(15.65,17.6,[45,48,47,50,48,51,50,53],.16)
for k in range(3): V(15.9+k*.5,.38,420,520,EE,.2,14)
for k in range(12): nz(15.7+k*.15,.06,1500,5000,.12)
V(17.3,.7,260,330,OO,.2,25); hic(18.1,.85)
for k in range(4): put(fx,18.15+k*.07,marim(50+k*2,.2),.3)
thump(18.3,.5); V(18.75,.4,360,560,AA,.32); hic(19.5,.85)
for k in range(4): put(fx,19.55+k*.07,marim(52+k*2,.2),.3)
for m in(84,91): put(fx,20.27,bell(m,1.2),.18)
for i,m in enumerate((72,76,79,84,88)): put(mus,20.35+i*.08,marim(m,.6),.28)
V(20.4,.5,800,1200,AA,.24); toot(21.0,.4)
# 6 ride: speeds up
RH=[22.3,23.2,23.95,24.55,25.05]
loop(21.65,23.2,150,[C,F_],M,g=.13); loop(23.2,25.7,176,[C,F_,G,C],M,g=.17)
for h in RH: hic(h,.75,300,.8); toot(h+.18,.2,.09)
t0=22.4
while t0<25.6: chuff(t0,.2); t0+=max(.1,.24-.045*(t0-22.4))
# 7 hill
for i in range(12): chuff(25.75+i*(.11+.012*i),.26*(1-i/16))
walk(25.75,27.0,[55,54,53,52,51,50,49,48,47],.15); V(26.5,.6,420,280,OO,.36)
q=T(.95); put(fx,27.33,sweep(180+620*(q/.95)**2,np.clip(q/.95,0,1),(1,.3)),.2)
for i in range(8): put(mus,27.35+i*.115,tabla(i%2==0),.35+.05*i)
hic(28.3,1.0,330,1.4); q=T(.6); put(fx,28.42,voice(820-200*q/.6+40*np.sin(2*np.pi*9*q),EE),.4); thump(28.32,1.0); nz(28.3,1.1,250,5000,.7,lambda q:np.exp(-q*3)); whoosh(28.4,.9,300,1700,.2)
# 8 fly
loop(28.95,31.2,132,[F_,C,G],[84,0,88,0,91,0,88,86,84,0,81,84,86,0,91,0],g=.14,lead=bell)
q=T(1.4); put(fx,28.95,voice(520+160*np.sin(np.pi*q/1.4)+30*np.sin(2*np.pi*6*q),EE),.28); V(29.0,1.2,900,1050,EE,.16,50)
whoosh(30.5,1.1,1500,400,.16)
# 9 mela
thump(31.65,1.1); nz(31.65,.5,250,5000,.7,lambda q:np.exp(-q*7)); 
for k in range(5): boing(31.72+k*.13,.2*(1-k/6),200+k*30)
q=T(.7); put(fx,31.7,sweep(2300+200*np.sin(2*np.pi*30*q),np.exp(-q*3),(1,.2)),.05); toot(32.35,.5)
loop(33.0,35.0,156,[C,F_,G,C],[84,88,91,88,86,89,93,89,91,95,98,95],g=.17)
V(33.1,.75,400,570,AA,.38,30); V(33.15,.75,1000,1300,EE,.22,40); V(33.2,.6,700,900,AA,.18,40)
for k in range(4): put(fx,35.2+k*.42,marim(72,.3),.35); put(mus,35.41+k*.42,tabla(False),.2)
for i,m in enumerate((72,76,79,84)): put(mus,36.78+i*.07,marim(m,.6),.3)
loop(37.05,38.3,156,[F_,G],MEL,g=.15); V(36.85,.6,380,520,AA,.36,20); V(36.9,.5,1000,1250,EE,.2)
def thic(h): 
    toot(h,.16,.26,.5); hic(h,.5,220,1.2); q=T(.4); put(fx,h+.12,sweep(700+500*q/.4,np.exp(-q*7),(1,.2)),.25); thump(h+.3,.5)
thic(38.9); V(39.3,.35,380,520,OO,.3); put(mus,39.5,pizz(51,.8),.3); thic(40.0); put(mus,40.6,pizz(48,.8),.3); put(mus,40.8,pizz(47,.8),.3)
for k in range(6): V(41.1+k*.16,.13,380+70*(k%2),370,AA,.3); V(41.15+k*.16,.13,1000+160*(k%2),1050,EE,.17)
for i,m in enumerate((84,88,91,96)): put(mus,41.8+i*.07,bell(m,1),.14)
toot(42.05,.3,.1)
for m in(48,60,64,67,72): put(mus,42.1,pizz(m,.8),.18)
r=T(.5); ir=rng.standard_normal(len(r))*np.exp(-r*11); ir/=np.sqrt((ir**2).sum())
def finish(x,w): x=x[:N]; return x+w*fftconvolve(x,ir)[:N]
m,s=finish(mus,.18),finish(fx,.10)
mix=np.tanh((m*1.15+s*.95)*1.1); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); mix*=.89/np.abs(mix).max()
import sys
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a5.wav',SR,(mix*32767).astype(np.int16))
for i in range(0,43,2): print(i,round(20*np.log10(np.sqrt((mix[i*SR:(i+2)*SR]**2).mean())+1e-9),1),end=' | ')

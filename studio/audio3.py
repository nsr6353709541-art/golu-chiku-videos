import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100; D=41.2; N=int(SR*D); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); rng=np.random.default_rng(1)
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

def ring(t0,g=.2):
    for b in(0,.22):
        for k in range(5): put(fx,t0+b+k*.032,bell(100+(k%2)*3,.5),g*.55)
def nz(t0,d,a,b,g,env=None): q=T(d); put(fx,t0,fade(bp(rng.standard_normal(len(q)),a,b)*(np.sin(np.pi*q/d) if env is None else env(q))),g)
def boing(t0,g=.3): q=T(.45); put(fx,t0,sweep(230+170*np.exp(-q*5)*np.sin(2*np.pi*11*q)+120*q,np.exp(-q*6),(1,.35)),g)
M=[76,0,79,84,0,83,79,76,77,0,81,84,86,0,84,81,79,83,86,0,88,86,83,79,84,0,0,79,84,0,0,0]
for i,m in enumerate((84,88,91,96)): put(fx,.05+i*.06,bell(m),.13)
ring(.45,.16); loop(0,3.0,148,[C,F_,G,C],M)
for tt in(1.6,1.8): put(fx,tt,sweep(300+500*T(.22)/.22,None,(1,.3)),.25)
q=T(.5); put(fx,3.05,sweep(1200-700*q/.5,None,(1,.1)),.12)
put(fx,3.55,marim(96,.12),.5); nz(3.55,.05,2000,9000,.6,lambda q:np.exp(-q*80)); put(mus,3.62,bell(88),.16); put(mus,3.72,bell(91),.16)
q=T(.4); put(fx,3.9,voice(330+120*np.sin(np.pi*q/.4),AA),.35)
q=T(.5); put(fx,4.95,sweep(260+700*np.sin(np.pi*q/.5)*.7,None,(1,.3)),.16)
q=T(.85); w=300+90*np.sin(2*np.pi*1.4*q)+30*np.sin(2*np.pi*9*q); cr=bp(((np.cumsum(w)/SR%1)*2-1)*(.5+.5*np.sign(np.sin(2*np.pi*38*q))),500,3000); put(fx,5.5,fade(cr),.42); put(fx,5.5,tabla(True),.8)
for i in range(18): put(mus,6.7+i*.155,pizz([48,55,51,55][i%4]+(i//8)*2,.3),.28); i%2==0 and put(mus,6.7+i*.155,marim([72,75,79,75][(i//2)%4],.2),.18)
for k in range(5): q=T(.22); put(fx,6.9+k*.5,voice(700+80*np.sin(np.pi*q/.22),OO),.24)
q=T(2.2); put(fx,7.2,sweep(520+130*np.sin(2*np.pi*1.03*q)),.05)
q=T(.7); put(fx,9.5,sweep(1300-1050*(q/.7)**1.6,None,(1,.15)),.17); put(fx,9.55,voice(300+120*q/.7,AA),.4)
q=T(.8); put(fx,10.2,sweep(110*np.exp(-q*4)+38,np.exp(-q*5)),1.0); nz(10.2,.4,200,2500,.5,lambda q:np.exp(-q*9))
for k in range(6): put(fx,10.4+k*.14,bell(88+(k%3)*3,.5),.07)
for i in range(7): put(mus,11.35+i*.155,pizz(55+i*2,.25),.32)
q=T(1.05); put(fx,11.35,voice(330+170*q/1.05+25*np.sin(2*np.pi*9*q),AA)*np.linspace(.3,1,len(q)),.45)
nz(12.45,.9,700,7000,.75,lambda q:np.exp(-q*5)); q=T(.6); put(fx,12.45,sweep(130*np.exp(-q*5)+42,np.exp(-q*7)),.8)
for k in range(9): nz(12.7+k*.12,.05,2500,6500,.16*(1-k/10),lambda q:np.exp(-q*60))
put(fx,13.15,sweep(300+500*T(.2)/.2,None,(1,.3)),.28)
for tt in(14.05,14.2,14.35): q=T(.1); put(fx,tt,sweep(2300+900*np.sin(np.pi*q/.1)),.12)
for i,m in enumerate((69,67,64,60)): put(mus,14.55+i*.22,bell(m,1.2),.12)
q=T(.55); put(fx,14.7,voice(250-60*q/.55,OO),.35)
for i,m in enumerate((64,67,71,72,76,79,83,84)): put(mus,15.45+i*.13,marim(m,.5),.2+.02*i)
for tt in(15.3,15.7): q=T(.2); put(fx,tt,voice(900+200*np.sin(np.pi*q/.2),EE),.24)
for i in range(10): put(mus,16.5+i*.125,tabla(i%2==0),.35+.04*i); put(mus,16.5+i*.125,bass(43+i//2,.12),.10)
loop(17.8,22.45,156,[C,G,F_,G],M,g=.17)
for k in range(10): put(fx,17.95+k*.16,tabla(True),.18)
q=T(.55); put(fx,19.5,sweep(350+900*np.sin(np.pi*q/.55*.6),None,(1,.3)),.16); boing(20.05,.25)
q=T(1.2); put(fx,20.25,voice(420+230*np.sin(np.pi*q/1.2),EE),.4); put(fx,20.3,voice(950+330*np.sin(np.pi*q/1.2),EE),.22); ring(21.2,.18)
for m in(47,53,59): put(mus,22.75,pizz(m,1.0),.34)
q=T(4.7); put(fx,22.6,bp(rng.standard_normal(len(q)),500,3500)*(.25+.75*q/4.7),.3)
loop(23.3,27.3,190,[Am,Am,F_,G],[81,84,88,84,81,84,88,84,79,83,86,83,79,83,86,89],g=.16)
q=T(2.7); put(fx,24.1,voice(430+170*q/2.7+45*np.sin(2*np.pi*8*q),AA),.32); put(fx,24.2,voice(1000+280*q[:-int(.1*SR)]/2.7+80*np.sin(2*np.pi*11*q[:-int(.1*SR)]),EE),.2)
for k in range(14): put(fx,23.5+k*.242,tabla(True),.3)
put(fx,27.0,tabla(True),.8); boing(27.15,.3); q=T(1.0); put(fx,27.3,sweep(350+1300*(q)**.8,np.linspace(1,.3,len(q)),(1,.12)),.17)
for tt in(28.42,28.62): q=T(.12); put(fx,tt,sweep(380-200*q/.12,None,(1,.4)),.35)
q=T(.55); put(fx,28.9,sweep(1500-900*q/.55,None,(1,.15)),.18); put(fx,28.92,voice(1100-300*q/.55,EE),.25)
nz(29.42,.5,150,1800,.95,lambda q:np.exp(-q*8)); q=T(.4); put(fx,29.42,sweep(180*np.exp(-q*6)+70,np.exp(-q*8)),.6)
WZ=[79,83,86,84,88,91,86,84,83,79]
for i in range(10): put(mus,29.75+i*.23,bell(WZ[i],1.3),.1)
for i,ch in enumerate((C,F_,G)):
    q=T(1.0)
    for m in ch: put(mus,29.7+i*.75,fade(np.sin(2*np.pi*f(m-12)*q)*np.sin(np.pi*q)),.055)
q=T(.75); sk=np.cumsum(1500-500*q/.75+90*np.sin(2*np.pi*31*q))/SR; put(fx,32.0,fade(bp((sk%1)*2-1,900,5000)*np.linspace(1,.6,len(q))),.3); nz(32.0,.8,1500,6000,.2)
put(fx,32.76,marim(72,.2),.4)
q=T(.5); put(fx,33.38,voice(420-170*q/.5,AA,br=.3)*np.exp(-q*3),.45)
for i,m in enumerate((72,76,79,84,88)): put(mus,33.9+i*.06,marim(m,.6),.3)
loop(34.05,36.15,152,[F_,G,C],[81,84,88,84,83,86,91,86,88,91,96,91],g=.17)
q=T(.7); put(fx,34.0,voice(400+140*np.sin(2*np.pi*3*q),AA),.38); put(fx,34.1,voice(1000+250*np.sin(2*np.pi*4*q),EE),.24)
nz(34.0,1.8,1500,7000,.12)
for i in range(3): put(mus,36.3+i*.15,pizz(60+i*3,.3),.22)
put(fx,36.75,sweep(np.linspace(500,1200,int(.1*SR))),.35); ring(36.95,.34)
q=T(.7); put(fx,37.35,sweep(300+1500*(q/.7)**1.4,np.linspace(1,.2,len(q)),(1,.3)),.18); nz(37.35,.6,600,3500,.25)
for m in(50,56,62): put(mus,37.95,pizz(m,1.1),.33)
q=T(.6); put(fx,38.0,voice(280+130*np.sin(np.pi*q/.6),AA),.42); put(fx,38.03,voice(900+350*np.sin(np.pi*q/.6),EE),.24)
for k in range(6): q=T(.14); put(fx,39.05+k*.17,voice(370+70*(k%2)+0*q,AA),.32); put(fx,39.1+k*.17,voice(1000+160*(k%2)+0*q,EE),.18)
loop(39.1,40.2,160,[F_,G],[81,84,88,84,83,86],g=.14)
for i,m in enumerate((84,88,91,96)): put(mus,40.2+i*.07,bell(m,1),.14)
for m in(48,60,64,67,72): put(mus,40.4,pizz(m,.8),.18)
r=T(.5); ir=rng.standard_normal(len(r))*np.exp(-r*11); ir/=np.sqrt((ir**2).sum())
def finish(x,w): x=x[:N]; return x+w*fftconvolve(x,ir)[:N]
m,s=finish(mus,.18),finish(fx,.10)
mix=np.tanh((m*1.15+s*.95)*1.1); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); mix*=.89/np.abs(mix).max()
wavfile.write('a3.wav',SR,(mix*32767).astype(np.int16))

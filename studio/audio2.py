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

for i,m in enumerate((84,88,91,96)): put(fx,.05+i*.06,bell(m),.13)
W_=[72,0,76,79,0,76,79,84,81,0,77,81,0,77,74,0,79,0,83,86,0,83,79,74,76,79,84,0,79,0,0,0]
loop(0,3.0,144,[C,C,F_,G,C],W_)
put(fx,1.72,sweep(300+500*T(.22)/.22,None,(1,.3)),.25)
# please
q=T(1.0); put(fx,3.1,voice(300+70*np.sin(2*np.pi*1.2*q),EE)*np.sin(np.pi*q)**.5,.4)
for i,m in enumerate((76,79,83,84)): put(mus,3.1+i*.28,bell(m,1),.09)
for k in range(2): q=T(.14); put(fx,4.35+k*.22,voice(900+200*q/.14,EE),.28)
put(fx,5.55,sweep(np.linspace(500,1100,int(.09*SR))),.3)
loop(5.4,8.15,152,[F_,G,C,C],[81,84,88,84,83,86,91,86,84,88,91,88],g=.15)
for k in range(4): q=T(.2); put(fx,6.25+k*.449,sweep(260+350*q/.2,np.exp(-q*5),(1,.3)),.18)
q=T(.6); put(fx,7.6,voice(420+160*np.sin(np.pi*q/.6),AA),.35)
# oops
put(fx,8.2,sweep(np.linspace(1300,500,int(.12*SR)),None,(1,.3)),.35)
q=T(1.7); put(fx,8.35,sweep(420+1100*(q/1.7)**1.2+16*np.sin(2*np.pi*6*q),np.linspace(1,.2,len(q)),(1,.1)),.13)
for m in(50,56,62): put(mus,8.3,pizz(m,1.2),.32)
# cry
for k in range(3): q=T(.62); put(fx,10.1+k*.62,voice(900-260*q/.62+60*np.sin(2*np.pi*8*q),AA)*np.sin(np.pi*q/.62)**.4,.36)
for i,m in enumerate((69,68,67,66,65,64)): put(mus,10.1+i*.3,pizz(m-12,.6),.25)
# jump
q=T(.75); put(fx,12.3,sweep(420-240*q/.75,None,(1,.3)),.13)
q=T(.32); put(fx,13.2,sweep(200+900*(q/.32)**2,None,(1,.3)),.25)
q=T(.9); put(fx,13.75,sweep(110*np.exp(-q*4)+36,np.exp(-q*5)),1.0); put(fx,13.75,lp(rng.standard_normal(len(q)),900)*np.exp(-q*9),.7)
q=T(.7); put(fx,13.8,sweep(500+500*np.sin(np.pi*q/.7)),.14); put(fx,14.6,tabla(True),.5)
# tower
for i in range(14): put(mus,14.95+i*.13,pizz([48,52,55,58][i%4]+i//2,.3),.26)
for k in range(4): q=T(.16); put(fx,15.5+k*.449/1.4*1.4*.75,voice(1000+250*np.sin(np.pi*q/.16),EE),.22)
q=T(.7); put(fx,16.75,sweep(1500-1200*q/.7,None,(1,.15)),.16); put(fx,17.15,tabla(True),.8)
put(fx,17.37,bell(91,1.5),.28); put(fx,17.45,bell(96,1.5),.24)
for k in range(4):
    q=T(.36); put(fx,18.2+k*.4,bp(rng.standard_normal(len(q)),400+200*k,2200+300*k)*np.sin(np.pi*q/.36),.42); q=T(.2); put(fx,18.3+k*.4,sweep(170+60*k+160*q/.2,None,(1,.4,.2)),.28)
q=T(.25); put(fx,19.85,sweep(500+40*np.sin(2*np.pi*30*q),np.exp(-q*8)),.2)
# float
q=T(4.0); put(fx,20.4,bp(rng.standard_normal(len(q)),300,900)*np.sin(np.pi*q/4),.12)
q=T(.3); put(fx,20.45,voice(900+500*q/.3,EE),.3)
FL=[72,76,79,84,79,76,74,77,81,86,81,77]
for i in range(16):
    tt=20.5+i*.235; put(mus,tt,bell(FL[i%12],1.3),.085)
    if i%6==0: ch=[C,F_,G][(i//6)%3]; [put(mus,tt,fade(np.sin(2*np.pi*f(m-12)*T(1.5))*np.sin(np.pi*T(1.5)/1.5),.02),.05) for m in ch]
for i,m in enumerate((79,84,88,91)): put(mus,24.3+i*.09,marim(m,.6),.35)
loop(24.7,26.5,144,[C,G],[84,0,88,84,83,0,86,83],g=.12)
for tt in(25.9,26.15,26.45): q=T(.12); put(fx,tt,sweep(2400+900*np.sin(np.pi*q/.12)),.09)
for k in range(9): put(fx,26.72+k*.143,marim(96,.1),.22)
for k in range(6): q=T(.15); put(fx,26.8+k*.2,voice(330+90*(k%2)+60*np.sin(np.pi*q/.15),EE),.45)
# deflate
q=T(2.75); w=230+130*np.sin(2*np.pi*1.7*q)+50*np.sin(2*np.pi*4.3*q)-70*q/2.75; bz=(np.cumsum(w)/SR%1)*2-1; bz=bp(bz*(.6+.4*np.sin(2*np.pi*33*q)),200,2200)+.5*bp(rng.standard_normal(len(q)),1200,6000)
put(fx,28.3,fade(bz*np.linspace(1,.5,len(q)),.02,.1),.5)
q=T(2.4); put(fx,28.5,voice(1000+300*np.sin(2*np.pi*1.7*q)+70*np.sin(2*np.pi*10*q),AA),.2)
q=T(.72); put(fx,31.12,sweep(1600-1250*q/.72,None,(1,.15)),.17)
q=T(.7); put(fx,31.85,sweep(120*np.exp(-q*4)+40,np.exp(-q*6)),.8); put(fx,31.85,bp(rng.standard_normal(len(q)),900,7000)*np.exp(-q*5),.5)
put(fx,32.32,sweep(300+500*T(.2)/.2,None,(1,.3)),.28)
loop(32.6,35.2,144,[C,F_,G],W_,g=.14)
for m in(98,91): put(fx,34.6,sweep(np.linspace(f(m)*.6,f(m)*.7,int(.12*SR))),.05)
# pop
put(fx,35.3,rng.standard_normal(2600)*np.exp(-np.arange(2600)/380),.95); put(fx,35.3,sweep(np.linspace(900,120,int(.09*SR))),.8)
for tt in(35.82,36.1): put(fx,tt,marim(88,.12),.2)
q=T(.6); put(fx,36.3,voice(760-150*q/.6+40*np.sin(2*np.pi*9*q),EE)*np.sin(np.pi*q/.6),.25)
put(fx,36.8,bell(96,1),.2)
for k in range(3): q=T(.26); put(fx,36.95+k*.283,bp(rng.standard_normal(len(q)),500+250*k,2600)*np.sin(np.pi*q/.26),.4); q=T(.2); put(fx,37.0+k*.283,sweep(190+80*k+180*q/.2,None,(1,.4,.2)),.28)
q=T(.7); put(fx,37.95,sweep(400+900*q/.7,np.sin(np.pi*q/.7)),.12)
loop(38.0,40.2,160,[F_,G,C,C],[81,84,88,84,83,86,91,86,88,91,96,0],g=.17)
q=T(.6); put(fx,38.6,voice(1000+250*np.sin(2*np.pi*5*q),EE),.25); put(fx,38.7,voice(380+90*np.sin(2*np.pi*4*q),AA),.3)
for i,m in enumerate((84,88,91,96)): put(mus,40.2+i*.07,bell(m,1),.14)
for m in(48,60,64,67,72): put(mus,40.4,pizz(m,.8),.18)
r=T(.5); ir=rng.standard_normal(len(r))*np.exp(-r*11); ir/=np.sqrt((ir**2).sum())
def finish(x,w): x=x[:N]; return x+w*fftconvolve(x,ir)[:N]
m,s=finish(mus,.18),finish(fx,.10)
mix=np.tanh((m*1.15+s*.95)*1.1); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); mix*=.89/np.abs(mix).max()
wavfile.write('a2.wav',SR,(mix*32767).astype(np.int16))

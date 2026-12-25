import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100; D=40.6; N=int(SR*D); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3); rng=np.random.default_rng(1)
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
# 1 opening
loop(0,2.55,140,[C,F_,G,C],MEL)
for i,m in enumerate((84,88,91,96)): put(fx,.05+i*.06,bell(m),.13)
for t in(1.55,1.78): put(fx,t,sweep(300+500*T(.22)/.22,None,(1,.3)),.25)
for t in(1.95,2.15,2.35): put(fx,t,sweep(np.linspace(900,1500,int(.1*SR))),.12)
for m in(48,54,60): put(mus,2.68,pizz(m,1.0),.35)
t=T(.55); put(fx,2.68,sweep(900-500*t/.55,np.exp(-t*3)),.12)
# stare
t=T(.25); put(fx,3.33,bp(rng.standard_normal(len(t)),800,6000)*np.sin(np.pi*t/.25),.3)
t=T(1.65); put(mus,3.4,sum(np.sin(2*np.pi*f(m)*t) for m in(45,52,57))*(.6+.4*np.sin(2*np.pi*9*t))*np.linspace(.3,1,len(t)),.07)
for tt,m,d in((3.5,81,.22),(3.72,86,.22),(3.94,81,.6),(4.5,77,.45)): q=T(d); put(mus,tt,sweep(f(m)*(1+.012*np.sin(2*np.pi*6*q)),None,(1,.1)),.13)
# lullaby
for i,m in enumerate((76,72,67,72,74,71,67)): put(mus,5.1+i*.3,bell(m,1.2),.085)
q=T(.65); put(fx,5.3,voice(520+260*np.sin(np.pi*q/.65),AA)*np.sin(np.pi*q/.65),.35)
for k in range(5):
    t0=6.7+k*1.3; q=T(.55); put(fx,t0,bp(rng.standard_normal(len(q)),250,900)*np.sin(np.pi*q/.55)*(.6+.4*np.sign(np.sin(2*np.pi*26*q))),.22); q=T(.45); put(fx,t0+.62,sweep(1100-300*q/.45,np.sin(np.pi*q/.45)),.045)
# tiptoe
sneak=[48,0,51,0,54,0,55,0,54,0,51,0,50,47]
for i in range(20):
    m=sneak[i%14]
    if m: put(mus,7.2+i*.16,pizz(m),.3); put(mus,7.2+i*.16,pizz(m+12),.15)
for k in range(5): put(fx,7.2+.64*(k+.65),marim(84+k*2,.25),.3); put(fx,7.2+.64*(k+.65),tabla(True),.25)
q=T(1.0); put(mus,10.4,sum(np.sin(2*np.pi*f(m)*(1+.12*q)*q) for m in(59,65,71))*(.5+.5*np.sin(2*np.pi*14*q))*np.linspace(.2,1,len(q)),.07)
# rumble
q=T(2.35); e=np.sin(np.pi*q/2.35)**.6; w=95+45*np.sin(2*np.pi*2.3*q)+25*np.sin(2*np.pi*5.1*q)
gr=(np.cumsum(w)/SR%1)*2-1; gr=bp(gr*(.55+.45*np.sin(2*np.pi*21*q)),90,900)+.5*bp(rng.standard_normal(len(q)),60,300); put(fx,11.35,fade(gr*e),.75)
for k in range(18): put(fx,11.6+k*.11,bp(rng.standard_normal(1500),2500,7000)*np.exp(-np.arange(1500)/250),.10*np.sin(np.pi*(k+1)/19))
# wake
for m in(50,56,62,68): put(mus,13.74,pizz(m,1.2),.32)
q=T(.4); put(fx,13.76,voice(700+700*q/.4,EE),.4)
q=T(.35); put(fx,14.5,sweep(500+60*np.sin(2*np.pi*8*q),np.exp(-q*5)),.12)
# chase taunt
q=T(.35); put(fx,15.2,sweep(300+1100*(q/.35)**1.5,None,(1,.3)),.2); put(fx,15.55,sweep(np.linspace(500,1100,int(.09*SR))),.35)
loop(15.2,17.35,168,[Am,G,F_,G],[81,84,88,84,81,84,79,83,86,83,79,83],g=.15)
for k in range(9): q=T(.09); put(fx,16.0+k*.15,voice(900+180*(k%2)+0*q,EE),.24)
put(fx,17.37,bell(91,1.5),.3); put(fx,17.45,bell(96,1.5),.25)
q=T(.42); put(fx,18.0,bp(rng.standard_normal(len(q)),500,2500)*(q/.42)**2,.4)
# suction
q=T(5.35); e=np.clip(q/.4,0,1)*np.clip((5.35-q)/.3,0,1); nz=rng.standard_normal(len(q)); su=bp(nz,300,1200)*(1-q/5.35)+bp(nz,900,3200)*(.4+q/5.35)*.8
put(fx,18.45,su*e*(.85+.15*np.sin(2*np.pi*7*q)),.33); put(fx,18.45,sweep(180+420*q/5.35+12*np.sin(2*np.pi*9*q),e,(1,.4,.2)),.07)
loop(18.5,23.35,176,[Am,Am,F_,G],[69,72,76,72,69,72,76,72,65,69,72,69,67,71,74,77],g=.15,lead=pizz)
for k in range(42): put(fx,18.6+k*.09,marim(72+(k%2)*5+k//8,.12),.10)
for b in(19.6,20.2,20.9,21.6): q=T(.16); put(fx,b,sweep(250+800*(q/.16)**2,None,(1,.3)),.38)
q=T(1.1); put(fx,22.25,voice(800+450*q/1.1+40*np.sin(2*np.pi*11*q),AA),.32)
q=T(.12); put(fx,23.36,sweep(900-700*q/.12,None,(1,.4)),.5)
# tickle and sneeze
for k in range(12): put(mus,24.05+k*.16,pizz(76+(k%3)*2+k//4,.2),.13)
q=T(.5); put(fx,24.62,voice(210+60*q/.5,AA)*np.sin(np.pi*q/.5)**.5,.6)
q=T(.78); put(fx,25.2,voice(230+190*q/.78,AA,br=.1)*np.linspace(.4,1,len(q)),.7)
q=T(1.1); put(fx,26.0,bp(rng.standard_normal(len(q)),400,9000)*np.exp(-q*4.5),.95); put(fx,26.0,sweep(140*np.exp(-q*3)+38,np.exp(-q*3.5)),.9)
q=T(.7); put(fx,26.08,voice(480-260*q/.7,OO)*np.exp(-q*2),1.0)
q=T(.85); put(fx,26.12,voice(1300-500*q/.85+90*np.sin(2*np.pi*9*q),EE)*np.exp(-q*1.5),.3)
q=T(.8); put(fx,27.0,sweep(350+1500*(q/.8)**.8,None,(1,.12)),.16)
for m in(88,95,100): put(fx,27.8,bell(m,2),.24)
put(fx,27.8,bp(rng.standard_normal(3000),2000,9000)*np.exp(-np.arange(3000)/400),.4)
q=T(1.6); put(fx,28.72,sweep(1700-1350*(q/1.6)**1.3+20*np.sin(2*np.pi*7*q),None,(1,.12)),.13)
for d,a in((0,1),(.07,.8)): q=T(.14); put(fx,30.35+d,sweep(220+700*(q/.14)**2,np.exp(-q*6),(1,.3)),.5*a)
# happy eating
loop(30.7,35.3,112,[C,Am,F_,G],[76,0,79,0,84,0,83,79,81,0,79,76,74,0,76,0],g=.13)
for k in range(9): put(fx,33.25+k*.2,bp(rng.standard_normal(3200),700,4500)*np.exp(-np.arange(3200)/600)*np.sign(np.sin(np.arange(3200)*.02)),.25)
q=T(.5); put(fx,32.1,voice(260+40*np.sin(np.pi*q/.5),OO),.35)
# reveal
q=T(.75); put(fx,35.58,bp(rng.standard_normal(len(q)),500,5000)*np.sin(np.pi*q/.75)**2,.3)
for i,m in enumerate((60,64,67,72,76,79,84,88,91)): put(mus,36.2+i*.05,bell(m,2),.12)
q=T(1.1); put(mus,36.25,fade(sum(np.sin(2*np.pi*f(m)*q*(1+0)+.3*np.sin(2*np.pi*5*q)) for m in(72,76,79)),.15,.2),.05)
for m in(47,53,59,65): put(mus,37.28,pizz(m,1.2),.35)
q=T(.85); put(fx,37.35,voice(260+240*np.sin(np.pi*q/.85),AA),.5); put(fx,37.38,voice(850+500*np.sin(np.pi*q/.85),EE),.3)
q=T(.3); put(fx,38.5,sweep(600+300*q/.3),.1)
q=T(.7); put(fx,39.0,voice(420+120*np.sin(2*np.pi*4*q),AA),.35); put(fx,39.05,voice(1000+250*np.sin(2*np.pi*5*q),EE),.25)
for i,(tt,m) in enumerate(((39.0,79),(39.15,81),(39.3,83),(39.45,84),(39.6,88),(39.75,91))): put(mus,tt,marim(m,.5),.28); put(mus,tt,bass(m-36),.13)
for m in(60,64,67,72,84): put(mus,39.75,pizz(m,.8),.16)
put(mus,39.75,tabla(),.4)
r=T(.5); ir=rng.standard_normal(len(r))*np.exp(-r*11); ir/=np.sqrt((ir**2).sum())
def finish(x,w): x=x[:N]; return x+w*fftconvolve(x,ir)[:N]
m,s=finish(mus,.18),finish(fx,.10)
mix=np.tanh((m*1.15+s*.95)*1.1); mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR)); mix*=.89/np.abs(mix).max()
wavfile.write('a.wav',SR,(mix*32767).astype(np.int16))
for i in range(0,40,2): print(i,round(20*np.log10(np.sqrt((mix[i*SR:(i+2)*SR]**2).mean())+1e-9),1),end=' | ')

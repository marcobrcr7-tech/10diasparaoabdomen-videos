import numpy as np, wave, sys
sr=44100; dur=30.0; n=int(sr*dur); out=np.zeros(n)
def add(sig,t,g=1.0):
    i=int(t*sr); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
tt=lambda d: np.arange(int(sr*d))/sr
def kick():
    x=tt(.35); f=50+120*np.exp(-x*30); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*9)
def snare():
    x=tt(.2); return (np.random.randn(len(x))*.6+np.sin(2*np.pi*190*x)*.4)*np.exp(-x*18)
def hat():
    x=tt(.05); return np.random.randn(len(x))*np.exp(-x*90)*.35
def note(f,d,g=1):
    x=tt(d); s=np.sign(np.sin(2*np.pi*f*x))*.25+np.sin(2*np.pi*f*x)*.6; return s*np.exp(-x*3)*g
def pop():
    x=tt(.12); f=400+900*x/.12; return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*25)
def ding(f=1320):
    x=tt(.4); return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2*f*x))*np.exp(-x*9)
def whoosh():
    x=tt(.45); w=np.random.randn(len(x)); env=np.sin(np.pi*x/.45)**2
    return np.convolve(w,np.ones(30)/30,'same')*env*3
bpm=118; b=60/bpm
bass=[55,55,65.4,73.4]; mel=[440,523,587,659,587,523,440,392]
i=0;t=0.0
while t<dur-0.3:
    bar=int(i/4)
    add(kick(),t,.9 if i%2==0 else .0) 
    if i%2==1: add(snare(),t,.5)
    add(hat(),t+b/2,.6); add(hat(),t,.3)
    add(note(bass[bar%4],b*.9),t,.45)
    if 10.2<t<24.6 or t>24.6: add(note(mel[i%8]*1,b*.5,.5),t+b/2,.18)
    t+=b;i+=1
for c in [5,10.2,19.8,24.6]: add(whoosh(),c-.25,.25)
for p in [0.35,2.3,2.6,5.6,7.8,8.5,10.2,12.6,15.0,16.2,17.4,19.8,21.0,23.2,24.8,26.6,27.1]: add(pop(),p,.35)
for d in range(10): add(ding(1100+d*60),19.8+1.0+d*.28,.25)
fade=np.ones(n); fade[-sr:]=np.linspace(1,0,sr); out*=fade
out=out/np.max(np.abs(out))*.85
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()

import numpy as np, wave, subprocess, sys
sr=44100; dur=15.0; n=int(sr*dur); mus=np.zeros(n); fx=np.zeros(n); vox=np.zeros(n)
def add(buf,sig,t,g=1.0):
    i=int(t*sr); j=min(n,i+len(sig)); buf[i:j]+=sig[:j-i]*g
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
np.random.seed(1)
b=60/118; bass=[55,55,65.4,73.4]; mel=[440,523,587,659,587,523,440,392]; i=0;t=0.0
while t<dur-0.3:
    if i%2==0: add(mus,kick(),t,.9)
    if i%2==1: add(mus,snare(),t,.5)
    add(mus,hat(),t+b/2,.6); add(mus,hat(),t,.3); add(mus,note(bass[(i//4)%4],b*.9),t,.45)
    if t>2.5: add(mus,note(mel[i%8],b*.5,.5),t+b/2,.18)
    t+=b;i+=1
CUTS=[2.5,5.0,8.0,10.5,13.0]
for c in CUTS: add(fx,whoosh(),c-.25,.25)
for p in [.15,1.0,2.6,3.3,5.15,5.45,6.05,6.6,7.0,8.15,8.35,9.5,9.9,10.7,11.0,13.15,13.75]: add(fx,pop(),p,.3)
for d,tt0 in enumerate([5.8,6.35,6.9,9.7,11.7]): add(fx,ding(1100+d*120),tt0,.3)
add(fx,kick(),.85,.9)  # a lista bate no pé do Zé
for p,g in [(0,.25),(.45,.15),(13.1,.2),(13.75,.25),(14.3,.2)]: add(fx,whoosh(),p,g)  # papel desenrolando
rx=tt(.4); add(fx,np.random.randn(len(rx))*np.exp(-rx*7)*(.5+.5*np.sign(np.sin(2*np.pi*38*rx))),3.0,.35)  # rasgo
add(fx,whoosh(),9.8,.2)
def load(k):
    w=wave.open(f'{sys.argv[2]}/{k}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; return a
V={'p1':.2,'z1':2.7,'p3':13.75}
for k,t0 in V.items(): add(vox,load(k),t0,1.0)
# ducking: music drops while someone speaks
env=np.abs(vox); win=int(sr*.15); env=np.convolve(env,np.ones(win)/win,'same')
duck=1-0.65*np.clip(env/0.03,0,1)
out=mus*.55*duck+fx+vox*1.0
fade=np.ones(n); fade[-int(sr*.3):]=np.linspace(1,0,int(sr*.3)); out*=fade
out=out/np.max(np.abs(out))*.9
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()

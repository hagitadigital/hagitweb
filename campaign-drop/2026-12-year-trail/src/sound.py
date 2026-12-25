# python3 sound.py <runway.mp3> <out.wav> · music bed (Runway Ready, Suno) from its beat at 60.87s + effects synthesised here, all on the beat map of film.html
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;B=.53435;D=30.0;n=int(SR*D);rg=np.random.default_rng(5)
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss','60.85','-t','30','-i',sys.argv[1],'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
m=np.frombuffer(raw,np.float32).reshape(-1,2).copy();m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]
t=np.arange(n)/SR;b=t/B
env=np.interp(b,[0,.15,47.55,48.0,48.96,49.0,54.6,56.1],[0,1,1,0,0,1,1,0]);m*=(env*.8)[:,None]
fx=np.zeros((n,2))
def put(s,beat,g=1,pan=0):
    i=int(beat*B*SR);s=s[:max(0,n-i)];fx[i:i+len(s),0]+=s*g*(1-max(0,pan));fx[i:i+len(s),1]+=s*g*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR
def noise(d,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.standard_normal(int(d*SR)))
def whoosh(d=.5,lo=300,hi=2600):x=T(d)/d;return noise(d,lo,hi)*np.sin(np.pi*x**1.6)**2
def thud(f=95,d=.28):x=T(d);return np.sin(2*np.pi*(f*x+f*.03*(1-np.exp(-x*40))*1.0))*np.exp(-x*17)
def bell(f,d=1.1,k=5):x=T(d);return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*k*r**.6) for r,a in((1,1),(2.01,.45),(3.02,.2),(4.9,.1)))
def pop(f=420):x=T(.12);return np.sin(2*np.pi*(f*x+f*2.2*x*x))*np.exp(-x*34)
def tick():x=T(.03);return noise(.03,2500,8000)*np.exp(-x*160)
for h in(7,13,19,28.5,34.5,41,42,43,44):put(whoosh(),h-.95,.32);put(thud(),h,.42)
for i in range(20):put(tick(),4.7+i*.11,.25,(-1)**i*.4)                      # the reels stack up
x=T(.75);put(noise(.75,2500,9500)*np.minimum(1,x*60)*np.exp(-x*5.5),7.15,.5)     # spray
for i in range(9):put(bell(1300*2**(rg.integers(0,8)/12),.5,9),7.9+i*.17,.035,rg.uniform(-.6,.6))
x=T(.85);put(np.sin(2*np.pi*(500*x+420*x*x))*np.sin(np.pi*x/.85)**2*.5+.25*noise(.85,5000,11000)*np.sin(np.pi*x/.85)**2,13.35,.14)  # the gold line
for i,f in enumerate((1568,1976,2349)):put(bell(f,1.2),15.6+i*.12,.07,.3*i-.3)
for i,f in enumerate((784,988,1175)):put(bell(f,1.4,3.5),21.7+i,.11);put(whoosh(.55,200,1500),21.75+i,.2)   # three lights
put(noise(1.7,900,5200)*np.sin(np.pi*T(1.7)/1.7)**1.2*(1+.5*np.sin(2*np.pi*1.5*T(1.7))),24.9,.22)          # skis
put(tick(),29.65,.8);put(noise(.35,1500,7000)*np.exp(-T(.35)*9),31.05,.22);put(pop(300),31.25,.3);put(pop(460),31.6,.28);put(bell(1175,.9),31.8,.08)
put(noise(.5,3000,9000)*np.exp(-T(.5)*7),34.6,.14)
for i in range(7):put(noise(.085,1200,5200)*np.hanning(int(.085*SR)),35.3+i*.17,.32,(-1)**i*.3)                 # whisk
x=T(.6);put(np.sin(2*np.pi*(260*x+240*x*x+3*np.sin(2*np.pi*17*x)/17))*np.hanning(len(x)),36.6,.12)                # pour
for i,k in enumerate((3,3.9,4.5,5.1,5.7)):put(bell((659,784,880,988,1175)[i],.7,7),34.5+k,.12)
for i in range(8):put(thud(80+i*7,.22),45.35+i*.3,.5);put(pop(240+i*28),45.35+i*.3,.14)                         # cake layers
put(pop(520),47.9,.3)
x=T(.62);put(np.sin(2*np.pi*(900*x-480*x*x))*np.sin(np.pi*x/.62)**1.5,47.75,.05)                                   # the cherry falls
put(thud(70,.5),49,.8);put(pop(360),49,.4);put(bell(1568,1.8,3),49.02,.13)
put(pop(620),50.95,.2);put(bell(1175,1.2,4),51,.07);put(pop(700),53.5,.12)
mix=m+fx*.75;mix=np.tanh(mix*1.05)/np.tanh(1.05);mix*=.89/np.abs(mix).max()
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar',str(SR),sys.argv[2]],input=mix.astype(np.float32).tobytes(),check=True)

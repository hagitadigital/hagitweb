"""Original sound, synthesised here (no licence needed): plucked bass and chords, thuds, hops, a cream plop and a bell.
python sound.py out.wav"""
import numpy as np, wave, sys
sr=48000; N=15*sr; T=np.arange(N)/sr; r=np.random.default_rng(5); L=np.zeros(N); R=np.zeros(N)
def add(x,at,g=1,p=.5):
    i=int(at*sr); x=x[:N-i]; L[i:i+len(x)]+=x*g*np.cos(p*np.pi/2)*1.4; R[i:i+len(x)]+=x*g*np.sin(p*np.pi/2)*1.4
def u(d): return np.arange(int(d*sr))/sr
def pluck(f,d=.55,b=.45):
    t=u(d); return sum(np.sin(2*np.pi*f*k*t)*b**(k-1)*np.exp(-t*(5+3*k)) for k in range(1,6))*np.minimum(1,t/.003)
def sweep(a,b,d,k=1): t=u(d); f=a*(b/a)**((t/d)**k); return np.sin(2*np.pi*np.cumsum(f)/sr),t
def thud(f=95,d=.28): x,t=sweep(f*1.7,f*.7,d,.5); return x*np.exp(-t*15)+r.normal(size=len(t))*np.exp(-t*120)*.18
def hop(a=330): x,t=sweep(a,a*2.1,.17); return x*np.sin(np.pi*t/.17)**.7
def tick(f=900): t=u(.12); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*55)*np.minimum(1,t/.001)
def air(d,lo,hi):
    n=int(d*sr); x=np.fft.rfft(r.normal(size=n)); q=np.fft.rfftfreq(n,1/sr); x*=np.exp(-((np.log2(np.maximum(q,1)/((lo*hi)**.5)))/.8)**2); x=np.fft.irfft(x,n); return x/np.abs(x).max()*np.sin(np.pi*np.arange(n)/n)**1.5
def plop(): x,t=sweep(520,140,.13,.6); y=x*np.exp(-t*9); z,t2=sweep(210,430,.1); return np.concatenate([y,z*np.sin(np.pi*t2/.1)*.55])
def bell(f): t=u(2.4); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4))*np.exp(-t*2.3)*np.minimum(1,t/.003)
# music: a walking, slightly cheeky pattern at 112 bpm that holds its breath before the landing
b=60/112; ch=((130.8,(329.6,392,523.3)),(110,(329.6,440,523.3)),(146.8,(349.2,440,587.3)),(98,(349.2,392,493.9)))
k=0
while k*b<14.2:
    at=k*b; root,tri=ch[(k//4)%4]
    quiet=10.35<at<11.75
    if not quiet and at>.02:
        if k%2==0: add(pluck(root,.6,.5),at,.17,.5)
        else:
            for i,f in enumerate(tri): add(pluck(f,.35,.3),at+i*.006,.05,.3+.2*i)
        if k%4==3: add(pluck(tri[(k//4)%3]*2,.3,.25),at+b/2,.045,.7)
    k+=1
add(hop(300),.8,.16,.2); add(tick(500),1.2,.1,.2)
add(air(.5,500,2500),1.9,.12)
for i,at in enumerate((3.02,3.18,3.34,3.5)): add(thud(80+i*14),at,.4)
add(hop(280),3.12,.13,.25); add(tick(620),3.87,.2,.3); add(thud(150,.12),3.87,.18,.3); add(tick(430),4.59,.16,.2); add(tick(430),4.93,.09,.2)
add(thud(68,.4),5.52,.5); add(hop(300),5.25,.13,.3)
for i,(at,f) in enumerate(((6.05,659.3),(6.41,784),(6.77,1046.5),(7.25,784),(7.61,659.3))): add(tick(f),at,.2,.3+.1*(i%3)); add(bell(f),at,.035,.4); add(hop(420),at+.02,.05)
add(air(.3,700,3000),8.0,.07); add(plop(),8.47,.2); add(hop(330),8.27,.12,.4); add(tick(380),8.87,.25,.4); add(thud(130,.16),8.87,.2,.4); add(tick(420),9.17,.12,.4)
add(tick(1500),10.45,.07); add(air(.75,600,3600),10.95,.2,.45); x,t=sweep(300,900,.7,.6); add(x*np.sin(np.pi*t/.7)**2,11.02,.05)
add(plop(),11.8,.45); add(thud(75,.3),11.8,.3)
for i,f in enumerate((523.3,659.3,784,1046.5)): add(bell(f),11.93+i*.075,.1,.3+.13*i)
for f in (261.6,329.6,392): add(bell(f),12.9,.05)
x=np.stack([L,R],1); x*=np.clip((15-T)/.5,0,1)[:,None]; x=np.tanh(x*1.6); x*=.7/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())

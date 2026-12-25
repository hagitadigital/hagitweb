"""Original sound, synthesised here (no licence needed): three sprays, a soft pad and a few glass notes.
python sound.py out.wav"""
import numpy as np, wave, sys
sr=48000; N=int(15*sr); t=np.arange(N)/sr; r=np.random.default_rng(7); L=np.zeros(N); R=np.zeros(N)
def add(x,at,p=.5,g=1):
    i=int(at*sr); x=x[:N-i]; L[i:i+len(x)]+=x*g*np.cos(p*np.pi/2)*1.4; R[i:i+len(x)]+=x*g*np.sin(p*np.pi/2)*1.4
def spray(d=.62):
    n=int(d*sr); f=np.fft.rfft(r.normal(size=n)); q=np.fft.rfftfreq(n,1/sr); f*=np.exp(-((np.log2(np.maximum(q,1)/6200))/.95)**2)
    x=np.fft.irfft(f,n); x/=np.abs(x).max(); u=np.arange(n)/sr
    return x*np.minimum(1,u/.008)*np.exp(-u*6.2)
def note(f,d=2.6):
    u=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f*u)+.32*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*5)+.2*np.sin(4*np.pi*f*u))*np.exp(-u*2.1)*np.minimum(1,u/.004)
def pad(fs,a,b):
    e=np.clip((t-a)/.9,0,1)*np.clip((b-t)/.9,0,1); e=e*e*(3-2*e)
    for k,f in enumerate(fs):
        for d,c in((-.35,L),(.35,R)): c+= .036*e*(np.sin(2*np.pi*(f+d)*t+k)+.3*np.sin(4*np.pi*(f+d)*t))*(1+.15*np.sin(2*np.pi*.23*t+k))
for a,b,c in((-1,7.1,(146.8,220,277.2,329.6)),(6.2,10.3,(130.8,196,246.9,329.6)),(9.4,16,(110,164.8,220,261.6))): pad(c,a,b)
for at in(0,6.6,9.8): add(spray(),at,.42,.34)
def rustle(d,seed):
    n=int(d*sr); q=np.random.default_rng(seed); x=np.zeros(n)
    for _ in range(int(d*85)):
        k=q.integers(0,n-900); u=np.arange(900)/sr; x[k:k+900]+=np.sin(2*np.pi*q.uniform(2400,6200)*u)*np.exp(-u*330)*q.uniform(.2,1)
    return x*np.sin(np.pi*np.arange(n)/n)
add(rustle(1.0,1),3.3,.45,.05); add(rustle(1.1,2),4.5,.6,.05)
mel=((2.5,587.3),(2.75,740),(3.0,880),(4.2,659.3),(5.3,740),(8.1,523.3),(8.3,659.3),(8.55,987.8),(11.1,440),(11.35,659.3),(11.6,784),(13,440),(13.3,523.3),(13.6,659.3))
for i,(at,f) in enumerate(mel): add(note(f),at,.3+.4*(i%3)/2,.075); add(note(f),at+.31,.7-.4*(i%3)/2,.022)
x=np.stack([L,R],1); x*=np.clip((15-t)/.35,0,1)[:,None]; x*=.72/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())

"""Original sound, synthesised here (no licence needed): three sprays, a soft pad and a few glass notes.
python sound.py out.wav"""
import numpy as np, wave, sys
sr=48000; N=int(12.5*sr); t=np.arange(N)/sr; r=np.random.default_rng(7); L=np.zeros(N); R=np.zeros(N)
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
for a,b,c in((-1,4.9,(146.8,220,277.2,329.6)),(4.0,7.9,(130.8,196,246.9,329.6)),(7.0,13.6,(110,164.8,220,261.6))): pad(c,a,b)
for at in(0,4.4,7.4): add(spray(),at,.42,.34)
mel=((2.5,587.3),(2.75,740),(3.0,880),(5.75,523.3),(5.95,659.3),(6.2,987.8),(8.7,440),(8.95,659.3),(9.2,784),(10.6,440),(10.9,523.3),(11.2,659.3))
for i,(at,f) in enumerate(mel): add(note(f),at,.3+.4*(i%3)/2,.075); add(note(f),at+.31,.7-.4*(i%3)/2,.022)
x=np.stack([L,R],1); x*=np.clip((12.5-t)/.35,0,1)[:,None]; x*=.72/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())

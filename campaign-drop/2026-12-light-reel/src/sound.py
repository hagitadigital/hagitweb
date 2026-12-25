"""Original sound, synthesised here (no licence needed): a soft felt piano whose colour follows the light, a switch, silence, then the moon.
python sound.py out.wav"""
import numpy as np, wave, sys
sr=48000; N=15*sr; T=np.arange(N)/sr; r=np.random.default_rng(11); L=np.zeros(N); R=np.zeros(N)
def add(x,at,g=1,p=.5,bus=None):
    i=int(at*sr); x=x[:N-i]; L[i:i+len(x)]+=x*g*np.cos(p*np.pi/2)*1.4; R[i:i+len(x)]+=x*g*np.sin(p*np.pi/2)*1.4
def piano(m,d=3.2,soft=.5):
    f=440*2**((m-69)/12); t=np.arange(int(d*sr))/sr; x=0
    for k in range(1,9):
        fk=f*k*(1+.00035*k*k); x=x+np.sin(2*np.pi*fk*t+k)*(soft**(k-1))*np.exp(-t*(.9+.45*k+f/900))
    return x*np.minimum(1,t/.006)+r.normal(size=len(t))*np.exp(-t*160)*.02
def ch(at,notes,g=.12,soft=.45,roll=.05,d=3.4):
    for i,n in enumerate(notes): add(piano(n,d,soft),at+i*roll,g*(1 if i else 1.25),.32+.36*i/max(1,len(notes)-1))
def mel(seq,g=.1,soft=.4):
    for at,n in seq: add(piano(n,2.6,soft),at,g,.6)
ch(.0,(41,53,57,60,64)); mel(((.75,72),(1.15,76),(1.55,79)))                     # warm: F major 7
ch(2.25,(38,50,57,60),.10); mel(((2.65,65),(3.05,64),(3.45,62),(3.85,60)),.075)      # the lamp travels
ch(4.6,(34,46,53,57,62),.14,.36,.07); mel(((5.35,69),(5.75,65),(6.2,62)),.085,.33)   # low and close: B flat major 7
ch(6.85,(43,50,57,59),.09); mel(((7.2,67),(7.5,71),(7.8,74),(8.1,76)),.08,.45)
ch(8.4,(48,60,64,67,74),.13,.5,.045); mel(((8.85,79),(9.2,83)),.09,.5)                # morning: C major 9
cut=int(9.7*sr); fade=np.ones(N); n=int(.05*sr); fade[cut:cut+n]=np.linspace(1,0,n); fade[cut+n:]=0; L*=fade; R*=fade   # the light takes the music with it
ch(10.42,(45,57,60,64,71),.12,.32,.16,4.4); mel(((11.35,76),(11.85,72)),.07,.28)       # moon: A minor 9
ch(12.45,(41,53,60,64,67),.13,.42,.07,2.6); mel(((13.1,72),(13.5,76),(13.95,79)),.085,.4)
# a small room around it
def verb(x,seed,dec=1.5):
    m=int(dec*sr); q=np.random.default_rng(seed); h=q.normal(size=m)*np.exp(-np.arange(m)/sr*4.2); h[:int(.012*sr)]=0; h=np.convolve(h,np.ones(14)/14,'same'); h/=np.sqrt((h**2).sum()); k=1<<int(np.ceil(np.log2(N+m))); return np.fft.irfft(np.fft.rfft(x,k)*np.fft.rfft(h,k),k)[:N]
wl,wr=verb(L,1),verb(R,2); dark=np.ones(N); a,b=int(9.72*sr),int(10.4*sr); dark[a:b]=np.exp(-np.arange(b-a)/sr*9); L+=.42*wl*dark; R+=.42*wr*dark
def click(f): t=np.arange(int(.05*sr))/sr; return (np.sin(2*np.pi*f*t)+.7*r.normal(size=len(t)))*np.exp(-t*190)
add(click(1900),9.67,.2); add(click(950),9.715,.24)
def whoosh(d,lo,hi): n=int(d*sr); x=np.fft.rfft(r.normal(size=n)); q=np.fft.rfftfreq(n,1/sr); x*=np.exp(-((np.log2(np.maximum(q,1)/((lo*hi)**.5)))/.9)**2); x=np.fft.irfft(x,n); return x/np.abs(x).max()*np.sin(np.pi*np.arange(n)/n)**2
add(whoosh(1.9,180,900),2.3,.035,.4); add(whoosh(1.4,250,1300),6.9,.035,.6); add(whoosh(4.5,2500,6000),10.3,.008)
x=np.stack([L,R],1); x*=np.clip((15-T)/.7,0,1)[:,None]; x=np.tanh(x*1.3); x*=.7/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())

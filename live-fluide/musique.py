# Musique de fond 100 % synthétisée (libre de droits), boucle exacte de 20 s : 96 BPM, 8 mesures, batterie adoucie.
import numpy as np, wave, sys
SR=48000; NB=int(sys.argv[3]) if len(sys.argv)>3 else 8; D=float(sys.argv[2]) if len(sys.argv)>2 else 20; N=round(SR*D); B=D/(4*NB); rng=np.random.default_rng(4); out=np.zeros((N,2))
def add(t,x,g,pan=0.):
    i=(int(t*SR)+np.arange(x.size))%N      # ce qui dépasse la fin revient au début : boucle sans coupure
    np.add.at(out[:,0],i,x*g*(1-pan)); np.add.at(out[:,1],i,x*g*(1+pan))
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(x.size,1/SR); return np.fft.irfft(X/np.sqrt(1+(f/fc)**4),x.size)
def ax(d): return np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def keys(m,d):
    t=ax(d+1.2); f=hz(m); s=np.sin(2*np.pi*f*t+.9*np.exp(-t/.25)*np.sin(2*np.pi*2*f*t))
    return s*np.clip(t/.012,0,1)*np.exp(-t/1.3)*np.clip((d+1.2-t)/.5,0,1)
def bass(m,d):
    t=ax(d+.1); return (np.sin(2*np.pi*hz(m)*t)+.25*np.sin(4*np.pi*hz(m)*t))*np.clip(t/.01,0,1)*np.clip((d+.1-t)/.1,0,1)*np.exp(-t/1.2)
t=ax(.35); kick=np.sin(2*np.pi*np.cumsum(46+90*np.exp(-t/.03))/SR)*np.exp(-t/.12)
t=ax(.2); snap=lp(rng.normal(size=t.size),3500)*np.exp(-t/.05); snap/=abs(snap).max()
t=ax(.06); hat=rng.normal(size=t.size); hat=(hat-lp(hat,6000))*np.exp(-t/.014); hat/=abs(hat).max()
CH=[(53,[57,60,64,67]),(52,[55,59,62,67]),(50,[53,57,60,64]),(48,[55,59,62,64])]   # Fa7+ Mi m7 Ré m7 Do7+
for bar in range(NB):
    b0=bar*4*B; r,c=CH[bar%4]
    for k,m in enumerate(c):
        add(b0+.012*k,keys(m,2.2*B),.10,(k-1.5)*.18); add(b0+2.5*B+.012*k,keys(m,1.2*B),.07,(k-1.5)*.18)
    add(b0,bass(r-12,1.4*B),.26); add(b0+1.5*B,bass(r-12,.4*B),.17); add(b0+2.5*B,bass(r-5,1.2*B),.19)
    for q in (0,2.5): add(b0+q*B,kick,.24)
    for q in (1,3): add(b0+q*B,snap,.05)
    for q in range(8): add(b0+(q*.5+(.07 if q%2 else 0))*B,hat,.012+.008*(q%2==0),.2)
    if bar%2: add(b0+3.5*B,keys(c[(bar//2)%4]+12,.8*B),.07,-.3)
X=np.fft.rfft(out,axis=0); f=np.fft.rfftfreq(N,1/SR); out=np.fft.irfft(X/np.sqrt(1+(f/7000)**4)[:,None],N,axis=0)
out/=abs(out).max()/.7
with wave.open(sys.argv[1],"wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype("<i2").tobytes())

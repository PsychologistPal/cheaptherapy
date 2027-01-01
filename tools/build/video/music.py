"""Original soft background music for the site videos (synthesised here, no samples)."""
import numpy as np, wave, sys
sr=48000; D=24; n=sr*D; L=np.zeros(n); R=np.zeros(n); f=lambda m:440*2**((m-69)/12)
def add(s,t,pan=.5):
    i=int(t*sr); s=s[:max(0,n-i)]; L[i:i+len(s)]+=s*(1-pan); R[i:i+len(s)]+=s*pan
ch=[[53,57,60,64],[50,53,57,60],[46,53,58,62],[48,55,58,64],[53,57,60,65],[53,60,65,69]]
for k,c in enumerate(ch):
    t=np.arange(int(sr*4.6))/sr; env=np.minimum(t/.7,1)*np.minimum((4.6-t)/.8,1)
    for j,m in enumerate(c): add(.045*env*(np.sin(2*np.pi*f(m)*t)+.3*np.sin(4*np.pi*f(m)*t+.4)*np.exp(-t)),k*4,.3+.13*j)
    for s in range(8 if k<5 else 3):
        m=c[[0,2,1,3,2,3,1,2][s]]+12; u=np.arange(int(sr*1.6))/sr
        add(.11*np.exp(-u*4.2)*np.minimum(u/.004,1)*(np.sin(2*np.pi*f(m)*u)+.25*np.sin(8*np.pi*f(m)*u)*np.exp(-u*14)),k*4+s*.5,.35+.3*(s%2))
    u=np.arange(int(sr*2))/sr; add(.13*np.exp(-u*1.8)*np.minimum(u/.01,1)*np.sin(2*np.pi*f(c[0]-12)*u),k*4)
x=np.stack([L,R],1); d=int(.27*sr)
for g in(.28,.1): x[d:]+=g*x[:-d][:, ::-1]
fade=np.minimum(np.arange(n)/sr/.3,1)*np.minimum((D-np.arange(n)/sr)/1.8,1); x*=fade[:,None]; x*=.42/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())

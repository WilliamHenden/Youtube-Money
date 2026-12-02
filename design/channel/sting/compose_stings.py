"""Composes the two code-made intro sting options (C1 Rising coin, C2 Ledger). Usage: python3 compose_stings.py <out-dir>"""
import numpy as np, wave, sys
SR = 44100
def t(d): return np.arange(int(d*SR))/SR
def hz(n): return 440*2**((n-69)/12)
def place(buf, x, at):
    i=int(at*SR); buf[i:i+len(x)] += x[:len(buf)-i]
def piano(n, d=2.5, v=1.0):
    f=hz(n); tt=t(d); s=np.zeros_like(tt)
    for k in range(1,9):
        fk=f*k*np.sqrt(1+0.0004*k*k)
        s+= (1/k**1.3)*np.sin(2*np.pi*fk*tt)*np.exp(-tt*(1.2+0.9*k))
    att=np.minimum(1,tt/0.004)
    return v*s*att
def bell(n, d=3.0, v=1.0):
    f=hz(n); tt=t(d)
    mod=np.sin(2*np.pi*f*3.5*tt)*2.2*np.exp(-tt*2.5)
    s=np.sin(2*np.pi*f*tt+mod)*np.exp(-tt*1.4)
    s+=0.3*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*3)
    return v*s*np.minimum(1,tt/0.002)
def mallet(n, d=1.2, v=1.0):
    f=hz(n); tt=t(d)
    s=np.sin(2*np.pi*f*tt)*np.exp(-tt*4)+0.35*np.sin(2*np.pi*f*4*tt)*np.exp(-tt*12)
    return v*s*np.minimum(1,tt/0.002)
def lowpass(x, a):
    # one-pole lowpass applied twice; a in (0,1): smaller = darker
    y=np.empty_like(x); acc=0.0
    for _ in range(2):
        for i in range(len(x)):
            acc+=a*(x[i]-acc); y[i]=acc
        x=y.copy()
    return y
def pad(notes, d, v=1.0, rise=0.6):
    tt=t(d); s=np.zeros_like(tt)
    for n in notes:
        for det in (-0.12,0,0.12):
            f=hz(n+det)
            s+=sum(np.sin(2*np.pi*f*k*tt)/k for k in range(1,7))
    env=np.minimum(1,tt/rise)*np.minimum(1,(d-tt)/0.9)
    return v*s*env/len(notes)/3
def sub(n, d, v=1.0):
    tt=t(d); return v*np.sin(2*np.pi*hz(n)*tt)*np.exp(-tt*1.3)*np.minimum(1,tt/0.01)
def boom(d=2.0, v=1.0):
    tt=t(d); f=55*np.exp(-tt*3)+38
    return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2.2)
def swell(d, v=1.0):
    tt=t(d); rng=np.random.default_rng(3); nz=rng.standard_normal(len(tt))
    return v*lowpass(nz,0.06)*(tt/d)**3
def reverb(x, secs=2.2, wet=0.28):
    rng=np.random.default_rng(1); n=int(secs*SR); tt=np.arange(n)/SR
    ir=rng.standard_normal(n)*np.exp(-tt*3.2); ir[:int(0.012*SR)]=0
    L=len(x)+n; N=1<<int(np.ceil(np.log2(L)))
    y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]
    y/= np.max(np.abs(y))+1e-9
    return (1-wet)*x/ (np.max(np.abs(x))+1e-9) + wet*y
def write(name, x):
    x=x/np.max(np.abs(x))*0.89
    fade=int(0.25*SR); x[-fade:]*=np.linspace(1,0,fade)
    st=(np.clip(x,-1,1)*32767).astype(np.int16)
    w=wave.open(name,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()

# C: "Rising coin" - piano D-A-F# rising, bell doubles the last note, warm D major pad + sub
D=3.6; b=np.zeros(int(D*SR))
place(b, piano(62,2.8,0.9),0.05); place(b, piano(69,2.8,0.9),0.33); place(b, piano(78,3.0,1.0),0.61)
place(b, piano(74,3.0,0.5),0.61); place(b, bell(90,2.9,0.35),0.61)
place(b, lowpass(pad([50,57,62,66],3.2,0.5),0.08),0.35); place(b, sub(38,3.0,0.7),0.61)
write(sys.argv[1]+'/code-c-rising-coin.wav', reverb(b))

# D: "Ledger" - reverse swell into a deep hit, four-note mallet motif (A minor to F major lift), bell on the last
D=3.8; b=np.zeros(int(D*SR))
place(b, swell(0.9,0.5),0.0); place(b, boom(2.6,1.0),0.9); place(b, sub(33,2.6,0.6),0.9)
for i,(n,v) in enumerate([(69,0.8),(72,0.8),(76,0.85),(77,1.0)]): place(b, mallet(n,1.6,v),0.9+i*0.19)
place(b, bell(89,2.4,0.4),0.9+3*0.19); place(b, lowpass(pad([53,60,65,69],2.6,0.45,0.3),0.07),0.95)
write(sys.argv[1]+'/code-d-ledger.wav', reverb(b,2.4,0.3))

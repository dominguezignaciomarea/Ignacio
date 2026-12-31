import sys,subprocess,wave
import numpy as np
S=sys.argv[1]; R=44100; DUR=120.4; N=int(DUR*R); rng=np.random.default_rng(26)
B=0.5            # 120 bpm
def t_(d): return np.arange(int(d*R))/R
def add(buf,x,at,g=1.0,pan=0.0):
    i=int(at*R); n=min(len(x),N-i)
    if n<=0 or i<0: return
    buf[i:i+n,0]+=x[:n]*g*min(1,1-pan); buf[i:i+n,1]+=x[:n]*g*min(1,1+pan)
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def hp(x,fc): return x-lp(x,fc)
# percusión
t=t_(0.35); kick=np.sin(2*np.pi*(48*t+90*0.035*(1-np.exp(-t/0.035))))*np.exp(-t/0.12)
t=t_(0.45); bombo=(np.sin(2*np.pi*(72*t+40*0.03*(1-np.exp(-t/0.03))))+0.4*lp(rng.standard_normal(len(t)),900))*np.exp(-t/0.14)
t=t_(0.22); snare=(hp(rng.standard_normal(len(t)),1500)*0.7+0.5*np.sin(2*np.pi*190*t))*np.exp(-t/0.055)
t=t_(0.06); hat=hp(rng.standard_normal(len(t)),7000)*np.exp(-t/0.012)
t=t_(0.5); plat=hp(rng.standard_normal(len(t)),4500)*np.exp(-t/0.11)   # platillo de murga
def saw(f,d,harm=14):
    t=t_(d); return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,harm) if f*k<9000)
def env(x,a=0.01,r=0.05):
    n=len(x); e=np.ones(n); na=int(a*R); nr=int(r*R); e[:na]=np.linspace(0,1,na); e[-nr:]*=np.linspace(1,0,nr); return x*e
def hz(m): return 440*2**((m-69)/12)
CH={'Am':[57,60,64],'F':[53,57,60],'C':[55,60,64],'G':[55,59,62],'Dm':[53,57,62]}
def pluck(m,d=0.3): t=t_(d); return (np.sin(2*np.pi*hz(m)*t)+0.35*np.sin(4*np.pi*hz(m)*t)+0.12*np.sin(6*np.pi*hz(m)*t))*np.exp(-t/0.11)
cache={}
def pad(c):
    if c not in cache: cache[c]=env(lp(sum(saw(hz(m),2.0)+saw(hz(m)*1.006,2.0) for m in CH[c]),1800),0.08,0.25)/6
    return cache[c]
def bass(m,d=0.24): return env(lp(saw(hz(m),d),420),0.005,0.04)
MEL=[[76,None,76,74,72,None,69,72],[77,None,77,76,72,None,69,None],[79,None,79,76,72,74,76,None],[74,None,74,76,79,None,74,None]]
mus=np.zeros((N,2))
sections=[(0,2.4,'intro'),(2.4,4.9,'break'),(4.9,63.4,'calle'),(63.4,92.7,'taller'),(92.7,109.1,'radio'),(109.1,115.9,'debate'),(115.9,DUR,'final')]
def mode(x): return next((m for a,b,m in sections if a<=x<b),'final')
beat=0
while beat*B<DUR-0.05:
    at=beat*B; m=mode(at); bar=beat//4; bb=beat%4
    prog=['C','G','Am','F'] if m in ('taller','final') else ['Am','F','C','G']
    c=prog[bar%4]; root=CH[c][0]-12 if c!='C' else 36
    if bb==0: add(mus,pad(c),at,0.16 if m!='radio' else 0.11)
    if m=='intro':
        for k in range(4): add(mus,snare,at+k*B/4,0.12+0.3*at/2.4)
        add(mus,kick,at,0.7)
    elif m=='break': add(mus,bombo,at,0.55); add(mus,plat,at+B/2,0.12)
    else:
        soft = m=='radio'
        add(mus,kick,at,0.55 if soft else 0.8)
        for k in range(4): add(mus,hat,at+k*B/4,(0.05,0.03,0.09,0.03)[k],pan=0.3)
        if bb in (1,3): add(mus,snare,at,0.22 if soft else 0.38)
        if not soft:   # bombo y platillo
            if bb%2==0: add(mus,bombo,at+B*0.75,0.4,pan=-0.25); add(mus,plat,at+B/2,0.11,pan=0.25)
            else: add(mus,bombo,at+B/2,0.45,pan=-0.25)
        for k,oc in enumerate((0,12)): add(mus,bass(root+oc),at+k*B/2,0.22)
        for k in range(2):
            note=MEL[bar%4][(bb*2+k)%8]
            if note and m in ('calle','debate','final'): add(mus,pluck(note),at+k*B/2,0.16 if m=='calle' else 0.24,pan=-0.15)
            if m in ('taller','radio'): add(mus,pluck(CH[c][(bb*2+k)%3]+12),at+k*B/2,0.13,pan=0.2)
        if m=='final' and note: add(mus,pluck((note or 72)+12),at,0.08)
    beat+=1
# efectos: barrido e impacto en cada bloque
def whoosh(d=0.55):
    n=int(d*R); x=rng.standard_normal(n); y=np.zeros(n)
    for i in range(8):
        a,b=i*n//8,(i+1)*n//8; y[a:b]=lp(x[a:b],500*1.45**i)
    return y*np.linspace(0,1,n)**2
t=t_(1.4); boom=np.sin(2*np.pi*(38*t+60*0.08*(1-np.exp(-t/0.08))))*np.exp(-t/0.4)
crash=hp(rng.standard_normal(len(t)),3000)*np.exp(-t/0.45)
sfx=np.zeros((N,2))
for x in (2.4,4.9,63.4,92.7,109.1,115.9):
    add(sfx,whoosh(),x-0.55,0.35); add(sfx,boom,x,0.7); add(sfx,crash,x,0.18)
for k in range(8): add(sfx,whoosh(0.16),k*0.3+0.14,0.22,pan=(-1)**k*0.5)
for x in np.arange(113.0,115.9,0.3): add(sfx,snare,x,0.2+0.07*(x-113))
# voces
def load(n,a,b):
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'{S}/media/{n}.mp4','-vn','-af','highpass=f=90,acompressor=threshold=-20dB:ratio=3:attack=5:release=120','-ac','1','-ar',str(R),'-f','f32le','-'])
    x=np.frombuffer(raw,np.float32).astype(float)
    x=x*(0.17/(np.sqrt(np.mean(x[np.abs(x)>0.01]**2))+1e-9)); return env(np.tanh(x*1.1)/1.1,0.05,0.12)
VOZ=[(19.3,'v_63977e6f',0.0,7.36),(28.6,'v_63977e6f',7.36,13.72),(39.5,'w2',17.35,25.4),(53.4,'v_63977e6f',29.64,38.04),
     (83.8,'v_ensen',109.08,117.32),(101.8,'v_carla',99.0,104.4),(116.0,'v_63977e6f',51.72,55.16)]
vox=np.zeros((N,2)); duck=np.ones(N); last=0
for at,n,a,b in VOZ:
    assert at>=last; last=at+b-a
    add(vox,load(n,a,b),at)
    i,j=max(0,int((at-0.25)*R)),min(N,int((at+b-a+0.25)*R)); duck[i:j]=0.16
    print(f'{at:6.1f}-{at+b-a:6.1f} {n} {a}-{b}')
k=int(0.35*R); cs=np.cumsum(np.concatenate([np.full(k//2,duck[0]),duck,np.full(k-k//2,duck[-1])])); duck=(cs[k:]-cs[:-k])[:N]/k
mus*=0.34/np.percentile(np.abs(mus),99.5)*0.9
mix=mus*duck[:,None]+sfx*(0.45+0.55*duck[:,None])*0.6+vox
f=int(1.2*R); mix[-f:]*=np.linspace(1,0,f)[:,None]
mix=np.tanh(mix*1.05)
with wave.open(S+'/work/mix.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32000).astype(np.int16).tobytes())

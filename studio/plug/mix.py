import numpy as np,soundfile as sf,json,subprocess
from scipy import signal
SR=48000; D=46.36; n=int(D*SR); vo,_=sf.read('/home/claude/tts/vo.wav',dtype='float32'); vo=np.pad(vo,(0,max(0,n-len(vo))))[:n]; fx=np.zeros((n,2),np.float32)
def put(i,t,db,pan=0,sp=1.0,cut=None,lp=None,fo=.05,hp=None):
    """effect peak lands at t"""
    a,_=sf.read(f'sx/{i}.wav',dtype='float32'); 
    if sp!=1: a=signal.resample(a,int(len(a)/sp)).astype('float32')
    p=int(np.argmax(np.abs(a)))
    if cut: a=a[max(0,p-int(cut[0]*SR)):p+int(cut[1]*SR)]; p=min(p,int(cut[0]*SR))
    a=a/np.abs(a).max()*10**(db/20)
    if lp: a=signal.sosfilt(signal.butter(2,lp,'low',fs=SR,output='sos'),a)
    if hp: a=signal.sosfilt(signal.butter(2,hp,'high',fs=SR,output='sos'),a)
    k=int(fo*SR); a=a.copy(); a[-k:]*=np.linspace(1,0,k); a[:100]*=np.linspace(0,1,100); s=int(t*SR)-p
    if s<0: a=a[-s:]; s=0
    a=a[:n-s]; fx[s:s+len(a),0]+=a*np.sqrt((1-pan)/2)*1.41*.8; fx[s:s+len(a),1]+=a*np.sqrt((1+pan)/2)*1.41*.8
def thud(t,db,f=62):
    k=int(.35*SR); x=np.arange(k)/SR; a=np.sin(2*np.pi*(f*x+14*(1-np.exp(-x*30))/3))*np.exp(-x*13)*10**(db/20); s=int(t*SR); a=a[:n-s].astype('float32'); fx[s:s+len(a)]+=a[:,None]
wh=lambda t,db=-22,i='2605':put(i,t,db,lp=5000)
put('2365',1.13,-9); put('2592',1.17,-15,cut=(.1,.7),fo=.3); thud(1.14,-9); put('2819',1.86,-15,.4); thud(1.86,-13,75); put('2819',2.42,-22,.5)
wh(3.0); put('2297',5.2,-25,fo=.5,cut=(1.2,2.5),lp=900)
for i in range(16): put('2358',3.65+i*.2+.05*(i%3),-31+i*.25,((i*37)%17)/10-.8,1+.05*(i%6),lp=7000)
wh(7.7); 
for i in range(7): put('1124',8.05+i*.57,-26,(-1)**i*.4,.8,lp=5000)
put('2364',11.25,-20,0,.8)
put('2297',12.75,-14,cut=(.6,2.0),fo=.8,lp=600); thud(12.1,-11,50); wh(12.05,-20)
wh(14.95,-24); put('1461',16.7,-20); put('2857',16.98,-10,.05,.8); thud(16.98,-9)
for t in(18.45,19.35): put('2819',t,-15,0,.7,lp=4000); thud(t,-14,90)
wh(20.6,-25); put('2354',20.8,-20)
wh(24.3)
for t,p in((28.75,.2),(29.62,.25),(30.32,.2),(30.85,.25)): put('1993',t+.04,-17,p); put('2858',t+.14,-22,p,1.2)
wh(31.3)
for c in range(12): put('2003' if c%2 else '1939',33.9+c*.125+.1,-21,-.1+(c%4)*.22,.92+.04*(c%5)); 
put('1989',35.62,-15,.3)
for i in range(4): put('2358',35.3+i*.07,-24,-.5+i*.3,.8+.1*i)
wh(36.5,-25); put('2585',36.74,-9,0); put('2585',39.64,-9,0,.86); thud(39.64,-17,70)
wh(42.25,-24); put('2592',45.6,-27,cut=(.5,.5),fo=.4); put('2857',46.09,-13,0,.9)
fx=np.clip(fx,-.9,.9); env=np.abs(vo); env=signal.sosfiltfilt(signal.butter(1,6,fs=SR,output='sos'),env); duck=1-.45*np.clip(env/.08,0,1); m=vo[:,None]*np.ones(2)+fx*duck[:,None]
sf.write('mix.wav',m*.7,SR); r=subprocess.run('ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -12',shell=True,capture_output=True,text=True).stdout; j=json.loads(r[r.index('{'):])
subprocess.run(f"ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=.84:level=false -ar 48000 final.wav",shell=True)
print(subprocess.run('ffmpeg -hide_banner -i final.wav -af ebur128=peak=true -f null - 2>&1 | tail -9',shell=True,capture_output=True,text=True).stdout)

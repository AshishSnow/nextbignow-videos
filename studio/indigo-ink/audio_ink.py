"""python3 audio_ink.py : the approved voice + paper, pencil and scene sounds made in code. No music."""
import os,sys,re; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../plane'); sys.path.insert(0,'.'); sys.argv=['a','long']; src=open('audio_a.py').read().split('def rd(p)')[0]
src=src.replace("for t,_ in R.SC[1:]: wh(t-.10,.045)\n","for t in SCI[1:]: pencil(t)\n")
src=src.replace("thud=lambda t,g=.11:(E(K.thump(),t,g),E(K.boom(.9,62,28),t,g*.45))","thud=lambda t,g=.11:(E(pat(),t,g*1.15),E(K.thump(),t,g*.38))").replace("wh=lambda t,g=.05,d=.32:E(K.whoosh(d),t,g)","wh=lambda t,g=.05,d=.32:E(brush(d+.2),t,g*1.2)")
s=open(D+'/film.py').read(); q=open(D+'/scenes_ink.py').read()
defs='''
def pat(): t=K.tt(.16); return (K.bp(rng.standard_normal(len(t)),260,2600)*np.exp(-t*46)*1.1+.5*np.sin(2*np.pi*150*t)*np.exp(-t*38))*np.minimum(1,t/.0015)
def brush(d=.7): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),500,3600)*np.sin(math.pi*t/d)**1.4*(.75+.25*np.sin(2*np.pi*9*t))*.8
def scrib(d=.5): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),1700,6500)*np.abs(np.sin(2*np.pi*(6.5+2*t)*t))**1.6*np.sin(math.pi*np.clip(t/d,0,1))**.5*.8
def rain_(d): t=K.tt(d); x=K.bp(rng.standard_normal(len(t)),700,6000)*.5+K.lp(rng.standard_normal(len(t)),500)*.35; return x*np.minimum(1,t/.5)*np.clip((d-t)/.5,0,1)
def bird(): t=K.tt(.34); return np.sin(2*np.pi*np.cumsum(2700+700*np.sin(2*np.pi*13*t))/SR)*np.sin(math.pi*t/.34)**2*.35
def step(): t=K.tt(.07); return K.bp(rng.standard_normal(len(t)),180,1300)*np.exp(-t*70)
def pencil(t): E(scrib(.50),t-.02,.055,-.25); E(brush(.95),t+.16,.050,.2)
def steps(a,b,p=.30,g=.05):
    i=0
    while a<b: E(step(),a,g*rng.uniform(.7,1.1),(-.3,.25)[i%2]); a+=p*rng.uniform(.93,1.07); i+=1
'''
import json
w1=json.load(open('work/align1.json')); w2=json.load(open('work/align2.json')); OFF_=128.48; ns=dict(A=lambda i:w1[i][1],B=lambda i:OFF_+w2[i][1],OFF=OFF_,CUT=json.load(open('work/cuts.json')))
SCI=[eval(m,ns) for m in re.findall(r'\(([^()]*(?:\([^()]*\))?[^(),]*),z\w+,\'',q[q.index('SC=['):])]
print(len(SCI),'scenes'); assert len(SCI)==38
i=src.index('def ring('); src=src[:i]+defs.strip()+'\n'+src[i:]; exec(src)
# extra life
[E(bird(),t,.045,p) for t,p in((1.4,-.5),(4.2,.5),(A(22),.4),(A(56),-.4),(ns['CUT'][1]+1.6,.5),(A(266),-.5),(A(326),.4),(A(333),-.4),(ns['CUT'][4]+1.2,.4),(B(409),-.4))]
steps(.4,A(9)-.2,.28,.04); steps(A(38),A(49),.33,.03); steps(A(72),A(75),.32,.05); steps(ns['CUT'][1]+.2,A(262),.27,.045); steps(A(296),A(314),.24,.035); steps(B(60),B(73),.19,.07); steps(B(333)+.3,B(338),.34,.035); steps(ns['CUT'][4]+.3,B(400),.33,.035)
E(rain_(A(168)-A(159)+.1),A(159)-.1,.10); E(rain_(B(375)-B(367)+.1),B(367)-.1,.085); E(K.boom(1.6,52,26),B(368),.10); E(belt(A(159)-A(143)),A(143)-.1,.05)
VEND=OFF+142.72; DUR=VEND+3.2
def rd(p): v,_=sf.read(p); return v if v.ndim==1 else v[:,0]
v1,v2=rd('work/vo1.wav'),rd('work/vo2.wav'); v=np.concatenate([v1,np.zeros(int(round(OFF*SR))-len(v1)),v2]); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]
K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s_,max(0,t),g,p) for t,s_,g,p in ev]
sf.write(D+'/work/vo.wav',v.astype(np.float32),SR); print(K.mixdown(D+'/work',np.zeros((K.N,2)),fx,D+'/work/vo.wav',None),DUR)

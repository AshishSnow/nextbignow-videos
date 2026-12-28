"""audio_v.py A|B : same voice + pencil, paper and scene sounds made in code. No music."""
import sys,os; R=sys.argv[1]; D=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x',R,'none']; os.chdir(D); exec(open('film_v.py').read().rsplit('\nif __name__',1)[0]); sys.path.insert(0,'/home/claude/studio/projects/zudio')
import audiokit as Z,soundfile as sf; SR=48000; rng=np.random.default_rng(4); Z.set_duration(DUR); fx=np.zeros((Z.N,2)); E=lambda x,t,g,p=0.:Z.place(fx,x,max(0,t),g,p)
t_=lambda d:np.arange(int(SR*d))/SR
def pat(): t=t_(.16); return (Z.bp(rng.standard_normal(len(t)),260,2600)*np.exp(-t*46)*1.1+.5*np.sin(2*np.pi*150*t)*np.exp(-t*38))*np.minimum(1,t/.0015)
def brush(d=.7): t=t_(d); return Z.bp(rng.standard_normal(len(t)),500,3600)*np.sin(math.pi*t/d)**1.4*.8
def scrib(d=.5): t=t_(d); return Z.bp(rng.standard_normal(len(t)),1700,6500)*np.abs(np.sin(2*np.pi*(6.5+2*t)*t))**1.6*np.sin(math.pi*t/d)**.5*.8
def bird(): t=t_(.34); return np.sin(2*np.pi*np.cumsum(2700+700*np.sin(2*np.pi*13*t))/SR)*np.sin(math.pi*t/.34)**2*.35
def step(): t=t_(.07); return Z.bp(rng.standard_normal(len(t)),180,1300)*np.exp(-t*70)
def motor(d): t=t_(d); return (np.sign(np.sin(2*np.pi*62*t+2*np.sin(2*np.pi*3*t)))*.3+Z.bp(rng.standard_normal(len(t)),120,900)*.5)*np.sin(math.pi*t/d)**.6
def snip(): t=t_(.09); return Z.bp(rng.standard_normal(len(t)),2600,9000)*np.exp(-t*60)
def jet(d): t=t_(d); return Z.bp(rng.standard_normal(len(t)),180,1600)*np.sin(math.pi*t/d)**1.2
def steps(a,b,p,g):
    i=0
    while a<b: E(step(),a,g*rng.uniform(.7,1.1),(-.3,.3)[i%2]); a+=p*rng.uniform(.93,1.07); i+=1
tag=lambda t,g=.10:(E(pat(),t,g*1.15),E(Z.thump(),t,g*.35)); boom=lambda t,g=.10:E(Z.boom(1.,60,30),t,g); ding=lambda t,g=.03:E(Z.ding(),t,g); pop=lambda t,g=.05,f=800:E(Z.pop(f,f/2),t,g); C=[q[0] for q in SC]+[DUR]
for t in C[1:-1]: E(scrib(.42),t-.02,.05,-.25); E(brush(.75),t+.12,.05,.2)
if R=='A':
    E(bird(),.8,.04,-.5); E(Z.buzz(),T(42)-.1,.04); tag(T(42)-.1,.12); tag(T(46)-.1,.12); tag(T(336)-.1); [tag(T(340)-.15+i*.17,.09) for i in range(4)]; tag(C[2]+.12); E(motor(1.4),C[2]+.1,.06,-.3); E(motor(1.8),T(376)-.05,.07,.3); [ding(C[2]+.7+i*.38,.012) for i in range(12) if C[2]+.7+i*.38<C[3]]; tag(T(374)-.05); tag(T(380)-.05,.13); boom(T(380),.07); tag(T(386)-.1); [E(brush(.3),T(391)-.1+i*.4,.08) for i in(0,1)]; tag(T(393)-.1); tag(T(401)-.1,.15); boom(T(401)-.1,.08); tag(T(401)+.05,.08); steps(C[5],C[6],.40,.09); tag(T(405)-.1); tag(T(411)-.05,.13); ding(T(411),.03); [E(Z.pop(2400,1500),C[6]+.3+i*.5,.018) for i in range(6)]; tag(T(420)-.1); tag(T(424)-.1); steps(C[7],C[8],.15,.06); tag(T(429)-.1,.12); z=T(436)-.1; [(E(snip(),z+i*.16,.12),E(brush(.4),z+i*.16+.05,.05)) for i in range(4)]; tag(z+.05,.12); tag(T(441)-.1); tag(VEND+.1); tag(VEND+.3,.08)
else:
    [ding(x,.02) for x in(.3,1.1,1.9)]; E(bird(),C[1]+.4,.04,.4); E(jet(2.2),C[2]-.3,.07); tag(T(75)-.1); tag(C[2]+.1); tag(T(83)-.08,.14); boom(T(83)-.05,.06); [ding(C[3]+.2+i*.45,.018) for i in range(7)]; tag(T(85)-.1); tag(T(91)-.1); tag(T(100)-.1); E(brush(.5),T(107)-.4,.08); tag(T(107)-.05,.13); ding(T(107),.03); E(Z.whoosh(1.1),T(112)-.35,.12); boom(T(113)+.2,.13); tag(T(112)-.1); tag(T(117)-.1); steps(C[6]+.1,C[6]+1.1,.27,.06); tag(T(128)-.05,.18); boom(T(128)-.05,.12); tag(T(131)-.12); [ding(T(131)+i*.09,.016) for i in range(7)]; steps(C[7],C[7]+4,.36,.035); E(bird(),C[7]+.8,.04,-.4); tag(T(180)-.1); tag(T(183)-.1); E(brush(.5),T(188)-.45,.10); tag(T(188)-.05,.15); tag(T(305)-.05); tag(T(308)); E(brush(.5),T(312)-.45,.10); tag(T(312)+.02,.16); ding(T(312)+.05,.04); boom(T(312),.08); tag(T(594)-.1); tag(T(598)-.05); tag(T(606)-.1); tag(T(609)-.08); tag(T(614)-.1,.16); boom(T(614)-.1,.10); [pop(T(622)-.45+.05*n,.045,600+n*30) for n in range(17)]; tag(T(622)-.35,.14); tag(VEND+.85)
os.makedirs(f'work/{R}',exist_ok=True); print(Z.mixdown(f'work/{R}',np.zeros((Z.N,2)),fx,f'/home/claude/studio/projects/zudio/work/vo_{R}.wav',None),DUR)

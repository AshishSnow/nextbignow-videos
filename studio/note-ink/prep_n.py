import sys; sys.path.insert(0,'/home/claude/studio/projects/indigo-ink'); from paint import *
C=dict(gully=dict(mode='dusk',hz=.62,near=60,fog=(60,300,.35)),berlin=dict(mode='dusk',hz=.62,near=60,fog=(60,300,.35)),barrow={},loaf={},island=dict(hz=.62,near=95,fog=(110,420,.5),cl=((.52,.42,.60),(.14,.40,.24),(.90,.40,.24),(.72,.74,.16))))
for n in sys.argv[1:]:
    W,H=2112,1188; d=load(f'p/{n}.exr',W,H); c=C[n]; k=75/c.get('near',75); z0=d['z']; d=dict(d,z=z0*k); f=c.get('fog',(60,420,.62)); img,al,ink=layers(d,seed=(sum(map(ord,n))%97),fog=(f[0]*k,f[1]*k,f[2]),fogc=c.get('fogc',(206,220,232)),tint=c.get('tint'),ink=1.,shadow=.40)
    s=np.zeros(1,np.uint8) if n in('barrow','loaf','heli') else np.clip(pigment(sky(H,W+240,H*c.get('hz',.6),3+len(n),c.get('cl',((.5,.4,.6),)),c.get('mode','day')).astype(np.float32),7),0,255).astype(np.uint8); np.savez(f'l/{n}.npz',img=img,al=al,ink=np.stack(ink),z=z0.astype(np.float32),ix=d['idx'].astype(np.int16),sky=s)

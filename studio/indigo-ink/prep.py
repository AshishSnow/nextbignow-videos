"""prep.py names... [d]: paint every set into reusable layers -> l/<name>.npz"""
import sys,json,os; from paint import *
C=dict(gate=dict(hz=.60,cl=((.575,.47,.62),(.10,.34,.24),(.93,.62,.20),(.74,.86,.18))),field=dict(ink=.95,fog=(900,1500,.55),near=900,hz=.2),factory=dict(fog=(40,120,.35),near=60),side=dict(hz=.56),office=dict(hz=.5,fog=(30,60,.45)),jetair=dict(),jetside=dict(near=140),land=dict(ink=.7,fog=(900,1500,.5),near=1500,hz=.1),hangar=dict(hz=.5,fog=(40,120,.35)),trolley=dict(),rain=dict(hz=.6,mode='rain',tint=(.80,.86,.98),fogc=(176,186,200)),vault=dict(),scale0=dict(),beam=dict(),pand=dict(),panr=dict(),rampc=dict(hz=.5),runway=dict(hz=.62,near=140),three=dict(hz=.35),hillsc=dict(hz=.62,mode='morn',fog=(120,600,.5),near=160),cabinf=dict(shadow=-1.),seatmap=dict(ink=.7),counter=dict(hz=.5),window=dict(),fuel=dict(hz=.6),share=dict(hz=.5),ledger=dict(),home=dict(hz=.55),phonet=dict(),lounge=dict(hz=.55),dusk=dict(hz=.62,mode='dusk',tint=(1.02,.90,.92),fogc=(240,190,180)),city=dict(hz=.72,mode='dusk',near=200,fog=(90,260,.45),fogc=(240,186,176),tint=(1.03,.92,.94)))
def run(n,W,H):
    d=load(f'p/{n}.exr',W,H); c=C[n]; nr=c.get('near',75)
    if nr!=75: d['z']=d['z']; 
    k=75/nr; z0=d['z']; d=dict(d,z=z0*k); f=c.get('fog',(60,420,.62)); img,al,inks=layers(d,seed=(sum(map(ord,n))%97),fog=(f[0]*k,f[1]*k,f[2]),fogc=c.get('fogc',(206,220,232)),tint=c.get('tint'),ink=c.get('ink',1.),shadow=c.get('shadow',.40)); s=None
    if al.min()<250 and n not in('jetair','jetside','beam','pand','panr'): s=np.clip(pigment(sky(H,W+240,H*c.get('hz',.6),3+len(n),c.get('cl',CL),c.get('mode','day')).astype(np.float32),7),0,255).astype(np.uint8)
    return img,al,inks,z0,d['idx'],s
if __name__=='__main__':
    dr='d' in sys.argv; W,H=(1536,864) if dr else (2112,1188); os.makedirs('l',exist_ok=True); T=[]
    for n in [a for a in sys.argv[1:] if a!='d']:
        img,al,ink,z,ix,s=run(n,W,H)
        if not dr: np.savez(f'l/{n}.npz',img=img,al=al,ink=np.stack(ink),z=z.astype(np.float32),ix=ix.astype(np.int16),sky=s if s is not None else np.zeros(1,np.uint8)); print(n,flush=True)
        else:
            a=al[...,None]/255.; b=(s[:,120:120+W] if s is not None else np.full((H,W,3),255.)); o=b*(1-a)+img*a; L=ink[0][...,None]/255.; o=o*(1-.9*L)+.9*L*np.float32([62,38,30]); o=o*paper(H,W,1)/255; o=cv2.resize(o.astype(np.float32),(480,270),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8).copy(); cv2.putText(o,n,(6,16),0,.5,(200,0,0),1); T.append(o[...,::-1])
    if dr:
        while len(T)%4: T.append(T[0]*0)
        cv2.imwrite('a.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]))

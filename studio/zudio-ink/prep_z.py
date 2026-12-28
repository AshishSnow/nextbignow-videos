import sys,os; sys.path.insert(0,'/home/claude/studio/projects/indigo-ink'); from paint import *
CLV=((.16,.30,.62),(.80,.22,.70),(.45,.52,.50),(.95,.62,.52),(.05,.74,.46))
C=dict(street=dict(hz=.62),gali=dict(hz=.62),rail=dict(hz=.5),desk=dict(),billb=dict(hz=.62),walk=dict(hz=.62),mall=dict(),vanity=dict(),geneva=dict(hz=.55,near=170,fog=(150,700,.45)),airport=dict(hz=.62),mandap=dict(hz=.62,mode='dusk',tint=(1.02,.95,.95),fogc=(240,196,186)),bench=dict(hz=.5),lipcity=dict(hz=.40,near=110,fog=(110,420,.5)),sold=dict(hz=.5),zin=dict(),lip=dict(),phone=dict(),scoot=dict())
def run(n,W,H):
    d=load(f'p/{n}.exr',W,H); c=C[n]; k=75/c.get('near',75); z0=d['z']; d=dict(d,z=z0*k); f=c.get('fog',(60,420,.62)); img,al,inks=layers(d,seed=(sum(map(ord,n))%97),fog=(f[0]*k,f[1]*k,f[2]),fogc=c.get('fogc',(206,220,232)),tint=c.get('tint'),ink=c.get('ink',1.),shadow=c.get('shadow',.40)); s=None
    if al.min()<250 and n not in('lip','phone','scoot'): s=np.clip(pigment(sky(H,W+240,H*c.get('hz',.6),3+len(n),CLV,c.get('mode','day')).astype(np.float32),7),0,255).astype(np.uint8)
    return img,al,inks,z0,d['idx'],s
dr='d' in sys.argv; W,H=(594,1056) if dr else (1188,2112); T=[]
for n in [a for a in sys.argv[1:] if a!='d']:
    img,al,ink,z,ix,s=run(n,W,H)
    if not dr: np.savez(f'l/{n}.npz',img=img,al=al,ink=np.stack(ink),z=z.astype(np.float32),ix=ix.astype(np.int16),sky=s if s is not None else np.zeros(1,np.uint8)); print(n,flush=True)
    else:
        a=al[...,None]/255.; b=(s[:,24:24+W] if s is not None else np.full((H,W,3),255.)); o=b*(1-a)+img*a; L=ink[0][...,None]/255.; o=o*(1-.9*L)+.9*L*np.float32([62,38,30]); o=o*paper(H,W,1)/255; o=cv2.resize(o.astype(np.float32),(378,672),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8).copy(); cv2.putText(o,n,(6,16),0,.5,(200,0,0),1); T.append(o[...,::-1])
if dr:
    while len(T)%6: T.append(T[0]*0)
    cv2.imwrite('a.jpg',np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))

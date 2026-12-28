"""re-draw the frames that changed (ink wipes, tea price scene)"""
exec(open('film_n.py').read().split("if __name__=='__main__':\n    m=ARG[1]")[0])
F_=set()
for i in SOFT: a=SC[i][0]; F_|=set(range(math.ceil(a*FPS-1e-6),math.ceil((a+.5)*FPS)))
F_|=set(range(math.ceil(SC[30][0]*FPS-1e-6),math.ceil(SC[31][0]*FPS)+1)); F_|=set(range(math.ceil(SC[43][0]*FPS-1e-6),math.ceil((A(424)-.05)*FPS))); L=sorted(F_); os.makedirs('work/pt',exist_ok=True); print(len(L))
for f in [q for q in L if not os.path.exists(f'work/pt/{q:05d}.png')]: cv2.imwrite(f'work/pt/{f:05d}.png',cv2.cvtColor(frame(f/FPS),cv2.COLOR_RGBA2BGR),[cv2.IMWRITE_PNG_COMPRESSION,1])

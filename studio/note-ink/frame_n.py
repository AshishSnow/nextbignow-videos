import sys; sys.path.insert(0,'/home/claude/studio/projects/indigo-ink'); src=open('/home/claude/studio/projects/indigo-ink/film.py').read(); head=src[:src.index("exec(open(D+'scenes_ink.py')")].replace("projects/indigo-ink/'","projects/note-ink/'").replace("PL+f'o/tt_{n}.png'","D+f'o/tt_{n}.png'"); exec(head)
v=open('/home/claude/studio/projects/zudio-ink/film_v.py').read(); exec(v[v.index("def fillp("):v.index("def a_strip")]); exec(v[v.index("def put("):v.index("def place(")])
def a_note(c,w,h,arg):
    fillp(c,poly((5,h*.16),(w*.5,5),(w-5,h*.14),(w-5,h*.88),(w*.5,h-h*.12),(5,h-5)),(150,208,140),4,True,.05); k=P((62,120,70)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(3); c.drawPath(poly((w*.07,h*.26),(w*.5,h*.14),(w*.93,h*.24),(w*.93,h*.80),(w*.5,h*.76),(w*.07,h*.86)),k); c.drawCircle(w*.5,h*.45,h*.24,P((240,246,214))); txt(c,'₹',w*.5,h*.58,h*.38,(40,96,56))
ART=dict(note=a_note)
def scene_(t):
    o=lay('island'); out=base('island',t); onq(out,o,'b',900,470,(('1 AAM',150,205,INK,'Bold'),('₹1000',190,400,ORG,'Bold')))
    L=[('g3',2,1,'up'),('g1',5,1,'up'),('g0',0,1,'up'),('g2',4,-1,'up'),('g4',6,1,'up'),('g5',1,-1,'up'),('g6',3,-1,'up'),('g8',2,-1,'up'),('g7',4,1,'up')]
    [man(out,o,k,kd,t,f,False,ps_) for k,kd,f,ps_ in sorted(L,key=lambda q:-o.j[q[0]][0][2])]; man(out,o,'g9',5,0,-1,False,'stand')
    r=np.random.default_rng(8); hx,hy,_=o.j['hh'][0]
    for i in range(46):
        u=((i*.6180339+t*.10)%1); sx=hx+(r.uniform(-1,1)*.10+(r.uniform(-1,1))*.40*u**.8)*CW; y=hy+20+u*CH*.42; s=.50+.40*u*r.uniform(.6,1.1); put(out,art('note',150,84),sx+18*math.sin(t*2+i),y,r.uniform(-60,60)+25*math.sin(t*3+i),s)
    return out
def rend(t=0):
    o=scene_(t); im=cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA); im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); a,s,c=sk(im); birds(c,t,4,400,1000,40)
    c.save(); c.translate(1300,190); c.rotate(-.8); tt(c,'na',0,-44,64,INK); tt(c,'nb',0,64,92,ORG); c.restore(); label(c,'Ek chhota sa tapu',t,-9) if 0 else None
    f=F('Medium',34); q='Har aadmi ko ₹900 aur mile. Par aam to wahi 10 hain.'; w=f.measureText(q)+44; c.drawRoundRect(skia.Rect.MakeXYWH(960-w/2,974,w,60),10,10,P((253,247,230),.94)); c.drawString(q,960-w/2+22,1015,f,P(INK)); brand(c); s.flushAndSubmit(); return a
exec(src[src.index('def brand('):src.index('\n',src.index('def brand('))])
cv2.imwrite('Note-Style-Frame.jpg',cv2.cvtColor(rend(0.),cv2.COLOR_RGBA2BGR),[1,94])

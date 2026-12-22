"""Voice + quiet designed SFX on cuts and reveals. No music."""
import numpy as np, os, audiokit as A, render_f251 as R
A.set_duration(R.DURATION); fx=np.zeros((A.N,2)); S={f.__name__:(R.Sc(i),t0) for t0,i,f,t1 in R.CUTS}
for t0,i,f,t1 in R.CUTS[1:]:
    A.place(fx,A.whoosh(.32),t0-.12,.05)
def at(n,tok,snd,g,nn=1,d=-.12): A.place(fx,snd,S[n][0].w(tok,nn)+d,g)
pop=lambda:A.pop(800,400)
for n,k in (('s_hook','touch'),('s_hook','camera'),('s_hook','internet'),('s_down','website'),('s_down','payment'),('s_specs','चार'),('s_specs','एक'),('s_specs','आठ'),('s_specs','आगे'),('s_home','बेटी'),('s_home','गाँव'),('s_shop','tv'),('s_shop','smartphone'),('s_shop','feature'),('s_shop','power'),('s_said','ringing'),('s_cost','ग्यारह'),('s_nov','distributor'),('s_nov','sale'),('s_side','supplier')): at(n,k,pop(),.07)
for n,k in (('s_craze','सात'),('s_paid','तीस'),('s_adcom','तीन'),('s_wait','दो'),('s_cost','नौ'),('s_mult','बारह'),('s_june','delivery'),('s_2240','दो'),('s_50k','पचास'),('s_irony','पचहत्तर'),('s_lesson','इसका'),('s_white','adcom'),('s_down','गायब')): at(n,k,A.boom(1.1,60,30),.11)
for n in ('s_turn','s_who','s_50k'): A.place(fx,A.boom(1.3,52,26),S[n][1]+(0 if n!='s_turn' else 0),.09)
at('s_click','बैठ',A.buzz(),.07); at('s_down','police',A.buzz(),.05)
b=S['s_white'][0].w('खुरचा')-.35                                  # scratching
for i in range(9): A.place(fx,A.hp(A.rng.standard_normal(A.sec(.09)),2500)*np.hanning(A.sec(.09)),b+i*.16,.05,(-1)**i*.3)
for n,k in (('s_noida','ringing'),): at(n,k,A.bell(1568,1.0),.05)
at('s_court','high',A.thump(),.12,d=.25); at('s_ans','business',A.ding(),.06); 
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo.wav',None))

"""Voice + quiet designed SFX. No music."""
import numpy as np, audiokit as A, scenes_z as R
A.set_duration(R.DURATION); fx=np.zeros((A.N,2)); S={f.__name__:(R.Sc(i),t0) for t0,i,f,t1 in R.CUTS}
for t0,i,f,t1 in R.CUTS[1:]: A.place(fx,A.whoosh(.32),t0-.12,.05)
def at(n,tok,snd,g,nn=1,d=-.12): A.place(fx,snd,S[n][0].w(tok,nn)+d,g)
def snip(): return A.whoosh(.10)
for k in ('zudio','पाँच','t-shirt','बेच','होगा'): at('s_hook',k,A.thump(),.10,d=.2)
for i in range(16): A.place(fx,A.pop(520+i*22,240),S['s_min'][1]+.05+i*.06,.025)
at('s_min','नब्बे',A.boom(1.1,60,30),.14)
P_='s_then तब|s_then आधी|s_online online|s_online बेचता|s_kaise सस्ते|s_gen india|s_gen simone|s_tata tata|s_tata यहीं|s_lak छोटी|s_lak makeup|s_lak घर|s_us बड़ी|s_fy सस्ती|s_star star|s_star राशन|s_star कपड़ों|s_khel ख़र्चे|s_tag price|s_brand हर|s_doc लिखती|s_doc online|s_ads दोस्त|s_s4 तब|s_s4 मौक़ा|s_new नई|s_new आज|s_utha उठा|s_loop गोदाम|s_loop sale|s_loop ज़रूरत|s_1000 नौ|s_riv yousta|s_riv style|s_riv intune|s_les माल|s_les जो|s_lip2 याद|s_17 कपड़ों'
for q in P_.split('|'): n,k=q.split(); at(n,k,A.pop(800,400),.07)
for n,k in (('s_lak','lakmé'),('s_sold','करोड़'),('s_money','धंधा'),('s_street','westside'),('s_noel','सिर्फ़'),('s_big','महंगे'),('s_where','westside'),('s_new','साढ़े'),('s_1000','हज़ारवीं'),('s_17','lipstick')): at(n,k,A.boom(1.0,60,30),.10)
at('s_sold','बेच',A.thump(),.16); at('s_us','ही',A.thump(),.14,d=-.2); at('s_big','महंगे',A.thump(),.12)
at('s_online','नहीं',A.buzz(),.05); at('s_noel','नहीं',A.buzz(),.045); at('s_fy','किसी',A.buzz(),.04); at('s_deliv','कमाई',A.buzz(),.04)
at('s_sale','दूर',A.whoosh(.5),.10); at('s_sale','दूर',A.boom(1.0,54,24),.11,d=.35)
for i in range(10): A.place(fx,A.ding(),S['s_money'][1]+.45+i*.09,.014)
for i in range(5): A.place(fx,A.thump(),S['s_five'][0].w('पाँचों')-.33+i*.17,.15)
for n in ('s_rem','s_fail','s_chal'): A.place(fx,A.boom(1.3,52,26),S[n][1],.09)
at('s_where','zudio',A.ding(),.05,d=.1)
for n,k,d in (('s_brand','हिस्सा',0),('s_deliv','delivery',.35),('s_ads','ads',.3),('s_s4','sale',.35),('s_les','हटाओ',-.1)): at(n,k,A.whoosh(.12),.14,d=d-.10); at(n,k,A.pop(2400,1500),.10,d=d-.02); at(n,k,A.thump(),.10,d=d+.4)
for i in range(8): at('s_deliv','तीन',A.ding(),.014,d=.4+i*.28)
at('s_1000','जैसे',A.ding(),.05); at('s_ads','ad',A.ding(),.05,nn=2) if 0 else None
for i in range(17): at('s_17','सत्रह',A.pop(600+i*25,300),.035,d=-.3+abs(i-8)*.045+.01*i)
at('s_17','सत्रह',A.boom(1.2,56,26),.12,d=-.2)
end=R.WORDS[-1][2]; A.place(fx,A.boom(1.0,60,30),end+.35,.10); A.place(fx,A.ding(),end+.95,.05)
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo.wav',None))

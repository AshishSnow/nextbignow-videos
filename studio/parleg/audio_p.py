"""Voice + quiet designed SFX. No music."""
import numpy as np, audiokit as A, scenes_p as R
A.set_duration(R.DURATION); fx=np.zeros((A.N,2)); S={f.__name__:(R.Sc(i),t0) for t0,i,f,t1 in R.CUTS}
for t0,i,f,t1 in R.CUTS[1:]: A.place(fx,A.whoosh(.32),t0-.12,.05)
def at(n,tok,snd,g,nn=1,d=-.12): A.place(fx,snd,S[n][0].w(tok,nn)+d,g)
P_='''s_hook पीछे|s_then सौ|s_then 2021|s_27 दाम|s_hid वज़न|s_1929 vile|s_1929 बारह|s_name toffee|s_name इलाक़े|s_rich बाहर|s_rich महँगा|s_rich सबके|s_copy copy|s_copy glucose|s_copy दुकानदार|s_1982 parle|s_girl nagpur|s_girl sudha|s_50p आटा|s_50p चीनी|s_50p थोड़ा|s_50p चार|s_crash छह|s_back दाम|s_back याद|s_cost दाम|s_steps अट्ठासी|s_steps थोड़ा|s_kg चालीस|s_shr दाम|s_shr माल|s_six छह|s_coin दिया|s_coin packet|s_45 सिर्फ़|s_gst 2025|s_gst वापस|s_gst बदले|s_cut3 ग्यारह|s_cut3 बारह|s_cut3 सत्रह|s_ind पूरी|s_ind maggi|s_lock क्या|s_trust पाँच|s_trust कुछ|s_shop याद|s_shop बदलो|s_cust दाम|s_cust तिरासी|s_end उठाओ|s_end comment'''
for q in P_.split('|'): n,k=q.split(); at(n,k,A.pop(800,400),.07)
for n,k in (('s_then','पचपन'),('s_27','एक'),('s_27','आधे'),('s_why','पचास'),('s_rich','1939'),('s_50p','पचास'),('s_back','चार'),('s_kg','नब्बे'),('s_shr','shrink'),('s_45','चालीस'),('s_gst','पचपन'),('s_dec','तीस'),('s_cut3','दाम'),('s_ind','सत्तर'),('s_lock','सबसे'),('s_trust','पंद्रह'),('s_cust','बीस')): at(n,k,A.boom(1.0,60,30),.10)
c=S['s_1982'][0]; A.place(fx,A.boom(1.0,60,30),c.w('parle',2)-.12,.11)
at('s_crash','चालीस',A.boom(1.4,54,24),.15,d=-.2); at('s_crash','चालीस',A.thump(),.12,d=.2)
for i in range(9): A.place(fx,A.whoosh(.2),S['s_crash'][0].w('लोगों')-.2+i*.12,.03)
for n in ('s_mist','s_fifty'): A.place(fx,A.boom(1.3,52,26),S[n][1],.09)
at('s_girl','company',A.buzz(),.05,d=.2); at('s_coin','छुट्टा',A.buzz(),.05); at('s_coin','सिक्का',A.ding(),.05); at('s_fifty','पचास',A.bell(1568,1.0),.04); at('s_gst','बढ़ाने',A.ding(),.04); at('s_end','subscribe',A.ding(),.05)
g=S['s_lock'][1]+.45
for i in range(21): A.place(fx,A.pop(500+i*12,300),g+i*.13+.2,.03)
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo.wav',None))

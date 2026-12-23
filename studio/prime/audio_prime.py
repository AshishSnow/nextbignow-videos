"""Voice + quiet designed SFX on cuts and reveals. No music."""
import numpy as np, audiokit as A, render_prime as R
A.set_duration(R.DURATION); fx=np.zeros((A.N,2)); S={f.__name__:(R.Sc(i),t0) for t0,i,f,t1 in R.CUTS}
for t0,i,f,t1 in R.CUTS[1:]: A.place(fx,A.whoosh(.32),t0-.12,.05)
def at(n,tok,snd,g,nn=1,d=-.12): A.place(fx,snd,S[n][0].w(tok,nn)+d,g)
pop=lambda:A.pop(800,400)
P_='''s_open धीरे|s_line prime|s_line लंबी|s_price uk|s_fame popular|s_fame arsenal|s_fame barcelona|s_fame bayern|s_fame ufc|s_fame सबके|s_who logan|s_box draw|s_box ksi|s_live तीसरी|s_live prime|s_fans करोड़ों|s_rules asda|s_rules तीन|s_rules aldi|s_rules flavour|s_resale दाम|s_resale दो|s_resale बीस|s_status status|s_status online|s_23 हर|s_deals official|s_deals arsenal|s_deals barcelona|s_deals bayern|s_deals second|s_bn bottle|s_race gatorade|s_race powerade|s_race prime|s_w1 हर|s_w2 try|s_w2 असली|s_w3 energy|s_w3 काफ़ी|s_w3 बच्चे|s_31p नया|s_case bottle|s_case अलग|s_india prime|s_india india|s_india jio|s_india mrbeast|s_399 प्यार|s_399 पचास|s_who_buys हज़ारों|s_who_buys कितने|s_aus australia|s_logan logan|s_logan माना|s_today आज|s_les पहली|s_les दूसरी|s_hype customer|s_end पी|s_end comment'''
for q in P_.split('|'): n,k=q.split(); at(n,k,pop(),.07)
for n,k in (('s_line','ख़त्म'),('s_price','दस'),('s_fame','दस'),('s_crash','तैंतीस'),('s_who','दुश्मन'),('s_y1','दो'),('s_30','तीस'),('s_resale','सौ'),('s_deals','super'),('s_bn','चार'),('s_w2','बार-बार'),('s_drop','आधी'),('s_31p','इकतीस'),('s_71','इकहत्तर'),('s_case','साढ़े'),('s_forbes','छिहत्तर'),('s_aus','दिवालिया'),('s_aus','पचास'),('s_logan','सौ'),('s_hype','product'),('s_399','तीन')): at(n,k,A.boom(1.1,60,30),.11)
for n in ('s_how','s_turn','s_q'): A.place(fx,A.boom(1.3,52,26),S[n][1],.09)
at('s_w1','line',A.buzz(),.05,d=.25); at('s_w1','resale',A.buzz(),.05,d=.25); at('s_w3','रोक',A.buzz(),.06); at('s_india','बंद',A.buzz(),.06)
at('s_case','case',A.thump(),.12); at('s_live','drink',A.ding(),.05); at('s_bn','सोने',A.bell(1568,1.0),.05); at('s_end','subscribe',A.ding(),.05)
c=S['s_w2'][0].w('photo'); A.place(fx,A.hp(A.rng.standard_normal(A.sec(.05)),3000)*np.hanning(A.sec(.05)),c,.07); A.place(fx,A.hp(A.rng.standard_normal(A.sec(.04)),3000)*np.hanning(A.sec(.04)),c+.09,.06)
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo.wav',None))

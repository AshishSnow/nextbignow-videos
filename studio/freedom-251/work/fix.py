import json,soundfile as sf,numpy as np,scipy.signal as ss
from faster_whisper import WhisperModel
a,sr=sf.read('work/vo.wav',dtype='float32');a=ss.resample_poly(a,1,3).astype(np.float32);m=WhisperModel('small',compute_type='int8',cpu_threads=2)
W=json.load(open('work/whisper.json'))
for g0,g1 in ((61,68.5),(246,252.6),(279.2,290),(289,299),(297.5,307),(345,353.2),(386,396)):
    s,_=m.transcribe(a[int(g0*16000):int(g1*16000)],language='hi',word_timestamps=True,condition_on_previous_text=False,temperature=0,no_repeat_ngram_size=4)
    n=[[w.word.strip(),round(g0+w.start,3),round(g0+w.end,3)] for x in s for w in x.words]
    n=[w for w in n if len(w[0])<20]
    print(g0,g1,' '.join('%s@%.1f'%(w[0],w[1]) for w in n),flush=True)
    if n: W=[w for w in W if not(n[0][1]-.05<=w[1]<=n[-1][2])]+n
W=[w for w in W if len(w[0])<20]; W.sort(key=lambda x:x[1]); json.dump(W,open('work/whisper.json','w'),ensure_ascii=False); print(len(W))

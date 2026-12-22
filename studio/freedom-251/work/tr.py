import soundfile as sf, numpy as np, json, scipy.signal as ss
from faster_whisper import WhisperModel
a,sr=sf.read('work/vo.wav',dtype='float32')
a=ss.resample_poly(a,1,3).astype(np.float32)
m=WhisperModel('small',compute_type='int8',cpu_threads=2)
out=[]
W=25.0; t=0.0; L=len(a)/16000
while t<L:
    seg=a[int(t*16000):int((t+W+1)*16000)]
    s,_=m.transcribe(seg,language='hi',word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
    for x in s:
        for w in x.words:
            if w.start< W-0.3 or t+W>=L:
                out.append([w.word.strip(),round(t+w.start,3),round(t+w.end,3)])
    # restart near the last word end below W
    t+=W-0.3 if t+W<L else W
    print(round(t,1),len(out),flush=True)
json.dump(out,open('work/whisper.json','w'),ensure_ascii=False)

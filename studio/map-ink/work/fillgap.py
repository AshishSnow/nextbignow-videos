import json,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
w,sr=sf.read('work/vo.wav'); a=resample_poly(w,1,3).astype(np.float32); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2); A=json.load(open('work/whisper.json'))
def seg(s,e):
    o=[]; x=a[int(s*16000):int(e*16000)]
    for q in m.transcribe(x,language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0]: o+=[[k.word.strip(),round(k.start+s,3),round(k.end+s,3)] for k in q.words]
    return o
for s,e in((89.4,101.0),(168.2,179.2)):
    n=seg(s,e); print(' '.join(f'{x}@{y}' for x,y,_ in n)); A=[q for q in A if not(s-.05<=q[1]<e-.3)]+[q for q in n if q[1]<e-.3]
A.sort(key=lambda q:q[1]); json.dump(A,open('work/whisper.json','w'),ensure_ascii=False)

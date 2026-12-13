import json, subprocess, numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg','-v','error','-i','work/voice.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
m = WhisperModel('small', compute_type='int8')
segs,_ = m.transcribe(a, word_timestamps=True, language='en')
W=[]
for s in segs:
    for w in s.words: W.append([w.word.strip(), round(w.start,3), round(w.end,3)])
json.dump(W, open('work/align.json','w'))
print(' '.join(f"{w}@{s}" for w,s,e in W))

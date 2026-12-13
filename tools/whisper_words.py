import soundfile as sf, json
from faster_whisper import WhisperModel
a,sr=sf.read('a.wav',dtype='float32')
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
segs,_=m.transcribe(a,language='ar',word_timestamps=True,beam_size=5)
W=[]
for s in segs:
    print(s.text)
    for w in s.words: W.append([w.word.strip(),round(w.start,2),round(w.end,2)])
json.dump(W,open('words.json','w'),ensure_ascii=False); print(W)

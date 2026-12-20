"""Offline Chinese narration. Model files stay outside the project."""
import sys,wave
from pathlib import Path
import numpy as np
import sherpa_onnx as so
from voice import lines

def generate(script,folder,model):
    dest=Path(folder)
    dest.mkdir(exist_ok=True,parents=True)
    m=Path(model)
    v=so.OfflineTtsVitsModelConfig(model=str(m/'model.onnx'),tokens=str(m/'tokens.txt'),
        lexicon=str(m/'lexicon.txt'),dict_dir=str(m/'dict'),noise_scale_w=.55)
    tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=v,num_threads=3)))
    for i,text in enumerate(lines(script)):
        audio=tts.generate(text,sid=0,speed=1.02 if text.endswith('？') else 1.06)
        rate=audio.sample_rate
        a=np.asarray(audio.samples,dtype=float)
        idx=np.flatnonzero(abs(a)>.006)
        if not idx.size: raise ValueError(text)
        a=a[max(0,idx[0]-rate//20):idx[-1]+rate//10]
        a=np.pad(a,(0,int(rate*(.42 if text.endswith('？') else .24))))
        with wave.open(str(dest/f'{i:03}.wav'),'wb') as out:
            out.setparams((1,2,rate,0,'NONE',''))
            out.writeframes((np.clip(a,-1,1)*31000).astype('<i2').tobytes())

if __name__=='__main__': generate(*sys.argv[1:])

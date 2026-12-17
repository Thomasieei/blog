import time, threading, subprocess, sys, json, copy, inspect
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write, read
from pocket_tts import TTSModel
class VoiceEngine:
 def __init__(self):
  self.model=TTSModel.load_model(language="french")
  self.states={}; self.lock=threading.Lock()
 def generate(self,text,path,voice="estelle"):
  if not isinstance(text,str) or not text.strip() or len(text)>2000: raise ValueError("Invalid text")
  if voice not in ("estelle","marius"): raise ValueError("Unknown voice")
  with self.lock:
   if voice not in self.states:self.states[voice]=self.model.get_state_for_audio_prompt(voice)
   audio=self.model.generate_audio(copy.deepcopy(self.states[voice]),text).detach().cpu().numpy()
   assert audio.ndim==1 and len(audio)>0 and np.isfinite(audio).all()
   write(str(path),self.model.sample_rate,np.clip(audio,-1,1))
   return len(audio)/self.model.sample_rate
PHRASES=["Bonjour, comment allez-vous ?","Attention, derrière toi !","Le village est en danger.","Je vais chercher du bois.","Nous devons partir maintenant.","Merci pour ton aide.","Le soleil se couche.","Cette épée est magnifique.","Tu as trouvé un trésor.","Reste près de moi.","La forêt est silencieuse.","Quel étrange pouvoir !","Je ne comprends pas.","Le capitaine nous attend.","Il faut protéger le camp.","Bienvenue à la taverne.","Nous avons gagné !","Ne perds pas espoir.","Le chemin est encore long.","À demain, mon ami."]
def main(root):
 root=Path(root);root.mkdir(parents=True,exist_ok=True)
 t=time.perf_counter();engine=VoiceEngine();load=time.perf_counter()-t
 for bad in ("","  ",None):
  try:engine.generate(bad,root/"bad.wav")
  except ValueError:pass
  else:raise AssertionError("invalid accepted")
 try:engine.generate("Bonjour",root/"bad.wav","unknown")
 except ValueError:pass
 else:raise AssertionError("unknown voice accepted")
 rows=[]
 for i,p in enumerate(PHRASES):
  voice="estelle" if i%2==0 else "marius"
  cold=root/f"cold_{i:02}.wav"; warm=root/f"warm_{i:02}.wav"
  t=time.perf_counter();subprocess.run(["pocket-tts","generate","--language","french","--voice",voice,"--text",p,"--output-path",str(cold)],check=True,timeout=120);c=time.perf_counter()-t
  t=time.perf_counter();duration=engine.generate(p,warm,voice);w=time.perf_counter()-t
  for path in (cold,warm):
   rate,a=read(path);assert rate==24000 and a.size>0 and np.isfinite(a).all() and np.max(np.abs(a.astype(float)))>0
  rows.append(dict(text=p,voice=voice,cold=c,warm=w,duration=duration))
  (root/"benchmark.json").write_text(json.dumps(dict(load=load,rows=rows),ensure_ascii=False,indent=2))
 print("BENCHMARK",load,sum(x["cold"] for x in rows),sum(x["warm"] for x in rows))
 assert len(engine.states)==2
if __name__=="__main__":main(sys.argv[1])

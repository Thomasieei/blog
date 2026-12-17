import hashlib,json,os,tempfile,threading,wave
from pathlib import Path
class VoiceCache:
 def __init__(self,root,engine,version):
  self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True);self.engine=engine;self.version=version;self.lock=threading.Lock()
 def valid(self,p):
  try:
   with wave.open(str(p)) as w:return w.getframerate()==24000 and w.getnchannels()==1 and w.getnframes()>0 and len(w.readframes(w.getnframes()))==w.getnframes()*w.getsampwidth()
  except (OSError,EOFError,wave.Error):return False
 def get(self,text,voice='estelle'):
  if not isinstance(text,str) or not text.strip() or len(text)>2000:raise ValueError('Invalid text')
  if voice not in ('estelle','marius'):raise ValueError('Invalid voice')
  key=hashlib.sha256(json.dumps([self.version,voice,text],ensure_ascii=False).encode()).hexdigest();p=self.root/(key+'.wav')
  with self.lock:
   if self.valid(p):return p,True
   fd,tmp=tempfile.mkstemp(suffix='.wav',dir=self.root);os.close(fd)
   try:
    self.engine.generate(text,tmp,voice)
    if not self.valid(tmp):raise ValueError('Invalid audio')
    os.replace(tmp,p)
   finally:
    if os.path.exists(tmp):os.unlink(tmp)
   return p,False

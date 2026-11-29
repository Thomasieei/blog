from pathlib import Path
from urllib.request import urlopen,Request
from io import BytesIO
from zipfile import ZipFile
from PIL import Image
out=Path('android/app/src/main/assets/art');(out/'hd').mkdir(parents=True,exist_ok=True);(out/'painted').mkdir(parents=True,exist_ok=True)
def get(url):
 return ZipFile(BytesIO(urlopen(Request(url,headers={'User-Agent':'Royaume-du-Cristal/2.0 asset collection'}),timeout=90).read()))
with get('https://annomotion.studio/packs/fantasy-rpg-item-icons/download') as z:
 im=Image.open(BytesIO(z.read('am_free_rpg_icons.psd'))).convert('RGBA');assert im.size==(6144,2048)
 for i in range(48):
  x=(i%12)*512;y=(i//12)*512;tile=im.crop((x,y,x+512,y+512));tile.thumbnail((192,192),Image.Resampling.LANCZOS);tile.save(out/'hd'/f'{i:02}.png',optimize=True)
 (out/'hd'/'LICENCE.txt').write_bytes(z.read('LICENCE.txt'))
with get('https://opengameart.org/sites/default/files/fantasy_rpg_icons.zip') as z:
 for f in z.namelist():
  if f.startswith('icon_') and f.endswith('.png') and '/' not in f:
   im=Image.open(BytesIO(z.read(f))).convert('RGBA');im.save(out/'painted'/f,optimize=True)
(out/'painted'/'LICENCE.txt').write_text('Drummyfish, Fantasy RPG Icons, CC0 1.0, https://opengameart.org/content/fantasy-rpg-icons-0')
print('Painted art:',len(list(out.rglob('*.png'))),'PNG')

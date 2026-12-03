from pathlib import Path
from PIL import Image
import hashlib,json,struct,base64,shutil,io
ROOT=Path.cwd()
BR=ROOT/'ex-brand/design/v2.0'
OUT=BR/'rollout/v2.4'
SRC=BR/'web/v2.1'
DIFF=BR/'products/ex-diff/v2.4'
SIZES=(16,24,32,48,64,128,256,512,1024)
PRODUCTS=['ex-shell','ex-db','ex-office','ex-toolbox','ex-remote','ex-network','ex-cdc','ex-diff','ex-mail','ex-battle','ex-pilot','ex-design','ex-vision','ex-word','ex-excel','ex-powerpoint']
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def png(im,p):im.save(p,format='PNG',optimize=True)
def rgba(p):return Image.open(p).convert('RGBA')
def fitted(im,n,margin=0.86):
 im=im.crop(im.getbbox());side=round(n*margin);ratio=min(side/im.width,side/im.height)
 im=im.resize((max(1,round(im.width*ratio)),max(1,round(im.height*ratio))),Image.Resampling.LANCZOS)
 out=Image.new('RGBA',(n,n));out.alpha_composite(im,((n-im.width)//2,(n-im.height)//2));return out
def icns(d,imgs):
 types=[(b'icp4',16),(b'icp5',32),(b'icp6',64),(b'ic07',128),(b'ic08',256),(b'ic09',512),(b'ic10',1024),(b'ic11',32),(b'ic12',64),(b'ic13',256),(b'ic14',512)]
 body=b''.join(t+struct.pack('>I',8+len(imgs[n]))+imgs[n] for t,n in types)
 d.write_bytes(b'icns'+struct.pack('>I',len(body)+8)+body)
def exports(im,d,margin=.86):
 d.mkdir(parents=True,exist_ok=True)
 imgs={}
 for n in SIZES:
  canvas=fitted(im,n,margin)
  p=d/f'{n}.png';png(canvas,p);imgs[n]=p.read_bytes()
 # Preserve exact PNG frames and seven size entries, including 256 encoded as zero.
 frames=[16,24,32,48,64,128,256];offset=6+16*len(frames);headers=[];chunks=[]
 for n in frames:
  data=imgs[n];headers.append(struct.pack('<BBBBHHII',n%256,n%256,0,0,1,32,len(data),offset));chunks.append(data);offset+=len(data)
 (d/'icon.ico').write_bytes(struct.pack('<HHH',0,1,len(frames))+b''.join(headers)+b''.join(chunks))
 icns(d/'icon.icns',imgs)
 for p in d.glob('*'):
  if p.suffix in ('.png','.ico','.icns'):
   with Image.open(p) as v:v.load()
 return {p.name:h(p) for p in sorted(d.iterdir()) if p.is_file()}
def main():
 web=json.loads((SRC/'manifest.json').read_text())
 prev=json.loads((BR/'products/ex-diff/v2.3/manifest.json').read_text())
 old=BR/'products/ex-diff/v2.3/native.png'; assert h(old)==prev['files']['native.png']
 assert h(SRC/'ex-shell.png')==web['files']['ex-shell.png']
 candidate=ROOT/'diff-candidate.png'
 assert rgba(candidate).size==rgba(old).size
 # Both arrow glyphs and the bottom half must be byte-identical to the approved original.
 a=rgba(old);c=rgba(candidate)
 assert a.crop((0,186,384,384)).tobytes()==c.crop((0,186,384,384)).tobytes()
 for y in range(112,186):
  for x in range(100,299):
   v=a.getpixel((x,y))
   if v[0]>120 and v[1]>120:assert v==c.getpixel((x,y))
 assert a.getchannel('A').tobytes()==c.getchannel('A').tobytes()
 DIFF.mkdir(parents=True,exist_ok=True);shutil.copyfile(candidate,DIFF/'native.png')
 png(fitted(c,152,.96),DIFF/'ex-diff.png')
 fitted(c,152,.96).save(DIFF/'ex-diff.webp',lossless=True,method=6)
 diffmanifest={'brand':'EX','product':'ex-diff','revision':'2.4','previous_revision':'2.3','scope':'Owner-directed removal of the unique upper-right EX panel to match badge-free V2.1 family; preserve opposing arrows and lower diagonal accent.','input_sha256':h(old),'reference_tile_sha256':h(SRC/'ex-shell.png'),'source_dimensions':[384,384],'files':{p.name:h(p) for p in DIFF.iterdir() if p.is_file()}}
 dump(DIFF/'manifest.json',diffmanifest)
 (DIFF/'README.md').write_text('# EX Diff 2.4\n\nOwner-directed corner-style correction: remove the separate EX panel, match the V2.1 family edge, preserve the approved arrows, blue-violet diagonal band, outline and alpha. V2.3 is immutable. The corrected source is 384 px; larger exports are interpolated.\n')
 manifest={'revision':'2.4','family_revision':'2.0','source_archive':'design/v2.0/web/v2.1','quality':'Verified source-derived raster; family originals are small board crops. Platform dimensions are resampled, not native HD.','products':{}}
 for name in PRODUCTS:
  source=DIFF/'native.png' if name=='ex-diff' else SRC/(name+'.png')
  if name!='ex-diff':assert h(source)==web['files'][source.name],source
  im=rgba(source);d=OUT/'icons'/name
  d.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,d/'source.png')
  png(fitted(im,384),d/'native.png')
  files=exports(im,d)
  # Separate macOS DB safe inset remains in its application-specific packaging.
  if name=='ex-db':
   mac=d/'mac';macfiles=exports(im,mac,margin=.8047)
   files.update({'mac/'+k:v for k,v in macfiles.items()})
  manifest['products'][name]={'source':str(source.relative_to(ROOT/'ex-brand')),'source_sha256':h(source),'source_dimensions':list(im.size),'files':files}
 dump(OUT/'manifest.json',manifest)
 (OUT/'README.md').write_text('# EX Brand application rollout V2.4\n\nSource-pinned transparent application icons for 13 user-facing applications and three Office components. Network Core and other libraries are not rollout targets. V2.1 archived PNGs are verified against their manifest; EX Diff uses the owner-directed V2.4 correction. Exports preserve proportions and use a common transparent inset. The source files are small raster derivatives, not native 1024px designs. iOS uses platform-specific opaque copies at integration. No changes to V1.0/V2.1/V2.2/V2.3 archives.\n')
 # Pin the new product override without editing historical records.
 lock=BR/'REFERENCE_LOCK.json';data=json.loads(lock.read_text());data['product_overrides']['ex-diff']={'revision':'2.4','manifest':'design/v2.0/products/ex-diff/v2.4/manifest.json','source_sha256':h(DIFF/'native.png'),'scope':'Correct the EX Diff upper-right corner panel to match the current badge-free family while retaining approved arrows.'};data['application_rollout']='design/v2.0/rollout/v2.4/manifest.json';dump(lock,data)
 print('verified and exported',len(manifest['products']),'icons')
if __name__=='__main__':main()

"""Build website assets from the checksum-locked EX source; no icon redesign."""
from pathlib import Path
from io import BytesIO
import base64, hashlib, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
REFS={'product-board.png':'c0164e316e6f8cbf3c404e70f7127e57f8bd17ac28c896350ca5b7e36b5adb3e','ex-wordmark.png':'76aede49b5ee5ea7290aa2662a06b87463a5bfc227cf15ac598400968e239cc5'}
MASTER='a4997c8c016c12ab82b12692d9b5e985bb296612b061c66f4bcd41d70a5ae354'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def encoded(im):
    b=BytesIO();im.save(b,format='PNG');return base64.b64encode(b.getvalue()).decode('ascii')
def resized(im,w):return im.resize((w,round(w*im.height/im.width)),Image.Resampling.LANCZOS)
def svg_mark(im):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {im.width} {im.height}" role="img" aria-label="EX"><image width="{im.width}" height="{im.height}" xlink:href="data:image/png;base64,{encoded(im)}"/></svg>\n'
def make():
    for n,h in REFS.items():assert sha(ROOT/'references'/n)==h,n
    source=ROOT/'brand/ex-wordmark-native.png';assert sha(source)==MASTER
    native=Image.open(source).convert('RGBA');a=np.array(native);alpha=a[:,:,3].copy();rgb=a[:,:,:3].astype(np.int16)
    # Theme variants keep source alpha / geometry. Preserve the electric-blue part in light mode.
    blue=(rgb[:,:,2]-rgb[:,:,0]>70)&(rgb[:,:,2]-rgb[:,:,1]>20)
    light=a.copy();light[~blue,:3]=np.array([24,33,47],np.uint8)
    white=a.copy();white[:,:,:3]=255
    black=a.copy();black[:,:,:3]=np.array([15,23,34],np.uint8)
    variants={'on-dark':native,'on-light':Image.fromarray(light),'mono-white':Image.fromarray(white),'mono-black':Image.fromarray(black)}
    out=ROOT/'web';out.mkdir(exist_ok=True)
    for n,im in variants.items():
        assert np.array_equal(np.array(im)[:,:,3],alpha)
        im.save(out/f'ex-mark-{n}.png');(out/f'ex-mark-{n}.svg').write_text(svg_mark(im))
        for w in (256,512,1024):resized(im,w).save(out/f'ex-mark-{n}-{w}.png')
    # Accessible horizontal web lockup: exact shared mark plus independent typeset brand name.
    for n in ('on-dark','on-light'):
        im=variants[n];fg='#F2F5F9' if n=='on-dark' else '#18212F'
        uri=encoded(im)
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 540 104" role="img" aria-label="EX Zone"><image x="12" y="18" width="190" height="68" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{uri}"/><path d="M222 18V86" stroke="{fg}" stroke-opacity=".24"/><text x="246" y="69" font-size="49" font-weight="700" font-family="system-ui, -apple-system, BlinkMacSystemFont, sans-serif" fill="{fg}">EX Zone</text></svg>\n'
        (out/f'ex-zone-lockup-{n}.svg').write_text(svg)
    # The site favicon is made from the locked EX Zone native tile, not a new logo.
    favicon=Image.open(ROOT/'icons/ex-zone/native.png').convert('RGBA')
    for s in (16,32,48,64,180,192,256,512):favicon.resize((s,s),Image.Resampling.LANCZOS).save(out/f'favicon-{s}.png')
    favicon.resize((256,256),Image.Resampling.LANCZOS).save(out/'favicon.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])
    # Source-extracted preview only, no modified app icon colors or geometry.
    sheet=Image.new('RGB',(1100,490),'#eef1f5');d=ImageDraw.Draw(sheet);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18);title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    d.text((30,18),'EX Zone / Website brand resources',font=title,fill='#18212f')
    for i,(name,bg,fg) in enumerate([('on-dark','#151b26','#eef1f5'),('on-light','#ffffff','#18212f'),('mono-white','#151b26','#eef1f5'),('mono-black','#ffffff','#18212f')]):
        x=30+(i%2)*535;y=75+(i//2)*152;d.rounded_rectangle((x,y,x+510,y+132),radius=10,fill=bg);mark=resized(variants[name],205);sheet.paste(mark,(x+22,y+21),mark);d.text((x+248,y+47),name,font=font,fill=fg)
    d.text((30,390),'Favicon / 16, 32, 48 and 64 px',font=font,fill='#18212f');x=32
    for s in (16,32,48,64):
        icon=Image.open(out/f'favicon-{s}.png');sheet.paste(icon,(x,425),icon);x+=s+24
    sheet.save(out/'preview.png')
    manifest={'status':'release-candidate; exact geometry from approved raster mark; theme colors are derived variants; horizontal lockup requires owner review','master_sha256':MASTER,'files':{p.name:sha(p) for p in sorted(out.iterdir()) if p.is_file() and p.name!='manifest.json'}}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print(f'Web files: {len(manifest["files"])}; all mark variants preserve alpha geometry')
if __name__=='__main__':make()

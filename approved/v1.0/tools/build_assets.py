"""Deterministic review exports from the locked artwork. No generative redesign."""
from pathlib import Path
from io import BytesIO
import hashlib, json
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cairosvg
from scipy.ndimage import distance_transform_edt
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT/'references'; BRAND=ROOT/'brand'; OUT=ROOT/'icons'; REVIEW=ROOT/'review'
HASHES={'product-board.png':'c0164e316e6f8cbf3c404e70f7127e57f8bd17ac28c896350ca5b7e36b5adb3e','ex-wordmark.png':'76aede49b5ee5ea7290aa2662a06b87463a5bfc227cf15ac598400968e239cc5'}
NAMES=['ex-zone','shell-ex','db-ex','toolbox-ex','diff-ex','cdc-ex','office-ex','mail-ex','remote-ex','network-ex','battle-ex','network-core-ex']
BOXES=[(159,201,165,161),(481,200,165,161),(799,200,166,161),(1120,200,167,161),(159,436,165,161),(481,436,166,162),(799,437,166,161),(1120,437,168,161),(159,672,165,165),(478,673,170,165),(797,673,169,165),(1117,673,172,165)]
for name,digest in HASHES.items():
    assert hashlib.sha256((REF/name).read_bytes()).hexdigest()==digest,name+' mismatch'
for p in [OUT,REVIEW]:p.mkdir(exist_ok=True)
board=Image.open(REF/'product-board.png').convert('RGBA'); original=np.array(board.convert('RGB')); updated=original.copy(); svg=(BRAND/'ex-wordmark.svg').read_bytes()
# Extract the selected mark from the exact original image, preserving its actual colors.
# Estimate only the anti-aliased transparency at the boundary; no new letter geometry.
a=np.array(Image.open(REF/'ex-wordmark.png').convert('RGB'))[11:88,26:240].astype('float32')
v=a.max(axis=2); peak=cv2.dilate(v,np.ones((5,5),np.uint8)); bg=np.array([17,20,27],dtype='float32')
alpha=np.where((v>37)&(peak>110),np.clip((v-27)/np.maximum(peak-27,1),0,1),0)
alpha[cv2.erode((v>100).astype('uint8'),np.ones((3,3),np.uint8))>0]=1
ink=np.clip((a-(1-alpha[:,:,None])*bg)/np.maximum(alpha[:,:,None],.001),0,255)
master=Image.fromarray(np.dstack((ink,alpha*255)).round().astype('uint8'),'RGBA')
master.save(BRAND/'ex-wordmark-native.png')
def mark(width):
    return master.resize((width,round(width*master.height/master.width)),Image.Resampling.LANCZOS)
Image.open(BytesIO(cairosvg.svg2png(bytestring=svg,output_width=1024,output_height=round(1024*77/214)))).save(BRAND/'ex-wordmark-vector-trace-1024.png')
# Work at native resolution: only replace isolated old lettering, not the panel.
def replace_mark(rgb,roi,center=False):
    x0,y0,x1,y1=roi; src=rgb[y0:y1,x0:x1]; gray=cv2.cvtColor(src,cv2.COLOR_RGB2GRAY)
    # Include the blue portion of the large original brand symbol.
    sel=(gray>145)
    if center:sel|=(src[:,:,2].astype(int)-src[:,:,0].astype(int)>85)&(src[:,:,1]>115)
    n,lab,stats,_=cv2.connectedComponentsWithStats(sel.astype('uint8'))
    keep=np.zeros_like(sel,dtype='uint8')
    for i in range(1,n):
        cx,cy,cw,ch,area=stats[i]
        if area>=(20 if center else 4) and cx>0 and cy>0 and cx+cw<src.shape[1] and cy+ch<src.shape[0]:keep[lab==i]=255
    ys,xs=np.where(keep>0)
    if not len(xs):raise RuntimeError('No old mark found')
    l,t,r,b=int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1
    # Limit repair to 2 pixels around detected lettering, not the rest of the tile.
    mask=cv2.dilate(keep,np.ones((9 if center else 5,9 if center else 5),np.uint8))
    repaired=cv2.inpaint(src,mask,4 if center else 3,cv2.INPAINT_TELEA)
    if center:
        # Fit a smooth local background to replace the large old monogram's shadow.
        yy,xx=np.mgrid[:src.shape[0],:src.shape[1]]; xx=xx/src.shape[1]; yy=yy/src.shape[0]
        basis=np.stack([np.ones_like(xx),xx,yy,xx*xx,xx*yy,yy*yy],axis=2)
        good=(mask==0)&(gray<100); bad=mask>0
        coef=np.linalg.lstsq(basis[good],src[good],rcond=None)[0]
        fit=np.clip(basis@coef,0,255)
        feather=np.minimum(cv2.distanceTransform(mask,cv2.DIST_L2,5)/3,1)[:,:,None]
        repaired=(src*(1-feather)+fit*feather).round().astype('uint8')
    layer=Image.fromarray(repaired).convert('RGBA'); new=mark(r-l)
    layer.alpha_composite(new,(l,t+(b-t-new.height)//2))
    out=rgb.copy();out[y0:y1,x0:x1]=np.array(layer.convert('RGB'))
    return out,(x0+l,y0+t,r-l,b-t)
records=[]; tiles=[]; allowed=np.zeros(original.shape[:2],bool)
for i,(name,(x,y,w,h)) in enumerate(zip(NAMES,BOXES)):
    # Preserve the approved central product symbols. Only EX Zone has the master EX mark centrally.
    roi=(x+int(w*.68),y+5,x+int(w*.94),y+int(h*.205))
    before=updated.copy();updated,badge=replace_mark(updated,roi);allowed[roi[1]:roi[3],roi[0]:roi[2]]=True
    if i==0:
        roi2=(x+22,y+52,x+140,y+113)
        updated,central=replace_mark(updated,roi2,True);allowed[roi2[1]:roi2[3],roi2[0]:roi2[2]]=True
    # Original outer silhouette: identify dark tile and fill holes, then retain its exact pixels.
    px,py=x-2,y-2; crop=original[py:y+h+2,px:x+w+2]; gray=cv2.cvtColor(crop,cv2.COLOR_RGB2GRAY)
    contours,_=cv2.findContours((gray<165).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    shape=np.zeros(gray.shape,np.uint8);cv2.drawContours(shape,[max(contours,key=cv2.contourArea)],-1,255,-1)
    inside=cv2.erode(shape,np.ones((3,3),np.uint8))>0
    # Smooth only the silhouette alpha; use nearby opaque colors at the edge to avoid a white fringe.
    shape=np.clip((cv2.GaussianBlur(shape.astype('float32')/255,(5,5),.8)-.15)/.7,0,1)
    rgb=updated[py:y+h+2,px:x+w+2].copy()
    nearest=distance_transform_edt(~inside,return_distances=False,return_indices=True)
    rgb[~inside]=rgb[nearest[0][~inside],nearest[1][~inside]]
    tile=Image.fromarray(np.dstack((rgb,(shape*255).round().astype('uint8'))),'RGBA')
    tile=tile.crop(tile.getbbox()); size=max(tile.size); canvas=Image.new('RGBA',(size,size));canvas.alpha_composite(tile,((size-tile.width)//2,(size-tile.height)//2));
    path=OUT/name;path.mkdir(exist_ok=True)
    canvas.save(path/'native.png')
    for n in (16,24,32,48,64,128,256,512,1024):canvas.resize((n,n),Image.Resampling.LANCZOS).save(path/f'{n}.png')
    canvas.resize((256,256),Image.Resampling.LANCZOS).save(path/'icon.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
    tiles.append((name,canvas)); records.append({'product':name,'source_crop':[px,py,w+4,h+4],'native_size':list(canvas.size),'badge_box':badge,'quality':'review raster extraction; upscaled exports are not native HD'})
# Full board is unchanged pixel-for-pixel outside the defined logo work regions.
assert np.array_equal(original[~allowed],updated[~allowed])
Image.fromarray(updated).save(REVIEW/'board-updated.png')
# Review contact sheet: neutral background, real isolated icons, no additional decoration.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',21)
header=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
for dark in (False,True):
    bg='#151c29' if dark else '#edf0f5';fg='#edf0f5' if dark else '#182131'
    sheet=Image.new('RGBA',(1240,880),bg); d=ImageDraw.Draw(sheet)
    d.text((30,22),'EX Series / Locked V1.0 review',font=header,fill=fg)
    for i,(name,tile) in enumerate(tiles):
        cx=155+310*(i%4);cy=88+252*(i//4);pic=tile.resize((185,185),Image.Resampling.LANCZOS)
        sheet.alpha_composite(pic,(cx-92,cy));d.text((cx,cy+205),name,font=font,fill=fg,anchor='mt')
    sheet.convert('RGB').save(REVIEW/('dark.png' if dark else 'light.png'))
(REVIEW/'report.json').write_text(json.dumps({'reference_hashes':HASHES,'outside_logo_regions_pixel_identical':True,'products':records,'status':'review; source-extracted master, optional vector trace and raster extraction pending approval'},indent=2)+'\n')
print('Verified both source hashes; 12 native icons; board pixels outside EX logo regions identical.')

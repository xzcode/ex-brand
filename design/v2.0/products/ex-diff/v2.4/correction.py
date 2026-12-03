from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import statistics,math
b=Path("ex-brand/design/v2.0")
src=Image.open(b/"products/ex-diff/v2.3/native.png").convert("RGBA")
ref=Image.open(b/"web/v2.1/ex-shell.png").convert("RGBA")
box=src.getbbox()
ref=ref.crop(ref.getbbox()).resize((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS)
layer=Image.new("RGBA",src.size);layer.paste(ref,box[:2])
# Sample unchanged tile background near the upper-right patch. Match the color of
# the same rounded tile geometry; keep the exact original arrow and lower body.
def median_delta(rect):
 vals=[[],[],[]]
 for y in range(rect[1],rect[3]):
  for x in range(rect[0],rect[2]):
   a,z=src.getpixel((x,y)),layer.getpixel((x,y))
   if min(a[3],z[3])>245:
    for c in range(3): vals[c].append(a[c]-z[c])
 return [statistics.median(c) for c in vals]
top=median_delta((165,39,193,65))
bottom=median_delta((297,125,337,144))
print("color correction",top,bottom)
mask=Image.new("L",src.size)
d=ImageDraw.Draw(mask)
# Include the whole badge panel and seam, with no overlap onto the arrow.
d.polygon([(170,0),(384,0),(384,161),(352,151),(320,143),(285,137),(246,132),(214,105),(187,59),(171,28)],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(8))
protect=Image.new("L",src.size)
ImageDraw.Draw(protect).polygon([(229,111),(244,112),(294,157),(297,170),(238,206),(229,199),(239,175),(111,175),(108,142),(241,141)],fill=255)
protect=protect.filter(ImageFilter.GaussianBlur(3))
# Use matching tile geometry, preserve exact original outer alpha and edges.
out=src.copy()
for y in range(186):
 for x in range(165,384):
  a=src.getpixel((x,y));v=layer.getpixel((x,y));m=mask.getpixel((x,y))/255
  if m<=0 or not a[3]:continue
  m*=1-protect.getpixel((x,y))/255
  if a[0]>120 and a[1]>120 and y>=112 and x<299:continue
  t=max(0,min(1,(y-40)/90))
  delta=[top[c]*(1-t)+bottom[c]*t for c in range(3)]
  # reference crop may have tiny alpha at a corner: extend its nearest interior color
  if v[3]<100 and a[3]>100:
   for k in range(1,12):
    v=layer.getpixel((max(box[0],x-k),min(box[3]-1,y+k)))
    if v[3]>200:break
  z=[max(0,min(255,round(v[c]+delta[c]))) for c in range(3)]
  out.putpixel((x,y),tuple(round(a[c]*(1-m)+z[c]*m) for c in range(3))+(a[3],))
out.save("diff-candidate.png")
can=Image.new("RGB",(384*3,400),"#e8e9eb")
for i,im in enumerate((src,out,layer)):
 can.paste(im,(i*384,0),im)
can.save("diff-comparison.png")

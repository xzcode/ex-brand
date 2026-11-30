"""Generate and validate ICNS from unchanged approved-direction review PNGs."""
from pathlib import Path
from io import BytesIO
import struct, hashlib, json
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
TYPES={b'icp4':16,b'icp5':32,b'icp6':64,b'ic07':128,b'ic08':256,b'ic09':512,b'ic10':1024,b'ic11':32,b'ic12':64,b'ic13':256,b'ic14':512}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pack_icon(folder):
    native=folder/'native.png'; original=sha(native); parts=[]
    for typ,size in TYPES.items():
        p=folder/f'{size}.png'; raw=p.read_bytes()
        with Image.open(BytesIO(raw)) as im:
            assert im.mode=='RGBA' and im.size==(size,size),p
        parts.append(typ+struct.pack('>I',8+len(raw))+raw)
    body=b''.join(parts); dest=folder/'icon.icns'; dest.write_bytes(b'icns'+struct.pack('>I',8+len(body))+body)
    raw=dest.read_bytes(); assert raw[:4]==b'icns' and struct.unpack('>I',raw[4:8])[0]==len(raw)
    pos=8; types=[]
    while pos<len(raw):
        typ,length=struct.unpack('>4sI',raw[pos:pos+8]); assert typ in TYPES and length>=8
        with Image.open(BytesIO(raw[pos+8:pos+length])) as im:
            assert im.mode=='RGBA' and im.size==(TYPES[typ],TYPES[typ]); im.verify()
        types.append(typ.decode());pos+=length
    assert pos==len(raw) and len(types)==len(TYPES) and sha(native)==original
    with Image.open(dest) as im: im.load(); assert im.size==(1024,1024)
    return {'product':folder.name,'native_sha256':original,'icns_sha256':sha(dest),'chunks':types,'source_quality':'raster review; upscaled sizes are not native HD'}
if __name__=='__main__':
    folders=sorted(p.parent for p in (ROOT/'icons').glob('*/native.png')); assert len(folders)==12
    report=[pack_icon(p) for p in folders]; (ROOT/'review/icns-report.json').write_text(json.dumps(report,indent=2)+'\n'); print(f'Validated {len(report)} ICNS files with {len(TYPES)} chunks each')

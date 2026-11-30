"""Verify and consume an immutable EX brand release candidate. No redesign or automatic push."""
from pathlib import Path
import argparse, hashlib, json, shutil
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
PRODUCTS='ex-zone shell-ex db-ex toolbox-ex diff-ex cdc-ex office-ex mail-ex remote-ex network-ex battle-ex network-core-ex'.split()
SIZES=(16,24,32,48,64,128,256,512,1024)
REFS={'references/product-board.png':'c0164e316e6f8cbf3c404e70f7127e57f8bd17ac28c896350ca5b7e36b5adb3e','references/ex-wordmark.png':'76aede49b5ee5ea7290aa2662a06b87463a5bfc227cf15ac598400968e239cc5','brand/ex-wordmark-native.png':'a4997c8c016c12ab82b12692d9b5e985bb296612b061c66f4bcd41d70a5ae354'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read_manifest(root):return json.loads((root/'release.json').read_text())
def verify(root):
    m=read_manifest(root);assert m['brand_version']=='1.0'; files=m['files']
    for name,h in REFS.items():assert files.get(name)==h,name
    for name,h in files.items():
        path=(root/name).resolve();assert path.is_relative_to(root.resolve()) and path.is_file(),name
        assert sha(path)==h,'checksum mismatch: '+name
    old=json.loads((root/'asset-checksums.json').read_text())['files']
    for name,h in old.items():assert files.get(name)==h,'locked asset changed: '+name
    for product in PRODUCTS:
        directory=root/'icons'/product
        for n in SIZES:
            with Image.open(directory/f'{n}.png') as im:assert im.mode=='RGBA' and im.size==(n,n),(product,n)
        for f in ('icon.ico','icon.icns'):
            with Image.open(directory/f) as im:im.load()
    return m

def sync(root,product,destination,allow_review,apply):
    m=verify(root)
    if not m['production_assets_ready'] and not allow_review:raise SystemExit('This is a review candidate. Use --allow-review explicitly for a preview.')
    prefix=f'icons/{product}/'; sources={n:h for n,h in m['files'].items() if n.startswith(prefix)};assert sources,product
    target=destination.resolve()
    for n,h in sources.items():
        dst=target/Path(n).name
        if dst.exists() and sha(dst)!=h:raise SystemExit('Refusing to overwrite differing asset: '+str(dst))
    if apply:
        target.mkdir(parents=True,exist_ok=True)
        for n,h in sources.items():
            dst=target/Path(n).name
            if not dst.exists():shutil.copy2(root/n,dst)
            assert sha(dst)==h
        (target/'ex-brand-source.json').write_text(json.dumps({'release':m['release'],'product':product,'release_manifest_sha256':sha(root/'release.json'),'status':m['status'],'files':{Path(n).name:h for n,h in sources.items()}},indent=2)+'\n')
    print(('Copied and verified' if apply else 'Dry run:')+f' {len(sources)} files from {m["release"]}; {target}')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);sp=p.add_subparsers(dest='cmd',required=True);sp.add_parser('verify');s=sp.add_parser('sync');s.add_argument('product',choices=PRODUCTS);s.add_argument('destination',type=Path);s.add_argument('--allow-review',action='store_true');s.add_argument('--apply',action='store_true');a=p.parse_args()
    if a.cmd=='verify':m=verify(a.root);print(f'Verified {len(m["files"])} files, 12 product icon families; {m["status"]}')
    else:sync(a.root,a.product,a.destination,a.allow_review,a.apply)

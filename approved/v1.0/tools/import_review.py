"""Import verified review package into a local clone; never overwrite mismatched files."""
import argparse, hashlib, json, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('clone',type=Path);p.add_argument('--apply',action='store_true');a=p.parse_args()
    clone=a.clone.resolve(); dest=clone/'approved/v1.0'
    if not (clone/'.git').exists() or not (clone/'BRAND_LOCK.md').is_file():raise SystemExit('Expected the ex-series-logos Git clone')
    entries=json.loads((ROOT/'asset-checksums.json').read_text())['files']; copies=[]
    for rel,expected in entries.items():
        source=ROOT/rel;target=dest/rel
        if not source.is_file() or sha(source)!=expected:raise SystemExit('Package checksum mismatch: '+rel)
        if target.exists() and sha(target)!=expected:raise SystemExit('Destination differs; refusing overwrite: '+rel)
        if not target.exists():copies.append((source,target))
    if a.apply:
        for source,target in copies:target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
        print(f'Imported {len(copies)} verified files. Review git status and commit explicitly; no automatic push.')
    else:print(f'Dry run: {len(copies)} files ready; use --apply to copy.')
if __name__=='__main__':main()

"""Compose a NEW product review candidate; never overwrite existing product assets."""
import argparse, base64, hashlib, json, re
from pathlib import Path
from xml.sax.saxutils import escape
import cairosvg
ROOT=Path(__file__).resolve().parents[1]
EXISTING={'ex-zone','shell-ex','db-ex','toolbox-ex','diff-ex','cdc-ex','office-ex','mail-ex','remote-ex','network-ex','battle-ex','network-core-ex'}
MASTER_SHA='76aede49b5ee5ea7290aa2662a06b87463a5bfc227cf15ac598400968e239cc5'
# All future badges use the same extracted master; no fonts or generated mark variants.
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate_new_slug(slug):
    # N1: protect canonical names, legacy aliases and immutable asset paths.
    registry=json.loads((ROOT.parents[1]/'naming/products.json').read_text(encoding='utf-8'))
    reserved=set(EXISTING)
    for row in registry['entries']:
        reserved.update((row['id'],row['target_slug'],row['current_repository'].split('/')[-1],row['target_repository'].split('/')[-1]))
        reserved.update(a.split('/')[-1] for a in row.get('repository_aliases',[]))
        reserved.update(a.split('/')[-1].lower() for a in row.get('name_aliases',[]) if re.fullmatch(r'(?:xzcode/)?[a-z0-9-]+',a))
    if not re.fullmatch(r'ex-[a-z0-9]+(?:-[a-z0-9]+)*',slug) or slug.endswith('-ex'):
        raise ValueError('Use an unused canonical ex-product slug')
    if slug in reserved or (ROOT/'icons'/slug).exists() or (ROOT/'new-candidates'/slug).exists():
        raise ValueError('Registered name or existing artwork is locked')

def compose(slug,palette,glyph_path,out_root):
    validate_new_slug(slug)
    ref=ROOT/'references/ex-wordmark.png'; badge=ROOT/'brand/ex-wordmark-native.png'
    if digest(ref)!=MASTER_SHA: raise ValueError('Master reference differs from locked original')
    expected=(ROOT/'brand/ex-wordmark-native.sha256').read_text().strip()
    if digest(badge)!=expected:raise ValueError('Shared badge differs from locked extraction')
    palettes=json.loads((ROOT/'templates/palettes.json').read_text()); colors=palettes[palette]
    glyph=json.loads(glyph_path.read_text()); parts=[]
    if not isinstance(glyph,list) or not 1<=len(glyph)<=24:raise ValueError('Supply 1–24 vector paths')
    for item in glyph:
        d=item['d']; style=item.get('style','fill')
        if not re.fullmatch(r'[MmZzLlHhVvCcSsQqTtAa0-9.,+\-eE\s]+',d) or len(d)>4000:raise ValueError('Only SVG path geometry is accepted')
        if style=='fill': attr='fill="url(#metal)"'
        elif style=='stroke':
            w=float(item.get('width',6));
            if not 3<=w<=12:raise ValueError('Stroke width must be 3–12 glyph units')
            attr=f'fill="none" stroke="url(#metal)" stroke-width="{w}"'
        else:raise ValueError('Use fill or stroke')
        parts.append(f'<path d="{escape(d)}" {attr}/>')
    # Clamp all product glyphs to the 100x100 design slot; no overlap with the EX panel.
    glyph_svg='<svg x="0" y="0" width="100" height="100" viewBox="0 0 100 100" overflow="hidden">'+''.join(parts)+'</svg>'
    svg=(ROOT/'templates/tile.svg').read_text()
    vals={**{k.upper():v for k,v in colors.items() if k!='reference'},'GLYPH':glyph_svg,'BADGE':base64.b64encode(badge.read_bytes()).decode('ascii')}
    for k,v in vals.items():svg=svg.replace('@'+k+'@',v)
    out=out_root/slug;out.mkdir(parents=True,exist_ok=False)
    (out/'candidate.svg').write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(),write_to=str(out/'candidate.png'))
    (out/'candidate.json').write_text(json.dumps({'slug':slug,'palette':palette,'status':'review-only','brand_version':'1.0','badge_sha256':expected,'template_sha256':digest(ROOT/'templates/tile.svg'),'glyph_sha256':digest(glyph_path)},indent=2)+'\n')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--slug',required=True);p.add_argument('--palette',required=True);p.add_argument('--glyph',type=Path,required=True);p.add_argument('--out',type=Path,default=ROOT/'new-candidates');a=p.parse_args();print(compose(a.slug,a.palette,a.glyph,a.out))

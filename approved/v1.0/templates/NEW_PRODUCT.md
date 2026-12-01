# EX Brand V1.0 — adding a product

**Locked visual direction.** Existing twelve product icons remain unchanged. The approved product board and EX wordmark are the authoritative references. This template is a review implementation for *new* products only; its vector curves and sampled palette approximations are not a replacement for the approved original artwork.

## Fixed specification

- 1024 × 1024 transparent master canvas; rounded dark square (8 px inset, 191 px corner radius on the template).
- Keep the metallic central product glyph and lower-right rising curved color band. Glyph slot: x=212, y=239, width=575, height=575. Glyph geometry only; no text or secondary brand marks.
- Fixed curved top-right panel. Shared extracted EX master is placed in the box x=705, y=69, w=202, h=73 (aspect preserved). Never type, generate, stretch, recolor or individually redraw EX. Exact source reference and extracted PNG checksum are checked by the tool.
- Choose one of the existing palette families in `palettes.json` (sampled/estimated from the locked board). Do not add an unrelated color family or change the template geometry without owner approval. Actual original source colors remain authoritative for existing products.
- New icon review: compare to the original board on black, gray and soft-white backgrounds; check 16/32/64/128/256/1024 px, identity, legibility, transparency, and uniqueness. Obtain owner approval of new artwork before use. No batch redesign.

## Procedure

1. Ensure the two original source PNGs are present and match the locked SHA-256 values. Run `python tools/build_assets.py` if the extracted master is missing; verify its checksum against `brand/ex-wordmark-native.sha256` (the extraction is fixed; do not replace the checksum to accept changes).
2. Create `glyph.json` with 1–24 SVG paths in a 100×100 coordinate space. Example syntax for a geometry test only: `[{"d":"M15 50H85","style":"stroke","width":8}]`. The script uses the fixed metal gradient. No embedded images, scripts, external links, text or per-product badge graphics.
3. Run `python tools/new_icon.py --slug <ex-new-product> --palette <palette-key> --glyph glyph.json`. Output goes to `new-candidates/<slug>/` and includes the rendered 1024 px PNG, SVG and provenance JSON. Existing slugs, registered aliases and existing output directories are refused. See the [EX-first naming standard](../../../NAMING.md).
4. Review the actual candidate in context and record the owner's approval. The SVG is self-contained (embedded canonical raster EX mark); it is not a purely vector logo. For a future fully vector master, faithfully trace and verify the selected wordmark separately before replacing anything.
5. Export PNG, ICO and ICNS after approval, record hashes, and publish through this central repository. Use a pinned asset release in product repositories and EX Zone; do not recreate icons locally.

The reference board raster-derived review exports are not native HD. Existing products require separate faithful high-resolution reconstruction and review; never substitute this new-product template for them. Trademark clearance remains pending.

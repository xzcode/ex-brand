# EX Series — Approved visual direction v1.0 / 品牌视觉锁定

Status: **Owner-approved visual direction — LOCKED** (2026-11-30).
Canonical repository: [xzcode/ex-brand](https://github.com/xzcode/ex-brand). Repository naming changes do not change the locked visual design or asset checksums.
This is a design-direction lock, not a release of production-ready image assets.

## Authoritative references (the owner's exact selections)

1. Product icon board: owner-uploaded `image(20261130-025902).png`, 1448 × 1086 PNG, SHA-256 `c0164e316e6f8cbf3c404e70f7127e57f8bd17ac28c896350ca5b7e36b5adb3e`.
2. EX master wordmark: owner-uploaded `image(20261130-025718).png`, 284 × 114 PNG, SHA-256 `76aede49b5ee5ea7290aa2662a06b87463a5bfc227cf15ac598400968e239cc5`.

Both are exact owner selections, not interchangeable AI-generated variants. The reference files must be archived unchanged at `approved/v1.0/references/product-board.png` and `approved/v1.0/references/ex-wordmark.png` before asset production. This commit records their identities and checksums; binary originals are not yet present in this repository.

The earlier flat clipped-corner candidate in candidates/v1 is archived and NOT approved. Other generated boards, especially versions with bright tiles or lower-right EX ribbons, are rejected as sources for production.

## Non-negotiable product style

- Use the approved business-oriented board, preserving each dark gradient rounded-square tile, metallic-looking glyph, lower curved colored accent band, visual proportions, shape, color and lighting.
- EX badge stays in the original upper-right corner panel, never in the lower-right corner. Replace only the plain EX lettering with the owner's chosen silver/white EX wordmark and blue X accent. Do not redesign the corner panel.
- Use the exact same master wordmark asset for every badge. Do not typeset EX with a font, regenerate it separately per product, or substitute an alternate letter shape.
- The central EX mark on the EX Zone tile may be updated to the same approved master wordmark; all other elements remain unchanged.
- Do not change the established symbols, palette, curvature, shading, composition or tile geometry.
- No free-form regeneration of approved icons. Extract and faithfully reconstruct original artwork, then apply the common badge deterministically from one master asset. Do not invent new artwork unless the owner explicitly approves a change.
- Keep the approved source images immutable. When higher-resolution reconstruction or vectorization is required, compare side by side to the reference and obtain approval for deviations before release.
- Any change to the design direction needs explicit owner approval and a new version. Existing reference and historical candidates must be retained.

## Product-specific references

| Product | Fixed central symbol | Fixed palette family |
| --- | --- | --- |
| EX Zone | EX master wordmark | Deep navy / blue |
| Shell EX | Terminal chevron and underscore | Dark teal / emerald |
| DB EX | Stacked database cylinder | Dark navy / cyan-blue |
| Toolbox EX | Crossed screwdriver and wrench | Dark slate / amber |
| Diff EX | Two opposite horizontal arrows | Dark indigo / violet |
| CDC EX | Two circular sync arrows | Dark teal / cyan |
| Office EX | Two overlapping document sheets | Dark brown / amber |
| Mail EX | Envelope outline | Dark navy / blue |
| Remote EX | Monitor with mouse pointer | Dark navy / blue |
| Network EX | Three connected nodes | Dark teal / green |
| Battle EX | Game controller | Dark plum / magenta |
| Network Core EX | Three interlocking hexagonal modules | Dark teal / cyan |

Color labels are descriptive; sample actual colors from the locked reference. Do not use guessed hexadecimal colors as authority.

## Production gates

1. Archive the exact references, verify SHA-256, and record canonical paths.
2. Reconstruct master EX mark once, preserving its exact geometry. Inspect original, color, light/dark and small-size variants.
3. Extract/reconstruct each original product tile and preserve its non-badge appearance.
4. Apply the master wordmark only in the existing upper-right badge panel; no unrelated changes.
5. Review complete contact sheet against the locked board at native and small sizes, obtain owner acceptance of the asset implementation.
6. Produce platform exports from the approved masters (SVG where feasible; transparent PNG; ICO; ICNS; mobile formats where needed). Never use mockup crops as unreviewed production assets.
7. Integrate into EX Zone and product repositories only from the approved asset release. No per-product redesign or generated substitute.

Logo ownership, licensing, and trademark clearance are separate and have not yet been decided or performed.

## Future products (mandatory)
All newly added EX products follow V1.0. Read [new product specifications](approved/v1.0/templates/NEW_PRODUCT.md), use the fixed measured template and palette families, and reuse the checksum-locked shared master PNG. Only the new product's central glyph and existing palette-family selection may vary. Existing icon artwork must remain untouched. The template is a review implementation for new products, not authority to redesign old ones. New visual direction, a new color family, or any template/mark change requires explicit owner approval. Review every new candidate before release. A product repository must consume approved assets from a pinned central release; never generate its own logo.

## Naming is separate from visual identity

The [EX-first naming standard V1.0](NAMING.md) changes the planned public naming convention only. Existing asset paths, exact artwork, hashes, visual rules and historical references remain unchanged. Resolve new names through [the central naming registry](naming/products.json), rather than renaming existing icon directories.

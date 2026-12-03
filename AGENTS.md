# EX brand rules for all contributors and agents

Read [BRAND_LOCK.md](BRAND_LOCK.md) and [approved/v1.0/manifest.json](approved/v1.0/manifest.json) before touching any brand or app icon assets.

The owner's approved business-style product board and chosen EX wordmark are locked. Do not generate replacements, vary the style, move the upper-right badge, change colors, or alter original glyphs. Use one common EX asset for every badge and preserve the original tile artwork. No earlier candidate may override this decision.

Verify the two source checksums before asset production. If either source is missing, stop asset redesign and recover the exact original; do not substitute a new generated image. New versions or intentional deviations require explicit owner approval. Keep historical files. Do not replace live product icons until the actual asset set is reviewed and approved.

For any NEW product, follow approved/v1.0/templates/NEW_PRODUCT.md. Use the locked template, existing palette families, and one verified shared EX mark. Only design the new central glyph and choose its existing palette. Never overwrite or regenerate any existing product; no new visual family without explicit owner approval. Always keep new outputs review-only until accepted.

The canonical brand resource repository is xzcode/ex-brand. All current and future EX projects must use this repository for approved brand assets and rules.

## Naming standard (N1)

Read [NAMING.md](NAMING.md) and [naming/products.json](naming/products.json) before naming a new EX product or migrating a name. Display names use EX Product; new technical slugs use ex-product. Stable existing product IDs, aliases and pinned asset paths remain unchanged. N1 approval is not permission to rename repositories, change application identities, or deploy. Follow [migration gates](naming/MIGRATION.md) and the owner's stage-specific instructions. Run the naming validator when editing the registry. Never redesign artwork for a name change.

## V2.0 design scope

The owner approved a new visual direction for V2.0 on 2026-12-03. Read [the V2.0 scope](design/v2.0/SCOPE.md) before preparing formal assets. EX Vision's abstract-camera design is owner-approved; consult the exact reference hashes in [REFERENCE_LOCK.json](design/v2.0/REFERENCE_LOCK.json). V1.0 production assets remain locked until the exact V2.0 reference is archived and the new standalone assets are approved; do not reinterpret already approved V2.0 icons or overwrite V1.0 artwork. The V1.0 new-product template applies only to V1.0.

## Master logo approval (revision 2.2)

The owner-approved orbital EX master logo in [MASTER_LOGO_LOCK.json](design/v2.0/MASTER_LOGO_LOCK.json) supersedes Concept B for master-logo use only. EX is the public brand. Preserve the primary ring, letterform proportions and approved variants; never squash or stretch a mark into an arbitrary website container. Retain the historical V2.1 web assets until a verified replacement is authorized. Do not change the 17 locked product/component icons or silently redesign them from a presentation. The source image is hash-verified; repository binary archival and standalone exports remain pending.

## EX Diff product override — revision 2.3

The owner explicitly approved the standalone EX Diff blue-violet icon with two opposing arrows and upper-right EX badge. The product-specific [manifest](design/v2.0/products/ex-diff/v2.3/manifest.json) supersedes earlier EX Diff artwork only. All other product icons and master marks remain locked; preserve historical assets and use the verified source derivative without redraw.

# EX Brand V2.0 — export review (2026-12-03)

**Reference-derived review package completed; installed asset rollout pending.**

The two exact approved 1448×1086 images were recovered and SHA-256 matched to REFERENCE_LOCK.json. The first board supplies the established thirteen products/library and the three Office components; the second board supplies EX Vision alone. The EX wordmark was extracted from the first board. No image generation or redesign was used for this export. The icon crops retain their original aspect ratio and fitted transparent outer corners.

The local, downloadable `ex-brand-v2.0-review-kit.zip` contains both unmodified references, 17 product/component icon sets, the wordmark, derived website/favicon assets, dark/light previews, manifest, complete per-file SHA256SUMS, reproduction and verification scripts. All 476 entries passed ZIP integrity. Verified formats: 382 PNG files, 19 ICO files (7 frames each), 18 ICNS files (11 chunks each), 34 Android XML resource files, 17 iOS asset catalogs. See [export review record](EXPORT_REVIEW.json) for precise crop coordinates, native artwork hashes, and the archive digest.

The 1024px files are raster-derived upscales, not newly drawn native-HD assets. Mobile resources and EX Zone/favicon are format/placement candidates; real OS install/mask checks and owner review remain pending. Original art and application IDs are unchanged.

**Storage limitation:** this commit records the completed export and checksums only. The exact source PNGs, asset bundle and scripts are in the local deliverable, not Git blobs or a published GitHub release. Binary archival in the central repository and subsequent product rollout remain pending. Do not replace V1.0 installed assets until the approved V2.0 binary package is available and verified.

## Next gate

Archive the exact reference PNGs and verified individual assets centrally; review all sizes and platform appearance, then apply the same pinned assets to product repositories and EX Zone. Do not independently regenerate any product icon, change the selected visual designs, or invent a native-HD source.

## Subsequent owner-approved master logo revision

The master logo in this historical review package is superseded by the approved Concept B. See [MASTER_LOGO_LOCK.json](MASTER_LOGO_LOCK.json). The 17 product/component icons remain unchanged; update the master wordmark and derived website/favicon assets before promoting the kit. Original package hashes remain historical and must not be changed.

The master logo was subsequently redesigned and approved as revision 2.2 on 2026-12-03. See the current [master logo lock](MASTER_LOGO_LOCK.json); prior wordmark exports remain historical. Product/component icon exports are not superseded.

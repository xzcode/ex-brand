# EX Brand V1.0 — Release candidate 1

Status: local review package only. Do not claim a GitHub release or production approval.

The complete candidate ZIP preserves all 162 original review files exactly, adds 32 website outputs plus web manifest and verification/sync tooling, and contains 200 checksum-listed files plus release.json. The original dark business-style direction and top-right EX badge are unchanged. Website light and monochrome marks are color adaptations with exactly the same alpha geometry; the horizontal lockup is a proposed website layout. Favicon derives from the locked EX Zone native tile. The generated SVG website marks contain the source-derived raster mark and are not pure vectors.

Package SHA-256: `e343b6b30872078904c2206bafc1082a39db55de618af3c05625d83c0772408d`
Release manifest SHA-256: `d7fa60e65af72c6814bfb2805d37338f3eb91795bb4a515af3e6d863d578f063`

## Verification

Extract the exact candidate package. Run `python tools/release_assets.py verify` (Python 3.9+; no optimized mode). This verifies the checksum catalog, immutable reference hashes, all original review inventory entries, product PNG dimensions/modes and ICO/ICNS decoding.

Preview consumer sync: `python tools/release_assets.py sync shell-ex /path/to/preview-assets --allow-review` for dry run; append `--apply` for actual copy. The tool refuses to overwrite different existing files and writes the pinned release manifest hash to ex-brand-source.json. Review-only assets are refused without explicit --allow-review. Tested locally for exact copy, overwrite refusal and refusal of unapproved production sync.

## Release gates

- Archive original PNGs, complete assets and checksum manifest under their canonical paths in GitHub. The current binary archive has NOT been uploaded; container GitHub DNS unavailable, connector lacks direct local-file transfer.
- Reject the geometric reconstruction and contour-tracing experiments: visual comparison showed differences in gradients, shape/details and metallic finish; do not use them as a new design source. Existing 167–174 px reference extractions remain canonical for review. Larger exports are interpolated, not native HD.
- Website can be designed and developed in parallel using exact review assets at appropriate display sizes; no official brand release implied.
- True HD reconstruction, system visual testing, trademark/licensing review and final owner asset approval remain open. Publish a production tag only after those gates are satisfied. No product repository has been updated.

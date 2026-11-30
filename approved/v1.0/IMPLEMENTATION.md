# V1.0 asset implementation review

The visual direction remains locked. The review build was successfully generated locally from the two original reference PNGs, both SHA-256 verified. The original board's RGB pixels outside the allowed EX letter/logo regions were verified identical.

- `brand/ex-wordmark.svg`: manual vector trace, approximate, not the source used for the current badges.
- `tools/build_assets.py`: generates transparent native shared EX wordmark from original source, applies it to the original upper-right badges and central EX Zone logo, isolates the twelve tiles and creates PNG (16–1024 px) and ICO exports.
- `requirements.txt`: dependencies.

Local review results: 12 native icon crops (167–174 px square), 120 RGBA PNGs including the native crops, 12 ICOs, dark/light review sheets. Large PNGs are upscaled, not true HD. Edge alpha and logo-area background repair are implementation approximations.

The original binaries and generated PNG/ICO assets are in the downloadable review ZIP supplied to the owner, but have not been uploaded to GitHub: the current working container has no GitHub network access and the connector cannot directly accept its files. To reproduce, place the exact original source PNGs under `references/` using the paths and checksums in manifest.json, then install the Python requirements and run `python tools/build_assets.py`. The script fails if the reference hash differs. The preview requires DejaVu Sans at the standard Linux path.

No released software has been changed. The review exports, vector approximation, actual HD reconstruction and deployment require acceptance before production. The old flat candidate remains historical only.

## Follow-up: future product policy and platform exports
The new product spec, template and palette families are fixed for review composition, not a redesign of existing icons. Local deterministic template rendering and overwrite rejection were tested. All 12 ICNS files were generated locally and validated (11 embedded PNG sizes/type chunks each, RGBA; Pillow decoding checked). No macOS Finder/Dock runtime test has been performed. The expanded asset kit contains exact source images, 120 PNG icon exports, 12 ICOs, 12 ICNS, templates and a 162-file SHA-256 catalog. Binary upload is still blocked by the container's inability to reach GitHub and the text connector's lack of direct container-file transfer. From the extracted asset kit, run `python tools/import_review.py /path/to/ex-series-logos` for a dry run and append `--apply` for verified import. The script does not commit or push. Commit the checksum catalog separately with the assets and update manifest flags only after verifying exact GitHub binaries. The existing icon native art has not been altered; true native HD reconstruction and production approval are still outstanding.

## Release candidate 1

See [RELEASE_RC1.md](RELEASE_RC1.md) for the local verified package (200 checksum-listed files). Four source-derived website mark variants, two proposed horizontal lockups, favicon sizes, and verification/pinned consumer sync tools are available. Rejected HD reconstruction experiments are excluded. This is not a production release; existing icons remain unchanged and binary upload remains pending.

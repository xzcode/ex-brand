# V1.0 asset implementation review

The visual direction remains locked. The review build was successfully generated locally from the two original reference PNGs, both SHA-256 verified. The original board's RGB pixels outside the allowed EX letter/logo regions were verified identical.

- `brand/ex-wordmark.svg`: manual vector trace, approximate, not the source used for the current badges.
- `tools/build_assets.py`: generates transparent native shared EX wordmark from original source, applies it to the original upper-right badges and central EX Zone logo, isolates the twelve tiles and creates PNG (16–1024 px) and ICO exports.
- `requirements.txt`: dependencies.

Local review results: 12 native icon crops (167–174 px square), 120 RGBA PNGs including the native crops, 12 ICOs, dark/light review sheets. Large PNGs are upscaled, not true HD. Edge alpha and logo-area background repair are implementation approximations.

The original binaries and generated PNG/ICO assets are in the downloadable review ZIP supplied to the owner, but have not been uploaded to GitHub: the current working container has no GitHub network access and the connector cannot directly accept its files. To reproduce, place the exact original source PNGs under `references/` using the paths and checksums in manifest.json, then install the Python requirements and run `python tools/build_assets.py`. The script fails if the reference hash differs. The preview requires DejaVu Sans at the standard Linux path.

No released software has been changed. The review exports, vector approximation, actual HD reconstruction and deployment require acceptance before production. The old flat candidate remains historical only.

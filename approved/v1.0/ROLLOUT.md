# EX Brand V1.0 rollout — 2026-11-30

The owner authorized application of the existing locked icon set. No redesign, new palette, or new badge was introduced.

## Source pin

- Repository: xzcode/ex-brand
- Asset commit: `7086bb1e6c74a72b023703cd52630376118e7777`
- Revision: v1.0.0-rollout.1 (source rollout identifier, not a GitHub Release)
- [Source inventory](rollout-manifest.json): 144 product PNG/ICO/ICNS files exactly match the original RC1 package catalog, plus four original brand/web PNGs. Original reference-board binaries and the entire RC1 ZIP have not been committed.
- Larger PNGs remain raster-derived exports rather than native-HD originals.

## Product integration

All twelve commits were pushed by normal fast-forward updates to master and their remote heads verified at the time of push. Each repository includes assets/ex-brand/source.json with its source pin and checksums.

| Repository | Integration commit | Scope |
| --- | --- | --- |
| [shell-ex](https://github.com/xzcode/shell-ex) | [94e72df](https://github.com/xzcode/shell-ex/commit/94e72dfbbba5a7b5c014e7943200655c508d748e) | Tauri package icons, workspace logo, SVG source, favicon, README |
| [db-ex](https://github.com/xzcode/db-ex) | [3ee26f6](https://github.com/xzcode/db-ex/commit/3ee26f62674c458fbd5ba831a6f88dbac9e879d2) | Electron window, Dock, installer and in-app logo generation; existing macOS inset retained |
| [toolbox-ex](https://github.com/xzcode/toolbox-ex) | [b6eb577](https://github.com/xzcode/toolbox-ex/commit/b6eb577e376edd2ad10af300a3cc3dbb0eb87dba) | Tauri package icons, workspace/launcher/startup branding, favicon; native tray template unchanged |
| [diff-ex](https://github.com/xzcode/diff-ex) | [f0f511e](https://github.com/xzcode/diff-ex/commit/f0f511e0a9956c42e58f3655a58f38ce71c0e384) | Tauri package icons, in-app SVG wrapper, favicon and READMEs |
| [cdc-ex](https://github.com/xzcode/cdc-ex) | [7fe5dd5](https://github.com/xzcode/cdc-ex/commit/7fe5dd5ff72edc6d96aee0a69db808e953b0638c) | Web management header/sidebar, favicon and READMEs |
| [office-ex](https://github.com/xzcode/office-ex) | [023841e](https://github.com/xzcode/office-ex/commit/023841e17d8fb90ad78d19abe7e501d019945e40) | Offline branding generator preserves packaging output names and manifest; integrated on top of M8 |
| [mail-ex](https://github.com/xzcode/mail-ex) | [6c818a5](https://github.com/xzcode/mail-ex/commit/6c818a553851f6c8b49ccc1c6a572b34af5391e0) | Tauri packaging, application and reader header, favicon, READMEs |
| [remote-ex](https://github.com/xzcode/remote-ex) | [f2f8dbb](https://github.com/xzcode/remote-ex/commit/f2f8dbb75b3508f840d0df36e812b3e3ce2b9ada) | Tauri package icons, desktop header, web favicon, Android/iOS source launcher assets |
| [network-ex](https://github.com/xzcode/network-ex) | [0dd2fb3](https://github.com/xzcode/network-ex/commit/0dd2fb33694e67853326e3436d4128fff23dc3ee) | Tauri packaging, desktop logo/favicon, Android/iOS source launcher assets; notification glyph unchanged |
| [battle-ex](https://github.com/xzcode/battle-ex) | [01d5631](https://github.com/xzcode/battle-ex/commit/01d56317a8f6c04d177afb364bc976a3d7889a84) | Tauri package icons, verified ICO build script, login and workspace brand, favicon |
| [network-core-ex](https://github.com/xzcode/network-core-ex) | [877aa1f](https://github.com/xzcode/network-core-ex/commit/877aa1fe80403a8ceaee4722aa0c0bf2c451a0ed) | Library project README and canonical brand asset |
| [ex-zone](https://github.com/xzcode/ex-zone) | [793731f](https://github.com/xzcode/ex-zone/commit/793731f0b23c5859fc5f0857ff654a263aa137f6) | Existing website artwork already matches; canonical resource pin and READMEs |

Office EX received a concurrent M8 merge; the original push was rejected, then the nonoverlapping brand commit was cherry-picked on the updated head, its generator retested, and the fast-forward push succeeded. No forced update.

## Validation and remaining gates

- All tracked icon resources in the twelve provenance manifests were checksum-verified; PNG, ICO and ICNS decoded locally with Pillow 12.3.0.
- All staged diffs passed Git whitespace checks.
- Six modified Vue templates parsed and compiled with an existing Vue compiler; this is not a complete frontend build or runtime test.
- DB EX's native icon packaging test passed. Office EX emitted and verified all twelve packaging assets, and Battle EX's pinned ICO verification passed.
- EX Zone original UI prototype SHA-256 remains `776be0346f252ecf2085e317eacc3b30dffd737b35cd49b579d234b1b82d0254`.
- Android launcher density exports and iOS opaque assets are derived from the same locked artwork. DB EX preserves its previously required macOS transparent safe inset; platform-specific variants are recorded, not described as byte-identical to the common export. System tray and notification glyphs are retained.
- No new software release, installer build, production website deployment, repository social-preview upload, full cross-platform build or device display validation was performed. Those are follow-up tasks. Existing downloadable installers remain unchanged until their next verified release.
- Design EX, Execvori EX and future products require separately approved icons under the locked new-product specification. No ad hoc logo variants were created for them.

## Follow-up CI review — 2026-11-30

Exact rollout revision workflows were inspected. Shell EX desktop packages and Verify, Toolbox EX desktop builds, Remote EX desktop development builds/checks and visual acceptance, Battle EX Windows desktop build and platform business acceptance completed successfully. DB EX and Diff EX CI were still in progress when inspected. No exact-rollout workflow run was found for Mail EX or Network EX at the time of review.

- Office EX: Linux/macOS preview packaging and verify passed, Windows failed EX_BRAND_ICON_MISMATCH for office-ex.svg. Fixed with byte-preserving Git attributes in xzcode/office-ex@7925900aca52980a43441a9a4936cdf5d44c4ff1. A fresh worktree with core.autocrlf=true built all 12 assets and verified the original SVG SHA-256. Follow-up CI in progress.
- CDC EX: real UI acceptance hit 401 for the new root logo URL. Fixed in xzcode/cdc-ex@95574543b00a66a8d493255becabf2fc8c50234d by using the pre-existing authorized favicon route for the exact embedded raster and stylesheet classes (no auth/CSP relaxation). Embedded raster SHA-256 and two Vue logo references/template compilation passed. Follow-up full CI in progress.
- Remote EX: Android and iOS build jobs and legacy emulator acceptance passed; modern Android runtime failed due to emulator graphics assertion/boot errors. Real device acceptance remains open.
- New-product Design EX and Execvori EX candidate SVG sources are archived in new-candidates/ and await owner approval. No candidate has been installed or used by the products or website.

No new release was manually published in this follow-up. Workflow results are snapshots; verify again before any release.

## Rollout.2 — Design EX and Execvori EX

The owner requested continuation following review of both new candidates; this was interpreted as authorization to integrate the exact reviewed artwork. No visual changes were made. Both 1024 PNG renders matched the original candidate SHA-256 values exactly. 26 new product asset files (including SVG masters and PNG/ICO/ICNS) are pinned at `70ac6162242840d73bb19b1e3a26ebf819d4293f`; all previous rollout files are unchanged. See [rollout-v2-manifest.json](rollout-v2-manifest.json).

| Target | Integration commit | Scope |
| --- | --- | --- |
| Design EX master | [b78edda](https://github.com/xzcode/design-ex/commit/b78eddad2578bde34a86178e63fb8de041092ea2) | Brand files only; master still contains foundation rather than the full editor |
| Design EX milestone/m9-photo-editing | [77a39ad](https://github.com/xzcode/design-ex/commit/77a39ad11ab0c6459b000db8b7cbaaca4fa846e7) | Packaging icon, workbench logo, favicon, README and pinned provenance; no milestone merge |
| Execvori EX master | [d2c940a](https://github.com/xzcode/execvori-ex/commit/d2c940a3379c8b332588fa260f48b8a43f2da377) | README and pinned brand assets; existing service/CLI scope only |
| EX Zone master | [892d9f7](https://github.com/xzcode/ex-zone/commit/892d9f7c96645d6f6099151209a62f7caca6da3d) | Both products in the catalog, docs, download/version routes and search; 168 localized pages, 555 deployment assets |

Website checks: clean cached dependency install, six release tests, 12-product live metadata sync, Astro/Pagefind build, desktop/mobile browser checks in three languages, and Cloudflare dry-run passed. Neither new product had a published release record in the checked snapshot. Original UI file and original brand images remain unchanged. No production deployment or installer release was performed.

### CI status follow-up

- DB EX [Verify](https://github.com/xzcode/db-ex/actions/runs/46401943352), Diff EX [desktop verification](https://github.com/xzcode/diff-ex/actions/runs/46401963776), Office EX [integration and preview distribution](https://github.com/xzcode/office-ex/actions/runs/46404656208), CDC EX [V1 CI](https://github.com/xzcode/cdc-ex/actions/runs/46404719458): completed successfully.
- Design EX M9 branding revision [CI](https://github.com/xzcode/design-ex/actions/runs/46415455371) and [Desktop build](https://github.com/xzcode/design-ex/actions/runs/46415455358), Execvori EX [Build and smoke](https://github.com/xzcode/execvori-ex/actions/runs/46415462601): completed successfully.
- No exact-rollout CI records were returned for Mail EX and Network EX. Remote EX modern emulator runtime failure remains an open device acceptance item. Existing releases must not be described as rebranded merely because new code builds passed. No manual release was published.

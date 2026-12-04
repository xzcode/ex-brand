# EX Series naming standard V1.0

Status: **N1 approved naming convention; migration planned, not applied**.
Decision: 2026-12-01. N1 establishes rules only, not permission for N2–N6.
[Machine-readable registry](naming/products.json) · [中文规范](NAMING.zh-CN.md) · [Migration gates](naming/MIGRATION.md).

## Naming

- Master brand: **EX**; ecosystem: **EX Series**; website: **EX Zone**; resource center: **EX Brand**.
- Public names use EX, one space, then the product name. Preserve exact spelling and acronym case, including DB and CDC. Translate descriptions, not the brand.
- New repository names and technical slugs use lower-case ASCII and hyphens: ex-shell, ex-network-core.
- New products must check name and alias uniqueness, obtain approval of name and locked-template icon, then register the product before rollout.
- Old names remain compatibility aliases and historical identifiers. Current repository and target repository are separate fields. Do not use an unverified target as a live URL.

| Old display | Target display | Old repository | Target repository |
| --- | --- | --- | --- |
| Shell EX | EX Shell | shell-ex | ex-shell |
| DB EX | EX DB | db-ex | ex-db |
| Toolbox EX | EX Toolbox | toolbox-ex | ex-toolbox |
| Diff EX | EX Diff | diff-ex | ex-diff |
| CDC EX | EX CDC | cdc-ex | ex-cdc |
| Office EX | EX Office | office-ex | ex-office |
| Mail EX | EX Mail | mail-ex | ex-mail |
| Remote EX | EX Remote | remote-ex | ex-remote |
| Network EX | EX Network | network-ex | ex-network |
| Battle EX | EX Battle | battle-ex | ex-battle |
| Design EX | EX Design | design-ex | ex-design |
| Execvori EX | EX Pilot | execvori-ex | ex-pilot |
| Network Core EX | EX Network Core | network-core-ex | ex-network-core |
| EX Brand | EX Brand | ex-brand | ex-brand |
| EX Zone | EX Zone | ex-zone | ex-zone |

All repositories stay under xzcode. The GitHub repository ID, rather than its mutable name, establishes continuity.

## Naming surfaces

| Surface | Rule | Example |
| --- | --- | --- |
| App title, menus, about, README, website | Target display name after migration | EX Shell |
| New repository, technical slug | EX prefix | ex-shell |
| Future installer filename | Prefer EX-Product-version-platform-architecture.extension, subject to packager/updater compatibility | EX-Shell-1.0.0-win-x64.exe (illustration only) |
| New CLI commands, where applicable | Canonical slug | ex-shell |
| Existing CLI commands | Retain; optional alias after validation | no forced rename |
| Canonical product page | New slug after verified website cutover | /products/ex-shell/ |
| Existing asset key/product ID | Immutable historical key | shell-ex |
| Historic releases, tags, binaries, screenshots and source links | Preserve original bytes and provenance | existing release URLs |

## Compatibility lock

Display name is not application identity. Preserve existing application/bundle/package IDs, MSI UpgradeCode and other installer identity values, persisted configuration, data/cache paths, keychain/encryption/credential identifiers, service names, protocol IDs, database schemas, Maven coordinates, Rust crates, npm packages, CLI and updater contracts. Change these only through a separately approved, tested compatible migration. Do not reset user data.

Do not change licenses, owner, visibility, default branches, protections, historical tags, Releases, asset filenames/checksums or dependency revisions merely because a project is renamed. Do not create replacement repositories or force-push. Classify occurrences before changing them: display name, live repository link, internal identity, historical provenance or generated artifact. Check cross-project dependencies, Actions references (including reusable workflows/actions), badges, external integrations and release/update links. Do not assume redirects cover every consumer.

## Visual assets and website

EX Brand V1.0 is unchanged. Existing directories under approved/v1.0/icons/ and shared wordmark remain at their original paths with exact hashes. Use the registry to resolve each new name to its pinned old asset. Do not move historical images to mirror new repository names. New candidate slugs use ex-* and must not shadow existing aliases. The locked artwork, palette, badge, and prior rollout manifests are independent of naming.

The registry explicitly maps all twelve apps' old/new product, download, documentation and version-history paths. N5 must preserve old routes in all three locales, queries and bookmarks, verify canonical URLs, hreflang, sitemap, search and preview before publishing new links. EX Zone and EX Brand repo names and ex-zone.com remain unchanged.

## Validation

    python3 naming/validate.py
    python3 -m unittest discover -s naming -p 'test_*.py'
    python3 naming/validate.py --lookup ex-shell

N1 leaves external repositories, applications, website, DNS and releases untouched. Update observed/current repo and migration state only after verifying the repository ID and actual cutover. Permission and target-name lookup results are observations, not a guarantee of rename capability. Trademark clearance and asset licensing remain separate.

## EX Pilot — 2026-12-02

The owner approved EX Pilot in place of the previous Execvori EX name and proposed EX Execvori name. Target repository: xzcode/ex-pilot. The former proposed name/slug remains a lookup alias only, never a published repository. Repository rename verified on 2026-12-02: xzcode/ex-pilot retains ID 1477618665, master, and history. Keep the stable product ID, legacy alias, asset path and hashes.

## EX Office components (V2.5)

Use EX DOC (DOC/DOCX), EX XLS (XLS/XLSX), and EX PPT (PPT/PPTX). These are component names, not separate repositories. EX Office remains the suite name. See [V2.5 assets](design/v2.0/rollout/v2.5/manifest.json).

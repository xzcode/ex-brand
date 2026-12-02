# N2 reconciliation — complete (2026-12-02)

The owner completed the remaining GitHub repository renames manually. All 15 canonical repository names were independently queried and matched the original numeric IDs, public visibility and master default branch. All 13 required in-place renames are verified; EX Brand and EX Zone remain unchanged. No additional rename request was made. The original 403 in N2_PREFLIGHT.md is historical; it no longer blocks the name cutover.

| Original repository | Current repository | ID |
| --- | --- | --- |
| shell-ex | ex-shell | 1468624378 |
| db-ex | ex-db | 1468638278 |
| toolbox-ex | ex-toolbox | 1465103557 |
| diff-ex | ex-diff | 1474312085 |
| cdc-ex | ex-cdc | 1472868372 |
| office-ex | ex-office | 1469921872 |
| mail-ex | ex-mail | 1474110282 |
| remote-ex | ex-remote | 1471387276 |
| network-ex | ex-network | 1471614643 |
| battle-ex | ex-battle | 1474142358 |
| design-ex | ex-design | 1477306962 |
| execvori-ex | ex-pilot | 1477618665 |
| network-core-ex | ex-network-core | 1474143072 |
| ex-brand | ex-brand | 1477281766 |
| ex-zone | ex-zone | 1477274184 |

The registry retains legacy IDs, aliases, asset paths and checksums. Repository names do not establish application-level migration or upgrade compatibility. N3 source/branding and CI reference cleanup remain per-project work; N4 installation compatibility, N5 website UI V2.0 and route cutover, and N6 release verification remain separate.

See [verified observations](n2-reconciliation.json), [registry](products.json) and [migration gates](MIGRATION.md). Website release refresh uses immutable repository IDs and accepts only registered old/new URL prefixes. Direct repository links use confirmed current names. Old website routes and historical installer filenames are preserved.

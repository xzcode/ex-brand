# Migration plan N1–N6

This plan is not authorization to perform stages beyond N1.

| Stage | Scope | Acceptance gate |
| --- | --- | --- |
| N1 | Naming registry, aliases, asset pins, compatibility rules | Read-only validator passes, artwork unchanged, no external repo renames |
| N2 | In-place repository renames | Verify source IDs, destinations, permissions, protection and pre/post HEAD, visibility, default branches, tags and history; record actual results |
| N3 | Display names, documentation, packaging and integrations | Classify name occurrences, retain application identity, audit cross-repo links and workflow dependencies, preserve old aliases |
| N4 | Compatibility | Existing installation -> new build, preserved data/config/credentials, updater/installer identity, protocol, CLI, package and dependency compatibility on supported platforms |
| N5 | Website UI V2.0 and name cutover | New and old route behavior including all three locales, query strings, canonical/hreflang/sitemap/search, deployment preview and unchanged logos |
| N6 | Verified builds and individually authorized releases | CI and native packaging evidence, previous Releases and asset hashes preserved, publish passing products only |

## N2 readiness

2026-12-01: all 15 current repositories resolved; admin and push flags reported true. All 13 target names returned NOT_FOUND in the active connector. This is a point-in-time observation and does not rule out hidden or later conflicts. Recheck name availability, rename API authorization, repo IDs and current refs before modifying anything. Do not rely on read access alone. Start with a less-coupled pilot, such as Diff or Toolbox. Coordinate EX Network Core, EX Network and EX Battle as a dependency group. Preserve Design EX's milestone branches; do not merge or change its default branch as a side effect. Stop on unexpected access/name conflict and report partial changes. No force-push, replacement repo, reuse of historical repo names or release mutation.

## N3/N4 inventory

Audit actual display names, app and installer IDs, update URLs/signatures, local data/config paths, service and CLI names, internal package/module/protocol IDs, GitHub Actions, badges, external integrations and dependencies. Change only intended display/live repository references. Test compatibility before releasing; do not infer any platform capabilities from registry entries.

## N5 route contract

48 base route mappings in products.json cover 12 products and four route families. Expand to English, Simplified Chinese and Traditional Chinese (144 planned localized mappings). Verify both old and new requests, query strings, bookmarks, canonical metadata and no redirect loops. Do not publish unverified target URLs. Source links and shared library/developer navigation are checked separately.

## Reporting and recovery

Record before/after repository ID, commit/ref, actual commands, passing/blocked checks and preserved compatibility identities. Stop affected batch on failure, preserve evidence and evaluate rollback against current refs/dependents before further changes. N1 alone changes no application or website, makes no external rename, publishes no release, and keeps the EX Brand/EX Zone names and domain.

## N2 execution attempt — 2026-12-01

[Preflight and permission blocker](N2_PREFLIGHT.md) records the rejected Diff EX pilot and all fifteen repository observations. N2 is not complete; zero of thirteen repositories renamed. Registry migration states remain planned. Resume with an explicitly authorized Administration-write credential, fresh preflight and the same name-only patch/verification gates.

## N2 reconciliation — 2026-12-02

[Current verified status](N2_STATUS.md): seven of thirteen repository moves are verified, six remain pending, and two are unchanged. The 2026-12-01 preflight above is historical. Use the current registry for live repository names.

## N2 completion — 2026-12-02

The owner manually completed all repository renames. The canonical names and original IDs of all 15 repositories have been rechecked. All 13 required moves are verified. See [current completion record](N2_STATUS.md). Earlier preflight and partial reconciliation entries above are historical; no remaining repository rename is required. N3–N6 remain separate.

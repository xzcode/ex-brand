# N2 reconciliation — 2026-12-02

**Partially complete: 6 of 13 in-place repository moves verified.**

All fifteen N1 repository IDs and default branches were rechecked with the GitHub repository connector. The six new names resolve to the original IDs; the remaining seven source names still resolve to their original IDs and the seven target names returned HTTP 404. EX Brand and EX Zone are unchanged. These are verified observations of current state, not claims that this reconciliation performed the renames.

See [machine-readable observations](n2-reconciliation.json) and the authoritative [registry](products.json).

| Verified current repository | Original repository |
| --- | --- |
| ex-shell | shell-ex |
| ex-db | db-ex |
| ex-toolbox | toolbox-ex |
| ex-office | office-ex |
| ex-design | design-ex |
| ex-pilot | execvori-ex |

Pending: diff-ex, cdc-ex, mail-ex, remote-ex, network-ex, battle-ex, network-core-ex. The earlier Administration-write 403 has not been cleared by a separately confirmed credential update. Do not repeatedly retry blocked management operations. No repository rename requests were issued during this reconciliation.

The website uses the confirmed current repository slugs for live links and release API requests, while stable product IDs, routes, existing asset URLs and historical provenance remain unchanged. Do not infer N3 application branding or installer compatibility from a repository move.

N2 preflight documentation remains a historical record. Recheck current repository IDs, permissions, and branch/CI state before the next remaining rename; do not recreate legacy names.

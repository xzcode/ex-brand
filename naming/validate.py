"""Read-only EX naming registry validation. Python standard library only."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load_registry(root=ROOT):
    return json.loads((root / "naming/products.json").read_text(encoding="utf-8"))


def aliases(row):
    repos = [row["current_repository"], row["target_repository"], *row.get("repository_aliases", [])]
    return {row["id"], row["legacy_display_name"], row["target_display_name"],
            row["target_slug"], *row.get("name_aliases", []), *repos, *(a.split("/")[-1] for a in repos)}


def validate(registry, root=ROOT):
    require(registry["schema_version"] == 1, "Unsupported naming schema")
    require(registry["owner"] == "xzcode" and registry["visual_brand_version"] == "1.0", "Owner or visual brand changed")
    ids, repo_ids, targets, alias_map, old_routes, new_routes = set(), set(), set(), {}, set(), set()
    for row in registry["entries"]:
        ident, target = row["id"], row["target_slug"]
        require(ident not in ids, "Duplicate product ID: " + ident)
        ids.add(ident)
        rid = row["repository_id"]
        require(isinstance(rid, str) and rid.isdigit() and rid not in repo_ids, "Invalid or duplicate GitHub ID")
        repo_ids.add(rid)
        require(row["kind"] in {"application", "library", "brand", "website"}, "Invalid kind")
        require(re.fullmatch(r"ex-[a-z0-9]+(?:-[a-z0-9]+)*", target) and not target.endswith("-ex"), "Invalid EX prefix slug")
        require(target not in targets, "Duplicate target slug")
        targets.add(target)
        display = row["target_display_name"]
        require(re.fullmatch(r"EX [A-Za-z0-9]+(?: [A-Za-z0-9]+)*", display), "Invalid display name")
        require(display.lower().replace(" ", "-") == target, "Display/slug mismatch")
        require(row["target_repository"] == "xzcode/" + target, "Target repository mismatch")
        require(re.fullmatch(r"xzcode/[a-z0-9]+(?:-[a-z0-9]+)*", row["current_repository"]), "Invalid current repository")
        require(row["rename_required"] == (row["current_repository"] != row["target_repository"]), "Rename flag mismatch")
        require(row["migration_state"] in {"planned", "unchanged", "renamed", "integrated", "released"}, "Invalid state")
        if row["migration_state"] != "planned":
            require(not row["rename_required"], "Completed/current repository mismatch")
        for alias in aliases(row):
            key = alias.casefold()
            require(key not in alias_map or alias_map[key] == ident, "Alias collision: " + alias)
            alias_map[key] = ident
        if row["kind"] == "application":
            require(row["website_product_slug"] == target, "Website slug mismatch")
            require(row["target_installer_stem"] == display.replace(" ", "-"), "Installer stem mismatch")
            routes = [{"legacy": f"/{section}/{ident}/{tail}", "target": f"/{section}/{target}/{tail}"}
                      for section, tail in [("products", ""), ("downloads", ""), ("docs", ""), ("products", "versions/")]]
            require(row["website_route_mappings"] == routes, "Route mappings mismatch")
            for route in routes:
                require(route["legacy"] not in old_routes and route["target"] not in new_routes, "Duplicate route")
                old_routes.add(route["legacy"])
                new_routes.add(route["target"])
        else:
            require(row["website_product_slug"] is None and row["target_installer_stem"] is None and not row["website_route_mappings"], "Non-app product route")
        asset = row["asset"]
        path = "approved/v1.0/brand/ex-wordmark-native.png" if row["kind"] == "brand" else f"approved/v1.0/icons/{ident}/native.png"
        require(asset["path"] == path, "Asset identity changed")
        require(asset["brand_version"] == "1.0" and re.fullmatch(r"[0-9a-f]{40}", asset["commit"]) and re.fullmatch(r"[0-9a-f]{64}", asset["sha256"]), "Invalid asset pin")
        file = root / path
        require(file.is_file(), "Missing asset: " + path)
        require(hashlib.sha256(file.read_bytes()).hexdigest() == asset["sha256"], "Asset checksum mismatch: " + ident)
    require({"ex-brand", "ex-zone"} <= ids, "Missing infrastructure records")
    return alias_map


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lookup", help="Resolve old/new slug, repository or display name")
    args = parser.parse_args()
    registry = load_registry()
    index = validate(registry)
    if args.lookup:
        key = args.lookup.casefold()
        require(key in index, "Unknown product or alias")
        print(json.dumps(next(r for r in registry["entries"] if r["id"] == index[key]), ensure_ascii=False, indent=2))
    else:
        rows = registry["entries"]
        print(f"Validated {len(rows)} entries; {sum(r['rename_required'] for r in rows)} planned renames; {len(index)} aliases; "
              f"{sum(len(r['website_route_mappings']) for r in rows)} route mappings; {len(rows)} pinned asset checksums. Read-only.")


if __name__ == "__main__":
    main()

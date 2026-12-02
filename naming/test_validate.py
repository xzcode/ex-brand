import copy
import unittest
from validate import load_registry, validate


class NamingTests(unittest.TestCase):
    def setUp(self):
        self.registry = load_registry()

    def invalid(self, change, message):
        registry = copy.deepcopy(self.registry)
        change(registry["entries"])
        with self.assertRaisesRegex(ValueError, message):
            validate(registry)

    def test_aliases(self):
        a = validate(self.registry)
        for alias in ("shell ex", "ex shell", "ex-shell", "shell-ex", "xzcode/ex-shell"):
            self.assertEqual(a[alias], "shell-ex")
        self.assertEqual(a["ex-series-logos"], "ex-brand")

    def test_n1_baseline(self):
        rows = self.registry["entries"]
        self.assertEqual(len(rows), 15)
        self.assertEqual(sum(r["rename_required"] for r in rows), 0)
        self.assertEqual(sum(r["kind"] == "application" for r in rows), 12)
        self.assertEqual(sum(len(r["website_route_mappings"]) for r in rows), 48)
        self.assertEqual({r["id"] for r in rows if r["migration_state"] == "unchanged"}, {"ex-brand", "ex-zone"})

    def test_duplicate_id(self):
        self.invalid(lambda r: r[1].update(repository_id=r[0]["repository_id"]), "GitHub ID")

    def test_duplicate_target(self):
        self.invalid(lambda r: r[1].update(target_slug=r[0]["target_slug"]), "Duplicate target")

    def test_suffix(self):
        self.invalid(lambda r: r[0].update(target_slug="shell-ex"), "prefix slug")

    def test_alias_collision(self):
        self.invalid(lambda r: r[1]["repository_aliases"].append("xzcode/ex-shell"), "Alias collision")

    def test_display_name(self):
        self.invalid(lambda r: r[0].update(target_display_name="EX-Shell"), "display name")

    def test_repository(self):
        self.invalid(lambda r: r[0].update(target_repository="other/ex-shell"), "repository mismatch")

    def test_route(self):
        self.invalid(lambda r: r[0]["website_route_mappings"][0].update(target="/products/db-ex/"), "Route mappings")

    def test_premature_completion(self):
        self.invalid(lambda r: r[0].update(current_repository="xzcode/shell-ex",rename_required=True,migration_state="renamed"), "Completed/current")

    def test_checksum(self):
        self.invalid(lambda r: r[0]["asset"].update(sha256="0"*64), "Asset checksum")

    def test_asset_path(self):
        self.invalid(lambda r: r[0]["asset"].update(path="approved/v1.0/icons/ex-shell/native.png"), "Asset identity")

    def test_legacy_full_repo_retained_after_rename(self):
        registry = copy.deepcopy(self.registry)
        row = registry["entries"][0]
        row.update(current_repository=row["target_repository"], rename_required=False, migration_state="renamed")
        index = validate(registry)
        self.assertEqual(index["xzcode/shell-ex"], "shell-ex")
        self.assertEqual(index["xzcode/ex-shell"], "shell-ex")

    def test_pilot_identity_and_aliases(self):
        index = validate(self.registry)
        row = next(r for r in self.registry["entries"] if r["id"] == "execvori-ex")
        self.assertEqual(row["target_display_name"], "EX Pilot")
        self.assertEqual(row["target_repository"], "xzcode/ex-pilot")
        self.assertEqual(row["current_repository"], "xzcode/ex-pilot")
        self.assertEqual(row["asset"]["path"], "approved/v1.0/icons/execvori-ex/native.png")
        for alias in ("ex pilot", "ex-pilot", "execvori ex", "ex execvori", "ex-execvori", "xzcode/ex-execvori"):
            self.assertEqual(index[alias], "execvori-ex")

    def test_n2_reconciliation(self):
        rows = self.registry["entries"]
        expected = {r["id"] for r in rows if r["kind"] in {"application","library"}}
        self.assertEqual(len(expected), 13)
        self.assertEqual({r["id"] for r in rows if r["migration_state"] == "renamed"}, expected)
        index = validate(self.registry)
        for row in rows:
            if row["id"] in expected:
                self.assertEqual(row["current_repository"], row["target_repository"])
                self.assertFalse(row["rename_required"])
                self.assertEqual(index["xzcode/" + row["id"]], row["id"])

# =============================================================================
# HYDRA-UMC-CONNECTOR-HUB - tests/test_external_owner_project.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""An owner project from a neighbouring ecosystem is accepted by exact name
only; every other name outside the HYDRA-UMC-*/URTC-* family stays refused."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from hydra_umc_connector_hub.collect import collect_manifests
from hydra_umc_connector_hub.registry import CatalogEntry, verify_catalog_owners
from hydra_umc_connector_hub.schema import EXTERNAL_OWNER_PROJECTS, PROJECT_NAME_PATTERN, validate_adapter_manifest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures"
PUBLISHED = json.loads((ROOT / "schemas" / "adapter-manifest.v1.schema.json").read_text(encoding="utf-8"))
OWNER = "EH3D-HYDRA-BRIDGE"


def _manifest(owner: str) -> dict:
    data = json.loads((FIXTURES / "industrial-opcua.json").read_text(encoding="utf-8"))
    data["adapterId"] = "eh3d-bridge"
    data["ownerProject"] = owner
    return data


class ExternalOwnerProjectTests(unittest.TestCase):
    def test_the_list_holds_exactly_the_one_approved_owner(self):
        self.assertEqual(EXTERNAL_OWNER_PROJECTS, (OWNER,))

    def test_the_exact_name_is_accepted_by_the_validator(self):
        self.assertEqual(validate_adapter_manifest(_manifest(OWNER)), [])

    def test_near_misses_and_other_prefixes_stay_refused(self):
        for bad in (
            "EH3D-HYDRA-BRIDGE-X", "EH3D-HYDRA-BRIDG", "XEH3D-HYDRA-BRIDGE", "EH3D-HYDRA-BRIDGE ",
            "eh3d-hydra-bridge", "EH3D", "EH3D-SERVER", "EH3D-OTHER-BRIDGE", "ARMOR-NODE-SOLAR",
        ):
            self.assertFalse(PROJECT_NAME_PATTERN.fullmatch(bad), bad)
            errors = validate_adapter_manifest(_manifest(bad))
            self.assertTrue(any("ownerProject" in e for e in errors), (bad, errors))

    def test_the_family_names_are_still_accepted(self):
        for good in ("HYDRA-UMC-BRIDGE-CNC", "URTC", "URTC-COMMON", "HYDRA-UMC"):
            self.assertTrue(PROJECT_NAME_PATTERN.fullmatch(good), good)

    def test_the_published_schema_agrees_with_the_validator(self):
        published = re.compile(PUBLISHED["properties"]["ownerProject"]["pattern"])
        for name in (OWNER, "HYDRA-UMC-BRIDGE-CNC", "URTC-COMMON", "EH3D-HYDRA-BRIDGE-X", "EH3D-SERVER", "me", ""):
            self.assertEqual(bool(published.fullmatch(name)), bool(PROJECT_NAME_PATTERN.fullmatch(name)), name)

    def test_the_owner_is_checked_against_its_own_manifest_like_any_other(self):
        entry = CatalogEntry(
            adapter_id="eh3d-bridge", protocol="mqtt", target_kinds=["thing"], owner_project=OWNER,
            sdk_compatibility=">=0.1.0", idempotency="none", capabilities=[], source_path="x.json",
        )
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIn("no real hydra-umc.project.json", verify_catalog_owners([entry], tmp)["eh3d-bridge"])
            (Path(tmp) / OWNER).mkdir()
            manifest_path = Path(tmp) / OWNER / "hydra-umc.project.json"
            manifest_path.write_text(json.dumps({"name": "something-else"}), encoding="utf-8")
            self.assertIn("does not self-identify", verify_catalog_owners([entry], tmp)["eh3d-bridge"])
            manifest_path.write_text(json.dumps({"name": OWNER}), encoding="utf-8")
            self.assertEqual(verify_catalog_owners([entry], tmp), {})

    def test_the_collector_takes_the_manifest_of_that_checkout_and_no_other_foreign_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, registry = Path(tmp) / "eco", Path(tmp) / "registry"
            for name, owner in ((OWNER, OWNER), ("EH3D-SERVER", "EH3D-SERVER")):
                directory = root / name
                (directory / "docs").mkdir(parents=True)
                (directory / "hydra-umc.project.json").write_text(json.dumps({"name": name}), encoding="utf-8")
                (directory / "docs" / "adapter-manifest.json").write_text(json.dumps(_manifest(owner)), encoding="utf-8")
            report = collect_manifests(str(root), str(registry), apply=True)
            self.assertEqual(report.to_dict()["collected"], ["eh3d-bridge"])
            self.assertEqual([p.name for p in registry.glob("*.json")], ["eh3d-bridge.json"])


if __name__ == "__main__":
    unittest.main()

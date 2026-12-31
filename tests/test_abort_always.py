# =============================================================================
# HYDRA-UMC-CONNECTOR-HUB - tests/test_abort_always.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""An abort is never refused because of the cell, and no character of a request breaks the audit file."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from hydra_umc_connector_hub.gate_audit import GateAudit
from hydra_umc_connector_hub.gate_server import CellStateError, GateServiceConfig, _decide
from test_collect_and_gate_service import KEY

try:
    from hydra_umc_connector_hub import sdk_gate
except ImportError:  # pragma: no cover
    sdk_gate = None


FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
ADAPTER = json.loads((FIXTURES / "pnp-openpnp.json").read_text(encoding="utf-8"))
ABORT = next(item for item in ADAPTER["capabilities"] if item["mode"] == "abort")


def manifest(mode):
    return {
        "capabilities": [{"name": "act", "mode": mode, "requiredPermission": "op", "requiredCellState": "operational"}],
        "requiredSafetyGates": ["cell.estop.clear"],
        "sdkCompatibility": ">=0.1",
    }


def evaluate(mode, permissions=frozenset({"op"}), cell_state="SAFE_STOP"):
    request = sdk_gate.CapabilityCallRequest(
        job_id="j", idempotency_key="k", source="s", capability_name="act", cell_state=cell_state, machine_state="IDLE",
        granted_permissions=permissions, cell_mode=None,
    )
    with mock.patch.object(sdk_gate, "validate_adapter_manifest", return_value=[]):
        return sdk_gate.evaluate_capability_call(manifest(mode), request)


class AbortTests(unittest.TestCase):
    def test_an_abort_passes_whatever_the_cell_says(self):
        for state in ("READY", "SAFE_STOP", "FAULT"):
            self.assertTrue(evaluate("abort", cell_state=state).allowed, state)

    def test_an_abort_still_needs_its_permission(self):
        self.assertFalse(evaluate("abort", permissions=frozenset()).allowed)

    def test_a_write_is_still_refused(self):
        self.assertFalse(evaluate("write").allowed)


class GateServiceAbortTests(unittest.TestCase):
    def decide(self, provider):
        with tempfile.TemporaryDirectory() as folder:
            config = GateServiceConfig(str(FIXTURES), GateAudit(str(Path(folder) / "audit.jsonl")), identity_key=KEY, cell_state=provider)
            body = {"adapterId": ADAPTER["adapterId"], "capability": "abortJob", "jobId": "j", "source": "s",
                    "grantedPermissions": [ABORT.get("requiredPermission")]}
            return _decide(config, body)

    def test_an_abort_passes_with_the_cell_stopped_faulted_unreadable_or_unsaid(self):
        def unreadable():
            raise CellStateError("down")

        for provider in (lambda: ("SAFE_STOP", 0.0), lambda: ("FAULT", 0.0), unreadable, None):
            decision = self.decide(provider)
            self.assertTrue(decision["allowed"], decision["reason"])


class AuditCharacterTests(unittest.TestCase):
    def test_line_separators_and_lone_surrogates_survive_a_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "audit.jsonl")
            audit = GateAudit(path)
            for source in ("a\u2028b", "a\u0085b", "a\ud800b"):
                audit.append({"source": source})
            self.assertEqual(GateAudit(path).head(), audit.head())

    def test_a_file_written_with_the_raw_character_can_be_opened(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "audit.jsonl"
            record = GateAudit(str(path)).append({"source": "a\u2028b"})
            path.write_text(json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
            self.assertEqual(GateAudit(str(path)).head()["seq"], 1)


if __name__ == "__main__":
    unittest.main()

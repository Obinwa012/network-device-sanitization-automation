import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from sanitization_demo.console import SimulatedConsole
from sanitization_demo.workflow import Device, Stage, WorkflowEngine, process_devices


class WorkflowEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.device = Device(asset_id="DEMO-001", serial_number="FICTIONAL-00001")

    def test_successful_workflow_collects_facts_and_report(self) -> None:
        result = WorkflowEngine().run(self.device)

        self.assertEqual(result.disposition, "PASSED")
        self.assertEqual(len(result.events), len(Stage))
        self.assertEqual(result.facts["ports_up"], "46")
        self.assertIn("FICTIONAL-00001", result.to_markdown())

    def test_denied_approval_stops_before_destructive_stage(self) -> None:
        console = SimulatedConsole()
        engine = WorkflowEngine(
            console,
            approve=lambda _asset_id, stage: stage is not Stage.CLEAR_DATA,
        )

        result = engine.run(self.device)

        self.assertEqual(result.disposition, "MANUAL_REVIEW")
        self.assertNotIn(Stage.CLEAR_DATA.value, console.commands)

    def test_console_failure_does_not_become_a_pass(self) -> None:
        console = SimulatedConsole(fail_at=Stage.VALIDATE_PORTS.value)

        result = WorkflowEngine(console).run(self.device)

        self.assertEqual(result.disposition, "FAILED")
        self.assertEqual(result.events[-1].status, "failed")

    def test_parallel_processing_preserves_device_order(self) -> None:
        devices = [
            Device(asset_id=f"DEMO-{index:03d}", serial_number=f"FICTIONAL-{index:05d}")
            for index in range(1, 9)
        ]

        results = process_devices(devices, max_workers=8)

        self.assertEqual([result.device for result in results], devices)
        self.assertTrue(all(result.disposition == "PASSED" for result in results))


if __name__ == "__main__":
    unittest.main()

"""Clean-room workflow engine for the synthetic portfolio demo."""

from __future__ import annotations

import re
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable

from .console import ConsoleError, SimulatedConsole


class Stage(str, Enum):
    IDENTIFY = "identify"
    PREPARE = "prepare"
    CLEAR_DATA = "clear-prior-owner-data"
    VALIDATE_PORTS = "validate-ports"
    COLLECT_PROPERTIES = "collect-properties"
    FINAL_RESET = "final-reset"


DESTRUCTIVE_STAGES = {Stage.CLEAR_DATA, Stage.FINAL_RESET}
ApprovalCallback = Callable[[str, Stage], bool]


@dataclass(frozen=True)
class Device:
    """Fictional device identity used by the simulator."""

    asset_id: str
    serial_number: str


@dataclass
class WorkflowEvent:
    stage: Stage
    status: str
    detail: str


@dataclass
class WorkflowResult:
    device: Device
    disposition: str
    events: list[WorkflowEvent] = field(default_factory=list)
    facts: dict[str, str] = field(default_factory=dict)

    def to_markdown(self) -> str:
        lines = [
            f"# Sanitization report: {self.device.asset_id}",
            "",
            f"- Serial number: `{self.device.serial_number}` (fictional)",
            f"- Disposition: **{self.disposition}**",
            "",
            "## Facts",
            "",
        ]
        if self.facts:
            lines.extend(f"- {key}: {value}" for key, value in sorted(self.facts.items()))
        else:
            lines.append("- No facts collected")
        lines.extend(["", "## Events", ""])
        lines.extend(
            f"- `{event.stage.value}` — {event.status}: {event.detail}"
            for event in self.events
        )
        return "\n".join(lines) + "\n"


class WorkflowEngine:
    """Runs one isolated device workflow with approval checkpoints."""

    def __init__(
        self,
        console: SimulatedConsole | None = None,
        *,
        approve: ApprovalCallback | None = None,
        stage_delay: float = 0.0,
    ) -> None:
        self.console = console or SimulatedConsole()
        self.approve = approve or (lambda _asset_id, _stage: True)
        self.stage_delay = stage_delay

    def run(self, device: Device) -> WorkflowResult:
        result = WorkflowResult(device=device, disposition="IN_PROGRESS")

        for stage in Stage:
            if stage in DESTRUCTIVE_STAGES and not self.approve(device.asset_id, stage):
                result.disposition = "MANUAL_REVIEW"
                result.events.append(
                    WorkflowEvent(stage, "stopped", "operator approval was not granted")
                )
                return result

            try:
                response = self.console.send(stage.value)
            except ConsoleError as exc:
                result.disposition = "FAILED"
                result.events.append(WorkflowEvent(stage, "failed", str(exc)))
                return result

            if response.prompt != SimulatedConsole.PROMPT:
                result.disposition = "FAILED"
                result.events.append(
                    WorkflowEvent(stage, "failed", "unexpected console prompt")
                )
                return result

            result.events.append(WorkflowEvent(stage, "completed", response.output))
            result.facts.update(_parse_facts(response.output))
            if self.stage_delay:
                time.sleep(self.stage_delay)

        result.disposition = "PASSED"
        return result


def process_devices(
    devices: list[Device],
    *,
    max_workers: int = 8,
    stage_delay: float = 0.0,
) -> list[WorkflowResult]:
    """Process independent simulated devices in parallel.

    Each device receives its own console and workflow state. Results are
    returned in input order even though the work runs concurrently.
    """

    def run_one(device: Device) -> WorkflowResult:
        return WorkflowEngine(stage_delay=stage_delay).run(device)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        return list(executor.map(run_one, devices))


def _parse_facts(output: str) -> dict[str, str]:
    return dict(re.findall(r"([a-z_]+)=([^\s;]+)", output))

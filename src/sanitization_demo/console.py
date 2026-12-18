"""A fictional console used only by the public demonstration.

The commands are abstract labels, not vendor or employer commands. Keeping the
console behind a small interface mirrors the production design without exposing
its implementation.
"""

from __future__ import annotations

from dataclasses import dataclass


class ConsoleError(RuntimeError):
    """Raised when the simulated device reaches an unexpected state."""


@dataclass(frozen=True)
class ConsoleResponse:
    output: str
    prompt: str


class SimulatedConsole:
    """Prompt-driven state machine for one fictional network device."""

    PROMPT = "demo-device>"

    _RESPONSES = {
        "identify": "model=DEMO-SWITCH-48 firmware=1.0.0",
        "prepare": "device ready for sanitization",
        "clear-prior-owner-data": "prior-owner data cleared; system image retained",
        "validate-ports": "ports_total=48 ports_up=46 ports_down=2",
        "collect-properties": "power=healthy fans=healthy temperature=normal",
        "final-reset": "device returned to first-boot state",
    }

    def __init__(self, *, fail_at: str | None = None) -> None:
        self.fail_at = fail_at
        self.commands: list[str] = []

    def send(self, command: str) -> ConsoleResponse:
        self.commands.append(command)
        if command == self.fail_at:
            raise ConsoleError(f"simulated failure during {command}")
        try:
            output = self._RESPONSES[command]
        except KeyError as exc:
            raise ConsoleError(f"unknown simulated command: {command}") from exc
        return ConsoleResponse(output=output, prompt=self.PROMPT)

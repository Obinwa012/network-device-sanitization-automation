"""Command-line entry point for the synthetic parallel-processing demo."""

from __future__ import annotations

import argparse
import time

from .workflow import Device, process_devices


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--devices", type=int, default=8, help="number of fictional devices")
    parser.add_argument(
        "--stage-delay",
        type=float,
        default=0.05,
        help="simulated seconds per stage, used to show parallel execution",
    )
    args = parser.parse_args()
    if args.devices < 1:
        parser.error("--devices must be at least 1")

    devices = [
        Device(asset_id=f"DEMO-{index:03d}", serial_number=f"FICTIONAL-{index:05d}")
        for index in range(1, args.devices + 1)
    ]

    started = time.perf_counter()
    results = process_devices(
        devices,
        max_workers=min(args.devices, 11),
        stage_delay=args.stage_delay,
    )
    elapsed = time.perf_counter() - started

    for result in results:
        print(
            f"{result.device.asset_id}: {result.disposition} "
            f"({result.facts.get('ports_up', '?')}/{result.facts.get('ports_total', '?')} ports up)"
        )
    print(f"\nProcessed {len(results)} fictional devices in {elapsed:.2f} seconds.")


if __name__ == "__main__":
    main()

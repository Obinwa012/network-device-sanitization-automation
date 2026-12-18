# Network Device Sanitization Automation

A sanitized portfolio case study and synthetic demonstration of a multi-platform network-device refurbishment system I designed at work.

> **Publication boundary:** This repository contains no employer procedures, production code, internal paths, customer information, credentials, or device identifiers. The executable demo uses a fictional device, abstract commands, and synthetic data. The guide-library image below omits the internal folder path and account controls while preserving the guide names, modification dates, and authorship.

## Problem

Refurbishing used enterprise network equipment manually is slow and inconsistent. Every device must be recovered, cleared of prior-owner configuration and files, tested, documented, and reset before resale. When several technicians perform the work, small procedural differences can create quality and data-removal risks.

## What I built

I researched multiple enterprise network platforms and created a standardized six-stage sanitization and validation workflow. I then turned the documentation into an internal knowledge hub so technicians could:

- follow the same procedure for every device;
- ask questions about individual steps;
- answer one another's questions;
- propose corrections and improvements as new platforms were added.

Later, I converted the manual console workflow into Python automation for SecureCRT. The production automation coordinates operator checkpoints with device commands, captures evidence, parses hardware and port-test results, and produces a per-device report. Running independent console sessions in parallel increased throughput from one device at a time to approximately **8–11 devices in the time previously required for one**.

The approach was subsequently adopted for use by additional company locations.

### Platform guide library

The image below shows a portion of the platform guides I researched and authored over several months. The modification dates and authorship are retained as evidence of the project's development; the internal folder path, account controls, and procedure contents are omitted.

![Platform sanitization guides authored by Samuel Obiajunwa over several months](docs/assets/platform-guides-history-by-samuel-obiajunwa.png)

## Engineering highlights

- State-machine design for a multi-stage hardware workflow
- Serial-console automation with prompt detection and timeout handling
- Human-in-the-loop checkpoints before destructive or physical steps
- Parallel execution across independent console sessions
- Structured event logging and per-device evidence reports
- Parsing of interface, inventory, environment, and version output
- Defensive handling of unexpected prompts, failed access, and incomplete boots
- Knowledge-management workflow for questions, answers, and suggested revisions

## Synthetic demo

The demo in this repository is a clean-room simulation. It does not connect to hardware and does not contain vendor or employer commands. It demonstrates the transferable engineering ideas:

1. explicit workflow stages;
2. operator approval before a destructive stage;
3. prompt-based console interaction;
4. synthetic port validation;
5. structured report generation;
6. parallel processing of independent devices.

Run it with Python 3.10 or newer:

```bash
python -m sanitization_demo.demo --devices 8
```

From the repository root, set `PYTHONPATH=src` first, or install the package in editable mode:

```bash
python -m pip install -e .
python -m sanitization_demo.demo --devices 8
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Results

- Standardized sanitization across multiple network platforms
- Reduced dependence on tribal knowledge
- Enabled new technicians to train from a shared, searchable source
- Increased parallel processing capacity to roughly 8–11 devices
- Supported rollout beyond the original site

## Skills demonstrated

Python, SecureCRT scripting, serial-console automation, enterprise networking, hardware diagnostics, technical writing, process design, knowledge management, and operational safety controls.

## Repository guide

- [`docs/architecture.md`](docs/architecture.md) — system design and safety model
- [`examples/sample-report.md`](examples/sample-report.md) — fictional output from the simulator
- [`src/sanitization_demo/`](src/sanitization_demo/) — synthetic demonstration code
- [`tests/`](tests/) — automated tests

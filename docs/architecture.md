# Architecture

## System overview

The production system has three layers:

1. **Knowledge layer** — platform guides organized around a common workflow, with questions, answers, and suggested revisions attached to the relevant step.
2. **Automation layer** — Python scripts running inside independent SecureCRT console sessions.
3. **Evidence layer** — timestamped events and a structured report for every processed device.

The public simulator models only the automation layer's general design. It replaces hardware and vendor commands with a fictional console.

```text
Operator
   |
   | approval checkpoints
   v
Workflow engine ----> Console adapter ----> Device
   |                       |
   | stage events          | prompt/output
   v                       v
Report builder <------ Output parser
```

## Workflow model

Each device moves through explicit stages rather than one long procedural script. A stage can:

- send an abstract operation to the console adapter;
- wait for an expected prompt;
- parse structured facts from output;
- request operator approval;
- record a pass, failure, or manual-intervention result.

This separation makes failure handling safer. If a device does not reach the expected state, the workflow stops for that device instead of continuing to send commands blindly. Other independent devices can continue processing.

## Safety controls

- Destructive stages require explicit operator approval.
- Every console session is isolated by device.
- Unexpected prompts stop the affected workflow.
- Physical validation remains a human checkpoint.
- Reports distinguish automated observations from operator decisions.
- A failed or ambiguous result is never silently converted into a pass.

## Parallelism

Parallelism comes from independent devices and console sessions, not from sending concurrent commands to one device. Each workflow owns its state, event log, and report, which prevents results from being mixed between devices.

## Knowledge hub design

The documentation is organized so a technician can move from a platform guide to the exact workflow step causing confusion. Questions and proposed corrections stay attached to that step, turning individual troubleshooting into reusable team knowledge.

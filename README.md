# Water Pumping Station — SCADA and Controls Simulation

**Version 0.1.0 | Ignition 8.3.10 · Perspective · Python/Jython · Core Historian**

A working single-pump water storage simulation built in Ignition Maker Edition as a hands-on industrial automation portfolio project. It demonstrates process monitoring, automatic equipment sequencing, operator controls, alarm handling, historical trending, and functional commissioning.

![Automatic operation with tank level history and station controls](images/automatic-cycle.png)

*Actual Perspective session: Auto mode enabled, manual control unavailable, and repeated tank fill/drain cycles visible in the ten-minute historian trend.*

## Implemented functionality

- Desktop operator HMI for tank TK-101 and inlet pump P-101.
- Manual/Auto operating modes with separate command and simulated pump-status tags.
- Automatic pump start at 30% and stop at 80% using hysteresis.
- Gateway timer simulates tank filling and constant demand; level bounded to 0–100%.
- Mode-dependent operator controls and pause-only initial level adjustment.
- High-priority Tank High alarm above 90%, acknowledgment and clearance.
- Core Historian-backed Power Chart for recent tank level history.

## System architecture

```mermaid
flowchart TD
    HMI["Perspective HMI"] <-->|Tag bindings| TAGS["Default tag provider / TankDemo"]
    TAGS <-->|Read and write| TIMER["Gateway timer: TankSimulation"]
    TAGS --> ALARM["Alarm engine"]
    TAGS --> HISTORY["LabHistory Core Historian"]
    ALARM --> HMI
    HISTORY --> HMI
```

The Gateway timer implements both the process model and pump sequence; Ignition Perspective is the supervisory interface. No physical PLC or field equipment is connected.

## Sequence of operations

| Condition | Pump behavior |
| --- | --- |
| Simulation paused | Pump stopped; level held; manual request cleared on successful timer evaluation |
| Manual mode | Follows ManualRun |
| Auto: level <= 30% | Starts |
| Auto: level >= 80% | Stops |
| Auto: between thresholds | Retains previous pump state |

Every 1,000 ms plus execution time, the fixed-delay timer reads the five tags, validates tag quality, evaluates the control sequence and updates the model. Inflow is 2.0 percentage points per simulated tick with the pump on; fixed demand is 0.5 points per tick. Net filling is +1.5 points per tick and draining is −0.5. These are illustrative simulation rates rather than engineered hydraulic specifications.

## Operating evidence

### Operator overview

![HMI in Manual mode with the simulation paused at 50 percent](images/hmi-overview.png)

### Alarm response

![Active high-priority Tank High alarm at 95 percent](images/high-level-alarm.png)

The alarm test screenshot shows the active, unacknowledged Tank High alarm at 95% level. The automatic trend screenshot records a maximum of 81%, consistent with discrete timer evaluation around the 80% stop threshold. Its 25% minimum includes the manual initialization, not the steady cycling lower threshold.

## Verification

- **12 of 12 live functional acceptance tests passed**, as performed and recorded by the project author on December 31, 2026. See the [commissioning results](docs/commissioning-tests.md) for procedures and evidence.
- **Five automated mock test methods passed**, including ten operating-state cases, bad tag quality, pause behavior, a 500-tick cycle and Auto-to-Manual transition. Run `python tests/test_simulation.py` from the repository root (Python 3; no Ignition installation needed for mock tests).

The mock tests and live commissioning are separate. Import of the public, identifier-sanitized project archive on a fresh Gateway has not yet been verified.

## Reproduce and inspect

| Resource | Description |
| --- | --- |
| [Setup guide](docs/setup-guide.md) | Requirements and import procedure |
| [Ignition project](ignition/TankDemo.zip) | Perspective views and Gateway timer export; local identifiers sanitized |
| [Tag export](ignition/tags.json) | Five memory tags, alarm and history settings |
| [Control script](scripts/TankSimulation.py) | Readable copy of the installed timer logic |
| [Tag list](docs/tag-list.md) | Data types and signal ownership |
| [Control narrative](docs/control-narrative.md) | Detailed operating sequence and assumptions |
| [Commissioning results](docs/commissioning-tests.md) | Functional procedures, results and evidence |

## Roadmap

- v0.2: equipment interlocks, permissives and simulated faults.
- v0.3: variable demand and multi-pump lead/lag operation.
- Future: CODESYS PLC integration over OPC UA, communications diagnostics, backup/restore and recovery testing.

## Scope

Personal, non-commercial training simulation, not production control software. The high-level alarm does not trip the pump; there is no independent equipment feedback, PLC connection or safety-rated logic. The project was developed through hands-on configuration, testing and AI-assisted instruction/scripting. The screenshots are genuine results from the running project. No screen recording is included at this milestone.

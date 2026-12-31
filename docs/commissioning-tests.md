# Functional commissioning results

**Release:** v0.1.0  
**Test date:** December 31, 2026  
**Environment:** Ignition Maker Edition 8.3.10; single-pump memory-tag simulation  
**Result:** 12/12 passed (project author reported all tests passed).

The procedures and qualitative observations below are preserved from the author’s completed checklist. Screenshots corroborate selected results; timing and individual numeric readings not recorded during testing have not been reconstructed.

| ID | Procedure | Expected result | Recorded observation | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| T01 | Pause; set level to 50%; wait several ticks | Level remains stable; pump and manual request false | Level remains stable; pump and manual request false | PASS | [HMI overview](../images/hmi-overview.png) (paused at 50%) |
| T02 | Manual; start simulation and issue run command | PumpRun true; level rises 1.5 points per tick | PumpRun true; level rises 1.5 points per tick | PASS | Author observation |
| T03 | Release ManualRun | PumpRun false; level falls 0.5 points per tick | PumpRun false; level falls 0.5 points per tick | PASS | Author observation |
| T04 | In Auto, try manual control | Manual switch disabled; script ignores manual request | Manual switch disabled; script ignores manual request | PASS | [Auto screenshot](../images/automatic-cycle.png) |
| T05 | Pause, set level to 25%, select Auto and resume | Pump starts | Pump starts | PASS | [Auto trend](../images/automatic-cycle.png) |
| T06 | Let tank fill past 80% | Pump stops on next qualifying evaluation | Pump stops on next qualifying evaluation | PASS | [Auto trend](../images/automatic-cycle.png) |
| T07 | Observe drain through mid-band and below 30% | Pump stays off until lower threshold, then starts | Pump stays off until lower threshold, then starts | PASS | [Auto trend](../images/automatic-cycle.png); [alarm screenshot](../images/high-level-alarm.png) also shows repeated cycles |
| T08 | Switch from running Auto to Manual after at least one Auto evaluation | Pump stops; fresh manual request required | Pump stops; fresh manual request required | PASS | Author observation |
| T09 | While paused set level to 95% | Tank High appears, high priority | Tank High appears, high priority | PASS | [High alarm](../images/high-level-alarm.png) |
| T10 | Acknowledge at 95%; lower level below 90% | Acknowledgment does not clear active condition; lowering clears it | Acknowledgment does not clear active condition; lowering clears it | PASS | Author observation |
| T11 | Observe several Auto cycles in recent Power Chart | Repeated rise and fall; capture actual trend | Repeated rise and fall; capture actual trend | PASS | [Auto trend](../images/automatic-cycle.png) |
| T12 | Test slider when paused and running | Enabled only when paused | Enabled only when paused | PASS | [Paused](../images/hmi-overview.png) and [running](../images/automatic-cycle.png) |

## Evidence notes

- The paused overview shows 50% level, Manual mode, pump stopped and zero active alarms.
- The automatic screenshot shows Auto mode, simulation enabled, manual switch disabled, a 34% tank display (chart current value 34.5%), and a ten-minute trend with initial minimum 25% and maximum 81%. The trend includes at least one complete peak-to-peak cycle and partial following cycle.
- The alarm screenshot shows 95% level with the simulation paused and high-priority Tank High active and unacknowledged. The historical trace also shows multiple automatic cycles before the manual alarm test.
- Only tank level history is recorded in v0.1. Pump status is visible live, not stored as a separate pen.

The [mock tests](../tests/test_simulation.py) exercise the saved timer independently of live Ignition. A fresh Gateway import of the public archive has not yet been tested.

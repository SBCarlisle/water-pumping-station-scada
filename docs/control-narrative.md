# Control narrative

## Purpose and boundaries

One simulated inlet pump supplies a storage tank; a constant demand draws water out. P-101 and TK-101 are display identifiers, not additional tags. The Gateway timer provides both the control sequence and the process model.

## Operating sequence

1. Read SimEnabled, AutoMode, ManualRun, PumpRun and level.
2. If any reading has bad quality, return without updating tags.
3. If paused, clear PumpRun and ManualRun and leave level unchanged.
4. In Manual, follow ManualRun.
5. In Auto, start at level <= 30, stop at level >= 80, otherwise retain PumpRun from the previous evaluation. Clear a stored manual request whenever Auto is evaluated.
6. Calculate new level = current level + inflow - demand. Inflow is 2.0 when pumping and 0 otherwise; demand is 0.5. All rates are percentage points per simulated tick.
7. Clamp the level to 0–100 and write PumpRun and level.

## Operator interaction

Manual control is enabled only when simulation is running in Manual mode. The initial-level slider is enabled only when paused. The pump label reads PumpRun, not ManualRun. After Auto has been evaluated, returning to Manual requires a new manual run request. Pressing pause clears the run request on the next successful timer evaluation.

One timer only should write the process values. A copied project or direct tag writes can bypass the HMI restrictions.

## Timing and limitations

Timer: 1,000 ms, fixed delay, dedicated thread. Thresholds are evaluated using the current level before the next level update; small overshoot is possible. Paused is not an emergency stop. Bad quality causes a skipped update, not a guaranteed safe shutdown. No high-high shutdown, low-level interlock, independent motor feedback, fault detection, hardware, or production safety logic is claimed. The simulation saturates at its limits and does not model actual overflow.

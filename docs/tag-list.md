# Tag list

Provider: `default`; folder: `TankDemo`. All five are memory tags.

| Tag | Data type | Configured initial/default value | Writer | Meaning |
| --- | --- | --- | --- | --- |
| level | Float4 | 50.0 | Gateway timer; manual slider when paused | Simulated level, % of capacity |
| PumpRun | Boolean | false | Gateway timer | Simulated operating status; not independent motor feedback |
| SimEnabled | Boolean | false | Operator switch | Enable cyclic process updates |
| AutoMode | Boolean | false | Operator switch | False = Manual; true = Auto |
| ManualRun | Boolean | false | Operator switch; timer clears in Auto/pause | Manual run request |

Level has a high-priority Above Value alarm named Tank High, setpoint 90.0. History is enabled on level using LabHistory, periodic sampling and deadband off; saved sample-rate number is 1. Verify sample-rate units in the Tag Editor. PumpRun is not historized in v0.1; only level is stored.

The [configuration snapshot](../config/tag-definitions.snapshot.json) is reference material. Use the [official Designer export](../ignition/tags.json) for imports.

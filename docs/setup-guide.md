# Reproduce the simulation

## Requirements

- Ignition Maker Edition or a compatible licensed Ignition 8.3.10 or later compatible release.
- Perspective and Historian Core functionality.
- A separate test Gateway with no conflicting TankDemo tags or scripts. Do not restore a full Gateway backup into an existing installation.

## Import and configure

1. Start a test Gateway and open the Designer Launcher.
2. Under Services > Historians > Historians, create a Core Historian named `LabHistory`. The development instance uses hourly partitions and PRUNE with a one-hour age threshold; choose retention appropriate to your test system.
3. In the Gateway, go to Platform > System > Projects and import [TankDemo.zip](../ignition/TankDemo.zip). If possible, keep the imported project disabled until its tags are ready. Alternatively use Designer File > Import in a new empty project.
4. Open a Designer connected to the test Gateway. Import [tags.json](../ignition/tags.json) into the root of the `default` tag provider using Import Tags > Direct and collision policy Abort. The file represents the TankDemo folder and its five memory tags; verify that it is not nested inside another TankDemo folder.
5. Verify five tag definitions, level at 50%, Boolean values false, Tank High alarm and LabHistory as the level's history provider. Keep SimEnabled false initially.
6. Enable the project and confirm only one TankSimulation timer is active against those tags. Timer settings: 1,000 ms, Fixed Delay, Dedicated, enabled.
7. **Reconnect the historical pen.** Open Main in Designer and select the Power Chart. The archive uses `YOUR_GATEWAY` as the historical source identifier. After history begins collecting, use Browse Tags to select the local LabHistory level tag and remove the placeholder pen. Save the view. The project global defaults reference a sample SQL database that is not needed by this simulation; no external database connection is required.
8. Launch the Perspective session at its root page. In Designer Preview Mode, use Read/Write communication mode to test the controls.
9. Run the [commissioning tests](commissioning-tests.md). Pause when finished.

## Export portability

The project was exported using Designer File > Export. The public ZIP is a copy with the original local Gateway name and last-modifying user aliases replaced; resource manifests and control code are retained. Ignition may recalculate resource modification signatures. The official tag export is unchanged. A clean import of the sanitized ZIP has not yet been verified. If needed, reconstruct the timer from the readable [script](../scripts/TankSimulation.py) and consult the tag definitions.

## Reference documentation

- [Project Export and Import](https://docs.inductiveautomation.com/docs/8.3/platform/projects/project-export-and-import)
- [Exporting and Importing Tags](https://docs.inductiveautomation.com/docs/8.3/platform/tags/exporting-and-importing-tags)
- [Core Historian](https://docs.inductiveautomation.com/docs/8.3/ignition-modules/tag-historian/tag-history-providers/internal-historian-questdb)
- [Power Chart](https://docs.inductiveautomation.com/docs/8.3/appendix/components/perspective-components/perspective-chart-palette/perspective-power-chart)

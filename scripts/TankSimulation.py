def handleTimerEvent():
	base = "[default]TankDemo/"
	names = ["SimEnabled", "AutoMode", "ManualRun", "PumpRun", "level"]
	readings = system.tag.readBlocking([base + name for name in names])

	if not all(r.quality.isGood() for r in readings):
		return

	sim_enabled = readings[0].value
	auto_mode = readings[1].value
	manual_run = readings[2].value
	pump_running = readings[3].value
	level = float(readings[4].value)

	if not sim_enabled:
		system.tag.writeBlocking([base + "PumpRun", base + "ManualRun"], [False, False])
		return

	if auto_mode:
		if level <= 30.0:
			pump_running = True
		elif level >= 80.0:
			pump_running = False
		if manual_run:
			system.tag.writeBlocking([base + "ManualRun"], [False])
	else:
		pump_running = manual_run

	inflow = 2.0 if pump_running else 0.0
	new_level = max(0.0, min(100.0, level + inflow - 0.5))

	system.tag.writeBlocking([base + "PumpRun", base + "level"], [pump_running, new_level])
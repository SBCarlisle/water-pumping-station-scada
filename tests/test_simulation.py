# Run with Python 3: python tests/test_simulation.py
# Executes the saved timer against an in-memory mock, not Ignition.
from pathlib import Path
import unittest

class Reading:
    def __init__(self, value, good=True):
        self.value = value
        self.good = good
        self.quality = self
    def isGood(self):
        return self.good

class MockTag:
    def __init__(self, values, good=True):
        self.values = dict(values)
        self.good = good
        self.writes = []
    def readBlocking(self, paths):
        return [Reading(self.values[p.split("/")[-1]], self.good) for p in paths]
    def writeBlocking(self, paths, values):
        self.writes.extend(zip(paths, values))
        for path, value in zip(paths, values):
            self.values[path.split("/")[-1]] = value

class MockSystem:
    def __init__(self, tag):
        self.tag = tag

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "TankSimulation.py").read_text(encoding="utf-8")
NAMES = ["SimEnabled", "AutoMode", "ManualRun", "PumpRun", "level"]

class SimulationTests(unittest.TestCase):
    def fixture(self, state, good=True):
        tag = MockTag(zip(NAMES, state), good)
        scope = {"system": MockSystem(tag)}
        exec(compile(SCRIPT, "TankSimulation.py", "exec"), scope)
        return tag, scope["handleTimerEvent"]

    def test_operating_cases(self):
        cases = [
            ((False, False, True, True, 50), (False, False, 50)),
            ((True, False, True, False, 50), (True, True, 51.5)),
            ((True, False, False, True, 50), (False, False, 49.5)),
            ((True, True, True, False, 30), (False, True, 31.5)),
            ((True, True, False, False, 50), (False, False, 49.5)),
            ((True, True, False, True, 50), (False, True, 51.5)),
            ((True, True, True, True, 80), (False, False, 79.5)),
            ((True, True, False, False, 90), (False, False, 89.5)),
            ((True, False, True, True, 99.5), (True, True, 100)),
            ((True, False, False, False, 0.2), (False, False, 0)),
        ]
        for before, after in cases:
            with self.subTest(before=before):
                tags, run = self.fixture(before)
                run()
                self.assertEqual(tuple(tags.values[n] for n in NAMES[2:]), after)

    def test_paused_does_not_write_level(self):
        tags, run = self.fixture((False, False, True, True, 50))
        run()
        self.assertNotIn("[default]TankDemo/level", [p for p, v in tags.writes])

    def test_bad_quality(self):
        tags, run = self.fixture((True, True, True, False, 30), False)
        run()
        self.assertEqual(tags.writes, [])

    def test_repeated_cycle(self):
        tags, run = self.fixture((True, True, False, False, 50))
        starts = stops = 0
        for _ in range(500):
            previous = tags.values["PumpRun"]
            run()
            current = tags.values["PumpRun"]
            starts += int(current and not previous)
            stops += int(previous and not current)
            self.assertTrue(29.5 <= tags.values["level"] <= 81.5)
        self.assertGreaterEqual(starts, 3)
        self.assertGreaterEqual(stops, 3)

    def test_auto_to_manual(self):
        tags, run = self.fixture((True, True, True, True, 50))
        run()
        tags.values["AutoMode"] = False
        run()
        self.assertFalse(tags.values["PumpRun"])

if __name__ == "__main__":
    unittest.main(verbosity=2)

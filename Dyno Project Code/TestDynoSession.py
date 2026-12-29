import unittest
from DynoSession import DynoSession, Measurement

class TestDynoSession(unittest.TestCase):

    def setUp(self):

        self.session = DynoSession(historyLimit=3)

    def test_initial_state(self):

        self.assertEqual(len(self.session.history), 0)
        self.assertIsNone(self.session.current)
        self.assertIsNone(self.session.peakHP)
        self.assertIsNone(self.session.peakTorque)
        self.assertIsNone(self.session.peakRPM)
    def test_first_measurement(self):

        measurement = Measurement(
            time=0.0,
            rpm=4000,
            torque=300,
            horsepower=228.5
        )

        self.session.addMeasurement(measurement)

        self.assertEqual(len(self.session.history), 1)

        self.assertIs(self.session.current, measurement)
        self.assertIs(self.session.peakRPM, measurement)
        self.assertIs(self.session.peakTorque, measurement)
        self.assertIs(self.session.peakHP, measurement)

    def test_peak_measurements(self):

        measurements = [
                Measurement(0.0, 4000, 300, 228.5),
                Measurement(1.0, 4200, 365, 291.9),
                Measurement(2.0, 5800, 290, 320.3),
                Measurement(3.0, 6500, 240, 297.0)
            ]
        
        for measurement in measurements:
                self.session.addMeasurement(measurement)
        
        self.assertEqual(self.session.peakTorque.rpm, 4200)
        self.assertEqual(self.session.peakHP.rpm, 5800)
        self.assertEqual(self.session.peakHP.horsepower, 320.3)
        self.assertEqual(self.session.peakTorque.torque, 365)
        self.assertEqual(self.session.peakRPM.rpm, 6500)
        
    def test_history_limit(self):
        measurements = [
                Measurement(0.0, 4000, 300, 228.5),
                Measurement(1.0, 4200, 365, 291.9),
                Measurement(2.0, 5800, 290, 320.3),
                Measurement(3.0, 6500, 240, 297.0),
                Measurement(4.0, 5500, 295, 320)
        ]

        for measurement in measurements:
                self.session.addMeasurement(measurement)

        self.assertEqual(len(self.session.history), 3)
        self.assertEqual(self.session.history[0], measurements[2])
        self.assertEqual(self.session.history[2], measurements[4])

    def test_peak_persistence(self):

        measurements = [
                Measurement(0.0, 4000, 300, 228.5),
                Measurement(1.0, 4200, 365, 291.9),
                Measurement(2.0, 5800, 290, 320.3),
                Measurement(3.0, 6500, 240, 297.0),
                Measurement(4.0, 5500, 295, 320),
                Measurement(5.0, 4900, 300, 280)
        ]

        for measurement in measurements:
            self.session.addMeasurement(measurement)

        self.assertIs(self.session.peakHP, measurements[2])
        self.assertEqual(self.session.peakHP.rpm, measurements[2].rpm)

if __name__ == "__main__":
    unittest.main()
from dataclasses import dataclass
from collections import deque

@dataclass(frozen=True)
class Measurement:
    time: float
    rpm: int
    torque: float
    horsepower: float

class DynoSession:

    def __init__(self, historyLimit=None):

        self.history = deque(maxlen=historyLimit)

        self.current = None

        self.peakRPM = None
        self.peakTorque = None
        self.peakHP = None

    def addMeasurement(self, measurement: Measurement):

        self.history.append(measurement)

        self.current = measurement

        if self.peakRPM is None or measurement.rpm > self.peakRPM.rpm:
            self.peakRPM = measurement
        if self.peakTorque is None or measurement.torque > self.peakTorque.torque:
            self.peakTorque = measurement
        if self.peakHP is None or measurement.horsepower > self.peakHP.horsepower:
            self.peakHP = measurement

if __name__ == "__main__":

    session = DynoSession()

    measurements = [
        Measurement(0.0, 1000, 180, 34.3),
        Measurement(1.0, 2500, 280, 133.3),
        Measurement(2.0, 4200, 365, 291.9),
        Measurement(3.0, 5800, 290, 320.3),
        Measurement(4.0, 6500, 240, 297.0)
    ]

    for measurement in measurements:
        session.addMeasurement(measurement)
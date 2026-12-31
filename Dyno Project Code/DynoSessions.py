from dataclasses import dataclass
from collections import deque
from enum import Enum, auto

@dataclass(frozen=True)
class Measurement:
    time: float
    rpm: int
    torque: float
    horsepower: float
    direction: Direction

class Direction(Enum):

    UNKNOWN = auto()
    ACCELERATING = auto()
    DECELERATING = auto()
    STEADY = auto()

class DynoSession:

    def __init__(self, historyLimit=None, rpmRateTolerance=50.0):

        self.history = deque(maxlen=historyLimit)

        self.rpmRateTolerance = rpmRateTolerance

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

    @staticmethod
    def classifyDirection(
    previous: Measurement | None,
    currentRPM: int,
    currentTime: float,
    tolerance: float = 50.0
) -> Direction:

        if tolerance < 0:
            raise ValueError("Tolerance cannot be negative")

        if previous is None:
            return Direction.UNKNOWN

        deltaRPM = currentRPM - previous.rpm
        deltaTime = currentTime - previous.time

        if deltaTime <= 0:
            raise ValueError(
                "Measurement timestamps must increase"
            )

        rpmRate = deltaRPM / deltaTime

        if abs(rpmRate) <= tolerance:
            return Direction.STEADY

        if rpmRate > 0:
            return Direction.ACCELERATING

        return Direction.DECELERATING

    def recordMeasurement(
    self,
    time: float,
    rpm: int,
    torque: float,
    horsepower: float
) -> Measurement:

        direction = DynoSession.classifyDirection(
            previous=self.current,
            currentRPM=rpm,
            currentTime=time,
            tolerance=self.rpmRateTolerance
        )

        measurement = Measurement(
            time=time,
            rpm=rpm,
            torque=torque,
            horsepower=horsepower,
            direction=direction
        )

        self.addMeasurement(measurement)

        return measurement
            

if __name__ == "__main__":

    session = DynoSession(
        historyLimit=100,
        rpmRateTolerance=5
    )

    rpmValues = [
        1000, 2000, 3000, 4000,
        5000, 4500, 4200, 4203,
        4201, 5500
    ]

    for i, rpm in enumerate(rpmValues):

        measurement = session.recordMeasurement(
            time=i * 0.1,
            rpm=rpm,
            torque=0.0,
            horsepower=0.0
        )

        print(measurement.rpm, measurement.direction.name)
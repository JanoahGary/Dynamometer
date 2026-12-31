import sys
from DynoSessions import DynoSession, Measurement, Direction
import serial
from DynoGraph import DynoGraph

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QWidget,
    QVBoxLayout,
    QGridLayout
)

from PySide6.QtCore import Qt


class MetricCard(QWidget):

    def __init__(self, title, color):
        super().__init__()
        self.session = DynoSession(historyLimit=6000)

        self.titleLabel = QLabel(title)
        self.valueLabel = QLabel("—")
        self.detailLabel = QLabel("")

        for label in (
        self.titleLabel,
        self.valueLabel,
        self.detailLabel
        ):
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.titleLabel.setStyleSheet("""
            font-size: 15px;
            font-weight: bold;
        """)

        self.valueLabel.setStyleSheet(f"""
            font-size: 30px;
            font-weight: bold;
            color: {color};
        """)

        self.detailLabel.setStyleSheet("""
            font-size: 13px;
            color: gray;
        """)

        layout = QVBoxLayout(self)

        layout.addWidget(self.titleLabel)
        layout.addWidget(self.valueLabel)
        layout.addWidget(self.detailLabel)

    def updateValue(self, value, *, rpm=None):

        self.valueLabel.setText(str(value))

        if rpm is not None:
            self.detailLabel.setText(f"@ {rpm} RPM")
        else:
            self.detailLabel.setText("")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("QMainWindow { background-color: #000000; }")

        self.session = DynoSession(historyLimit=6000)

        self.setWindowTitle('Dyno Application')

        self.resize(1000, 700)

        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)

        mainLayout = QVBoxLayout(centralWidget)

        self.graph = DynoGraph()

        measurementGrid = QGridLayout()
        measurementGrid.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.measurementLabels = {}

        measurements = [
        ("Status", "#9333EA"),
        ("Peak HP", "#22C55E"),
        ("Peak Torque", "#EA580C"),
        ("Peak RPM", "#DB2777"),
        ("Elapsed Time", "#0891B2"),
        ("Current HP", "#CA8A04"),
        ("Current Torque", "#E5E7EB"),
        ("Current RPM", "#DC2626")
        ]

        numberOfColumns = 4

        self.cards = {}

        for i, (name, color) in enumerate(measurements):

            card = MetricCard(name, color)

            row = i // numberOfColumns
            column = i % numberOfColumns

            measurementGrid.addWidget(card, row, column)

            self.cards[name] = card

        for column in range(numberOfColumns):
            measurementGrid.setColumnStretch(column, 1)

        mainLayout.addWidget(self.graph, 3)
        mainLayout.addLayout(measurementGrid, 1)       

        testMeasurement = Measurement(
            time=0.0,
            rpm=4500,
            torque=327,
            horsepower=280.2,
            direction=Direction.UNKNOWN
        )

        self.handleMeasurement(testMeasurement)

        rpm = [measurement.rpm for measurement in self.session.history]

        torque = [measurement.torque for measurement in self.session.history]

        horsepower = [measurement.horsepower for measurement in self.session.history]

        self.graph.updateGraph(rpm, torque, horsepower)

    def refreshDashboard(self):

        current = self.session.current
        peakRPM = self.session.peakRPM
        peakTorque = self.session.peakTorque
        peakHP = self.session.peakHP


        if current is None:
            return
        
        self.cards["Current RPM"].updateValue(current.rpm)

        self.cards["Current HP"].updateValue(
        current.horsepower
        )

        self.cards["Current Torque"].updateValue(
        current.torque
        )

        if peakHP is not None:
            self.cards["Peak HP"].updateValue(peakHP.horsepower, rpm=peakHP.rpm)

        if peakRPM is not None:
            self.cards["Peak RPM"].updateValue(peakRPM.rpm)

        if peakTorque is not None:
            self.cards["Peak Torque"].updateValue(peakTorque.torque, rpm=peakTorque.rpm)

        

    def handleMeasurement(self, measurement: Measurement):

        self.session.addMeasurement(measurement)

        self.refreshDashboard()     

app = QApplication()

window = MainWindow()

window.show()

app.exec()
import sys
from DynoSession import DynoSession, Measurement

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

        self.setWindowTitle('Dyno Application')

        self.resize(1000, 700)

        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)

        mainLayout = QVBoxLayout(centralWidget)

        graphLabel = QLabel("Live Graph")
        graphLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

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

        mainLayout.addWidget(graphLabel, 3)
        mainLayout.addLayout(measurementGrid, 1)       

        self.cards["Status"].updateValue("Connected")
        self.cards["Peak HP"].updateValue(320, rpm=5800)
        self.cards["Peak Torque"].updateValue(365, rpm=4200)
        self.cards["Peak RPM"].updateValue(6500)

        self.cards["Elapsed Time"].updateValue("00:24")
        self.cards["Current HP"].updateValue(280)
        self.cards["Current Torque"].updateValue(327)
        self.cards["Current RPM"].updateValue(4500)         

app = QApplication()

window = MainWindow()

window.show()

app.exec()
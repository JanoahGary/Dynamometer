from PySide6.QtWidgets import QWidget
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

class DynoGraph(FigureCanvasQTAgg):

    def __init__(self):

        figure = Figure(layout="constrained")

        figure.set_facecolor("#000000")

        super().__init__(figure)

        self.torqueAxis = self.figure.add_subplot(111)

        self.torqueAxis.set_facecolor("#000000")

        self.torqueAxis.tick_params(axis='both', colors='#ffffff')

        self.hpAxis = self.torqueAxis.twinx()

        self.torqueAxis.set_xlabel("Engine Speed (RPM)")

        self.torqueAxis.set_ylabel(
            "Torque (lb-ft)",
            color="#EA580C"
        )

        self.hpAxis.set_ylabel(
            "Horsepower (HP)",
            color="#16A34A"
        )

        self.torqueAxis.grid(
            visible=True,
            alpha=0.25
        )

        self.torqueLine, = self.torqueAxis.plot(
            [],
            [],
            color="#EA580C",
            linewidth=2,
            label="Torque"
        )

        self.hpLine, = self.hpAxis.plot(
            [],
            [],
            color="#16A34A",
            linewidth=2,
            label="Horsepower"
        )

    def updateGraph(self, rpm, torque, horsepower):

        self.torqueLine.set_data(rpm, torque)
        self.hpLine.set_data(rpm, horsepower)

        for axis in (self.torqueAxis, self.hpAxis):

            axis.relim()
            axis.autoscale_view()

        self.draw_idle()
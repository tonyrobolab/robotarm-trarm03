# --------------------------------------------------------------------------------
#   File        motor_control_view_calibration.py
#
#   Version     v0.1  2026.11.13  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
import json
import os

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSlider,
    QVBoxLayout,
    QWidget,
)


# --------------------------------------------------------------------------------
#   Class - MotorControlViewCalibration
# --------------------------------------------------------------------------------
class MotorControlViewCalibration(QWidget):
    def __init__(self, model):
        super().__init__()
        self.model = model

        self.tick_min_lineedits = []
        self.tick_max_lineedits = []
        self.tick_init_lineedits = []
        self.tick_set_pushbuttons = []
        self.tick_value_lineedits = []

        self.angle_min_lineedits = []
        self.angle_max_lineedits = []
        self.angle_init_lineedits = []
        # self.angle_set_pushbuttons = []
        self.angle_value_lineedits = []

        self.motor_sliders = []

    # ----------------------------------------
    # UI
    # ----------------------------------------
    def init_ui(self):
        self.setup_groupbox = self._init_ui_setup_groupbox()

        # Layout
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.setup_groupbox, 0, Qt.AlignTop)
        for index in range(self.model.get_motor_cnt()):
            groupbox = self._init_ui_motor_groupbox(index)
            layout.addWidget(groupbox)
        layout.addStretch()

        self._load_data()

        # Widget
        self.widget = QWidget()
        self.widget.setLayout(layout)

        # ScrollArea
        self.scrollarea = QScrollArea()
        self.scrollarea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollarea.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scrollarea.setWidgetResizable(True)
        self.scrollarea.setWidget(self.widget)

        return self.scrollarea

    def _init_ui_setup_groupbox(self):
        # Init, Save, Load
        self.init_pushbutton = QPushButton("Init")
        self.init_pushbutton.clicked.connect(self.on_init_pushbutton_clicked)
        self.save_pushbutton = QPushButton("Save")
        self.save_pushbutton.clicked.connect(self.on_save_pushbutton_clicked)
        self.load_pushbutton = QPushButton("Load")
        self.load_pushbutton.clicked.connect(self.on_load_pushbutton_clicked)

        # Layout
        layout = QGridLayout()
        layout.addWidget(self.init_pushbutton, 0, 0, 1, 1)
        layout.addWidget(self.save_pushbutton, 1, 0, 1, 1)
        layout.addWidget(self.load_pushbutton, 1, 1, 1, 1)

        # GroupBox
        groupbox = QGroupBox("Setup")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        groupbox.setFixedHeight(90)
        return groupbox

    def _init_ui_motor_groupbox(self, index):
        # Label
        min_label = QLabel("Min")
        max_label = QLabel("Max")
        init_label = QLabel("Init")
        value_label = QLabel("Value")
        min_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        max_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        init_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Tick
        tick_label = QLabel("Tick")
        tick_min_lineedit = QLineEdit("0")
        tick_max_lineedit = QLineEdit("0")
        tick_init_lineedit = QLineEdit("0")
        tick_set_pushbutton = QPushButton("Set")
        tick_set_pushbutton.setFixedWidth(60)
        tick_set_pushbutton.clicked.connect(
            lambda _, idx=index: self.on_tick_set_pushbutton_clicked(idx)
        )
        tick_up_pushbutton = QPushButton("▲")
        tick_up_pushbutton.setFixedWidth(60)
        tick_up_pushbutton.clicked.connect(
            lambda _, idx=index: self.on_tick_up_pushbutton_clicked(idx)
        )
        tick_down_pushbutton = QPushButton("▼")
        tick_down_pushbutton.setFixedWidth(60)
        tick_down_pushbutton.clicked.connect(
            lambda _, idx=index: self.on_tick_down_pushbutton_clicked(idx)
        )
        tick_value_lineedit = QLineEdit("0")

        self.tick_min_lineedits.append(tick_min_lineedit)
        self.tick_max_lineedits.append(tick_max_lineedit)
        self.tick_init_lineedits.append(tick_init_lineedit)
        self.tick_set_pushbuttons.append(tick_set_pushbutton)
        self.tick_value_lineedits.append(tick_value_lineedit)

        # Angle
        angle_label = QLabel("Angle")
        angle_min_lineedit = QLineEdit("0")
        angle_max_lineedit = QLineEdit("0")
        angle_init_lineedit = QLineEdit("0")
        angle_init_lineedit.setEnabled(False)
        angle_value_lineedit = QLineEdit("0")
        angle_value_lineedit.setEnabled(False)

        self.angle_min_lineedits.append(angle_min_lineedit)
        self.angle_max_lineedits.append(angle_max_lineedit)
        self.angle_init_lineedits.append(angle_init_lineedit)
        # self.angle_set_pushbuttons.append(angle_set_pushbutton)
        self.angle_value_lineedits.append(angle_value_lineedit)

        # Slider
        motor_slider = QSlider(Qt.Horizontal)
        motor_slider.valueChanged.connect(
            lambda value, idx=index: self.on_motor_slider_value_changed(idx, value)
        )
        self.motor_sliders.append(motor_slider)

        # Tick/Angle layout
        grid_layout = QGridLayout()
        grid_layout.addWidget(min_label, 0, 1, 1, 1)
        grid_layout.addWidget(max_label, 0, 2, 1, 1)
        grid_layout.addWidget(init_label, 0, 3, 1, 1)
        grid_layout.addWidget(value_label, 0, 7, 1, 1)

        grid_layout.addWidget(tick_label, 1, 0, 1, 1)
        grid_layout.addWidget(tick_min_lineedit, 1, 1, 1, 1)
        grid_layout.addWidget(tick_max_lineedit, 1, 2, 1, 1)
        grid_layout.addWidget(tick_init_lineedit, 1, 3, 1, 1)
        grid_layout.addWidget(tick_set_pushbutton, 1, 4, 1, 1)
        grid_layout.addWidget(tick_up_pushbutton, 1, 5, 1, 1)
        grid_layout.addWidget(tick_down_pushbutton, 1, 6, 1, 1)
        grid_layout.addWidget(tick_value_lineedit, 1, 7, 1, 1)

        grid_layout.addWidget(angle_label, 2, 0, 1, 1)
        grid_layout.addWidget(angle_min_lineedit, 2, 1, 1, 1)
        grid_layout.addWidget(angle_max_lineedit, 2, 2, 1, 1)
        grid_layout.addWidget(angle_init_lineedit, 2, 3, 1, 1)
        # grid_layout.addWidget(angle_set_pushbutton, 2, 4, 1, 1)
        if self.model.is_motor_inverse(index):
            label = QLabel("Inverse")
            label.setAlignment(Qt.AlignCenter)
            grid_layout.addWidget(label, 2, 4, 1, 1)
        grid_layout.addWidget(angle_value_lineedit, 2, 7, 1, 1)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(grid_layout)
        layout.addWidget(motor_slider)

        # GroupBox
        groupbox = QGroupBox(f"Motor {index + 1}")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        groupbox.setFixedHeight(130)
        return groupbox

    # ----------------------------------------
    # API
    # ----------------------------------------
    def update_ui(self):
        self.model.is_motor_slider_rotate = False
        for i in range(self.model.get_motor_cnt()):
            self.motor_sliders[i].setValue(self.model.get_motor_tick(i))
        self.model.is_motor_slider_rotate = True

    def _set_motor_slider_range(self, index, min, max):
        self.motor_sliders[index].blockSignals(True)
        self.motor_sliders[index].setRange(min, max)
        self.motor_sliders[index].blockSignals(False)

    def _set_motor_value(self, index, value):
        self.model.set_motor_tick(index, value)
        # Set LineEdit
        self.tick_value_lineedits[index].setText(str(int(value)))
        self.angle_value_lineedits[index].setText(
            f"{self.model.get_motor_angle(index):.2f}"
        )
        # Set Slider
        self.motor_sliders[index].blockSignals(True)
        self.motor_sliders[index].setValue(value)
        self.motor_sliders[index].blockSignals(False)

    def _rotate_motor(self, index):
        if self.model.is_motor_slider_rotate is True:
            self.model.rotate(index)

    def _load_data(self):
        if not os.path.exists("Calibration.json"):
            print("Calibration.json File Not Found")
            return
        try:
            with open("Calibration.json", "r", encoding="utf-8") as f:
                record = json.load(f)
            for i in range(len(record)):
                data = record[i]
                tick = data["tick"]
                angle = data["angle"]

                # Tick LineEdit
                tick_min = tick[0]
                tick_max = tick[1]
                tick_init = tick[2]
                tick_value = tick[2]
                self.tick_min_lineedits[i].setText(str(tick_min))
                self.tick_max_lineedits[i].setText(str(tick_max))
                self.tick_init_lineedits[i].setText(str(tick_init))
                self.tick_value_lineedits[i].setText(str(tick_value))
                self.model.set_motor_tick_min_max_init(i, tick_min, tick_max, tick_init)

                # Angle LineEdit
                angle_min = angle[0]
                angle_max = angle[1]
                angle_init = angle[2]
                angle_value = angle[2]
                self.angle_min_lineedits[i].setText(str(angle_min))
                self.angle_max_lineedits[i].setText(str(angle_max))
                self.angle_init_lineedits[i].setText(str(angle_init))
                self.angle_value_lineedits[i].setText(str(angle_value))
                self.model.set_motor_angle_min_max_init(
                    i, angle_min, angle_max, angle_init
                )

                # Slider
                self._set_motor_slider_range(
                    i,
                    self.model.get_motor_tick_min(i),
                    self.model.get_motor_tick_max(i),
                )
                self._set_motor_value(i, tick_value)

        except Exception as e:
            print(f"Calibration Load Error - {e}")

    # ----------------------------------------
    # Event
    # ----------------------------------------
    def on_init_pushbutton_clicked(self):
        print("Init")
        self.model.is_motor_slider_rotate = True
        for i in range(self.model.get_motor_cnt()):
            self._set_motor_value(i, self.model.get_motor_tick_init(i))
            self._rotate_motor(i)

    def on_save_pushbutton_clicked(self):
        print("Save")
        data = []
        for i in range(self.model.get_motor_cnt()):
            tick = [
                int(self.tick_min_lineedits[i].text()),
                int(self.tick_max_lineedits[i].text()),
                int(self.tick_init_lineedits[i].text()),
            ]
            angle = [
                round(float(self.angle_min_lineedits[i].text()), 2),
                round(float(self.angle_max_lineedits[i].text()), 2),
                round(float(self.angle_init_lineedits[i].text()), 2),
            ]
            data.append(
                {
                    "tick": tick,
                    "angle": angle,
                }
            )
        try:
            with open("Calibration.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Pose Save Error - {e}")

    def on_load_pushbutton_clicked(self):
        print("Load")
        self._load_data()

    def on_tick_set_pushbutton_clicked(self, index):
        print("Motor" + str(index + 1) + " Tick Set")
        # Tick
        tick_min = float(self.tick_min_lineedits[index].text())
        tick_max = float(self.tick_max_lineedits[index].text())
        tick_init = float(self.tick_init_lineedits[index].text())
        self.model.set_motor_tick_min_max_init(index, tick_min, tick_max, tick_init)

        # Angle
        angle_min = float(self.angle_min_lineedits[index].text())
        angle_max = float(self.angle_max_lineedits[index].text())
        self.model.set_motor_angle_min_max(index, angle_min, angle_max)

        angle = self.model.get_motor_converted_angle(index, tick_init)
        self.angle_init_lineedits[index].setText(f"{angle:.2f}")

        # Set slider
        self._set_motor_slider_range(index, tick_min, tick_max)

    def on_tick_up_pushbutton_clicked(self, index):
        print("Motor" + str(index + 1) + " Tick Up")
        value = float(self.tick_value_lineedits[index].text())
        value = value + 1
        self._set_motor_value(index, value)
        self._rotate_motor(index)

    def on_tick_down_pushbutton_clicked(self, index):
        print("Motor" + str(index + 1) + " Tick Down")
        value = float(self.tick_value_lineedits[index].text())
        value = value - 1
        self._set_motor_value(index, value)
        self._rotate_motor(index)

    def on_motor_slider_value_changed(self, index, value):
        print("Motor" + str(index + 1) + " Slider Value = " + str(value))
        self._set_motor_value(index, value)
        self._rotate_motor(index)

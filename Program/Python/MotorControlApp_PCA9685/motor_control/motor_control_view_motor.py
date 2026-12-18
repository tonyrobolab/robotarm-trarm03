# --------------------------------------------------------------------------------
#   File        motor_control_view_motor.py
#
#   Version     v0.1  2026.11.12  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QRadioButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from .motor_control_model import TickAngleType


# --------------------------------------------------------------------------------
#   Class - MotorControlView
# --------------------------------------------------------------------------------
class MotorControlViewMotor(QWidget):
    def __init__(self, model):
        super().__init__()
        self.model = model

        self.motor_labels = []
        self.motor_lineedits = []
        self.motor_up_buttons = []
        self.motor_down_buttons = []
        self.motor_ok_buttons = []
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
        # self.model.motor_sliders = self.motor_sliders

        # Widget
        self.widget = QWidget()
        self.widget.setLayout(layout)
        return self.widget

    def _init_ui_setup_groupbox(self):
        # Init
        self.init_pushbutton = QPushButton("Init")
        self.init_pushbutton.setFixedWidth(200)
        self.init_pushbutton.clicked.connect(self.on_init_clicked)
        init_layout = QHBoxLayout()
        init_layout.addWidget(self.init_pushbutton, 0, Qt.AlignLeft)

        # Tick, Angle
        self.tick_radiobutton = QRadioButton("Tick")
        self.angle_radiobutton = QRadioButton("Angle")
        self.tick_radiobutton.setChecked(True)
        self.tick_angle_buttongroup = QButtonGroup()
        self.tick_angle_buttongroup.addButton(self.tick_radiobutton, TickAngleType.TICK)
        self.tick_angle_buttongroup.addButton(
            self.angle_radiobutton, TickAngleType.ANGLE
        )
        self.tick_angle_buttongroup.buttonClicked.connect(
            self.on_tick_angle_radiobutton_clicked
        )
        tick_angle_layout = QHBoxLayout()
        tick_angle_layout.addWidget(self.tick_radiobutton)
        tick_angle_layout.addWidget(self.angle_radiobutton)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(init_layout)
        layout.addLayout(tick_angle_layout)

        # GroupBox
        groupbox = QGroupBox("Setup")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        groupbox.setFixedHeight(90)
        return groupbox

    def _init_ui_motor_groupbox(self, index):
        # Eidt, Button
        motor_label = QLabel("Tick")
        motor_label.setFixedWidth(50)
        motor_lineedit = QLineEdit()
        motor_lineedit.setText(str(self.model.get_motor_value_init(index)))
        motor_up_button = QPushButton("▲")
        motor_down_button = QPushButton("▼")
        motor_ok_button = QPushButton("OK")
        edit_button_layout = QHBoxLayout()
        edit_button_layout.addWidget(motor_label)
        edit_button_layout.addWidget(motor_lineedit)
        edit_button_layout.addWidget(motor_up_button)
        edit_button_layout.addWidget(motor_down_button)
        edit_button_layout.addWidget(motor_ok_button)
        motor_up_button.clicked.connect(
            lambda _, idx=index: self.on_motor_up_button_clicked(idx)
        )
        motor_down_button.clicked.connect(
            lambda _, idx=index: self.on_motor_down_button_clicked(idx)
        )
        motor_ok_button.clicked.connect(
            lambda _, idx=index: self.on_motor_ok_button_clicked(idx)
        )

        # Slider
        motor_slider = QSlider(Qt.Horizontal)
        motor_slider.setRange(
            self.model.get_motor_value_min(index), self.model.get_motor_value_max(index)
        )
        motor_slider.setValue(self.model.get_motor_value_init(index))
        slider_hlayout = QHBoxLayout()
        slider_hlayout.addWidget(motor_slider)
        motor_slider.valueChanged.connect(
            lambda value, idx=index: self.on_motor_slider_value_changed(idx, value)
        )

        self.motor_labels.append(motor_label)
        self.motor_lineedits.append(motor_lineedit)
        self.motor_up_buttons.append(motor_up_button)
        self.motor_down_buttons.append(motor_down_button)
        self.motor_ok_buttons.append(motor_ok_button)
        self.motor_sliders.append(motor_slider)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(edit_button_layout)
        layout.addLayout(slider_hlayout)

        # GroupBox
        groupbox = QGroupBox(f"Motor {index + 1}")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        groupbox.setFixedHeight(90)
        return groupbox

    # ----------------------------------------
    # API
    # ----------------------------------------
    def update_ui(self):
        if self.model.is_motor_tick is True:
            label = "Tick"
        else:
            label = "Angle"

        for i in range(self.model.get_motor_cnt()):
            self.motor_labels[i].setText(label)
            self._set_motor_slider_range(
                i, self.model.get_motor_value_min(i), self.model.get_motor_value_max(i)
            )
            self._set_motor_value(i, self.model.get_motor_value(i))

    def _set_motor_slider_range(self, index, min, max):
        self.motor_sliders[index].blockSignals(True)
        self.motor_sliders[index].setRange(min, max)
        self.motor_sliders[index].blockSignals(False)

    def _set_motor_value(self, index, value):
        self.model.set_motor_value(index, value)
        # Set LineEdit
        if self.model.is_motor_tick is True:
            self.motor_lineedits[index].setText(str(int(value)))
        else:
            self.motor_lineedits[index].setText(f"{value:.2f}")
        # Set Slider
        self.motor_sliders[index].blockSignals(True)
        self.motor_sliders[index].setValue(value)
        self.motor_sliders[index].blockSignals(False)

    def _rotate_motor(self, index):
        if self.model.is_motor_slider_rotate is True:
            self.model.rotate(index)

    # ----------------------------------------
    # Event
    # ----------------------------------------
    def on_init_clicked(self):
        print("Init")
        for i in range(self.model.get_motor_cnt()):
            self._set_motor_value(i, self.model.get_motor_value_init(i))
            self._rotate_motor(i)

    def on_tick_angle_radiobutton_clicked(self, button):
        if self.tick_angle_buttongroup.id(button) == TickAngleType.TICK:
            self.model.is_motor_tick = True
        else:
            self.model.is_motor_tick = False
        self.update_ui()

    def on_motor_up_button_clicked(self, index):
        print("Motor" + str(index + 1) + " Up")
        value = self.model.get_motor_value(index)
        value = value + 1
        self._set_motor_value(index, value)
        self._rotate_motor(index)

    def on_motor_down_button_clicked(self, index):
        print("Motor" + str(index + 1) + " Down")
        value = self.model.get_motor_value(index)
        value = value - 1
        self._set_motor_value(index, value)
        self._rotate_motor(index)

    def on_motor_ok_button_clicked(self, index):
        print("Motor" + str(index + 1) + " OK")
        value = float(self.motor_lineedits[index].text())
        self._set_motor_value(index, value)
        self._rotate_motor(index)

    def on_motor_slider_value_changed(self, index, value):
        print("Motor" + str(index + 1) + " Slider Value = " + str(value))
        self._set_motor_value(index, value)
        self._rotate_motor(index)

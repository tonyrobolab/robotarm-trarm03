# --------------------------------------------------------------------------------
#   File        motor_control_view.py
#
#   Version     v0.1  2026.04.27  Tony Kwon
#                   Initial revision
#               v0.2  2026.11.10  Tony Kwon
#                   Change Pose/Action
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from .motor_control_view_calibration import MotorControlViewCalibration
from .motor_control_view_motor import MotorControlViewMotor
from .motor_control_view_pose_action import MotorControlViewPoseAction
from .motor_control_view_setup import MotorControlViewSetup


# --------------------------------------------------------------------------------
#   Class - MotorControlView
# --------------------------------------------------------------------------------
class MotorControlView(QWidget):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.motor_cnt = model.get_motor_cnt()

        self.view_setup = MotorControlViewSetup(model)
        self.view_calibration = MotorControlViewCalibration(model)
        self.view_motor = MotorControlViewMotor(model)
        self.view_pose_action = MotorControlViewPoseAction(model)

        self.init_ui()

    # ----------------------------------------
    # UI
    # ----------------------------------------
    def init_ui(self):
        # Set tabs
        self.tabs = QTabWidget()
        self.tabs.addTab(self.view_setup.init_ui(), "Setup")
        self.tabs.addTab(self.view_calibration.init_ui(), "Calibration")
        self.tabs.addTab(self.view_motor.init_ui(), "Motor")
        self.tabs.addTab(self.view_pose_action.init_ui(), "Pose/Action")
        self.tabs.currentChanged.connect(self.on_tab_changed)

        # Root layout
        root_layout = QVBoxLayout()
        root_layout.addWidget(self.tabs)
        self.setLayout(root_layout)

    # ----------------------------------------
    # Event
    # ----------------------------------------
    def on_tab_changed(self, index):
        if index == 1:  # Calibration
            self.view_calibration.update_ui()
        elif index == 2:  # Motor
            self.view_motor.update_ui()
        elif index == 3:  # Pose/Action
            self.view_pose_action.update_ui()

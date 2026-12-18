# --------------------------------------------------------------------------------
#   File        motor_control_app_pca9685.py
#
#   Version     v0.1  2026.03.05  Tony Kwon
#                   Initial revision
#               v0.2  2026.11.05  Tony Kwon
#                   Add Pose, Action page
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
import sys

from PySide6.QtWidgets import (
    QApplication,
)

from motor_control.motor_control import MotorControl

# --------------------------------------------------------------------------------
#   Run
# --------------------------------------------------------------------------------
if __name__ == "__main__":
    # Set configuration data
    motor_cnt = 6
    motor_index = [0, 1, 2, 3, 4, 5]
    motor_ticks = [
        # Min, Max, Init
        [200, 400, 300],
        [200, 400, 300],
        [200, 400, 300],
        [200, 400, 300],
        [200, 400, 300],
        [200, 400, 300],
    ]
    motor_angles = [
        # Min, Max, Init
        [0, 180, 90],
        [0, 180, 90],
        [0, 180, 90],
        [0, 180, 90],
        [0, 180, 90],
        [0, 180, 90],
    ]
    motor_inverse = [False, False, True, False, False, False]
    # Init application
    app = QApplication(sys.argv)
    control = MotorControl(
        motor_cnt, motor_index, motor_ticks, motor_angles, motor_inverse
    )
    control.show()
    sys.exit(app.exec())

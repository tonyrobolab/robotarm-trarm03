# --------------------------------------------------------------------------------
#   File        motor_control_view_pose_action.py
#
#   Version     v0.1  2026.11.10  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
import ast
import json
import os
import time

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .interp import Interp


# --------------------------------------------------------------------------------
#   Class - MotorControlView
# --------------------------------------------------------------------------------
class MotorControlViewPoseAction(QWidget):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.pose_count = 1
        self.is_motor_tick = False

    # ----------------------------------------
    # UI
    # ----------------------------------------
    def init_ui(self):
        # GroupBox
        self.pose_groupbox = self._init_ui_pose_groupbox()
        self.action_groupbox = self._init_ui_action_groupbox()

        # Layout
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.pose_groupbox, 0, Qt.AlignTop)
        layout.addWidget(self.action_groupbox, 0, Qt.AlignTop)
        layout.addStretch()

        # Widget
        self.widget = QWidget()
        self.widget.setLayout(layout)
        return self.widget

    def _init_ui_pose_groupbox(self):
        # Pose Name
        self.pose_name_label = QLabel("Name")
        self.pose_name_line_edit = QLineEdit()
        self.pose_name_line_edit.setText(f"Pose{self.pose_count}")
        self.pose_name_add_button = QPushButton("Add")
        self.pose_name_add_button.clicked.connect(self.on_pose_add_clicked)
        pose_name_layout = QHBoxLayout()
        pose_name_layout.addWidget(self.pose_name_label)
        pose_name_layout.addWidget(self.pose_name_line_edit)
        pose_name_layout.addWidget(self.pose_name_add_button)

        # Table
        self.pose_table_widget = QTableWidget()
        self.pose_table_widget.setColumnCount(2)
        self.pose_table_widget.setHorizontalHeaderLabels(["Name", "Data"])
        self.pose_table_widget.horizontalHeader().setStretchLastSection(True)
        self.pose_table_widget.setColumnWidth(0, 100)

        # Add to Action
        self.pose_do_button = QPushButton("Do")
        self.pose_do_button.clicked.connect(self.on_pose_do_clicked)
        self.pose_add_to_action_button = QPushButton("Add to Action")
        self.pose_add_to_action_button.clicked.connect(
            self.on_pose_add_to_action_clicked
        )
        pose_do_add_to_action_layout = QHBoxLayout()
        pose_do_add_to_action_layout.addWidget(self.pose_do_button)
        pose_do_add_to_action_layout.addWidget(self.pose_add_to_action_button)

        # Save, Load, Clear
        self.pose_save_button = QPushButton("Save")
        self.pose_save_button.clicked.connect(self.on_pose_save_clicked)
        self.pose_load_button = QPushButton("Load")
        self.pose_load_button.clicked.connect(self.on_pose_load_clicked)
        self.pose_clear_button = QPushButton("Clear")
        self.pose_clear_button.clicked.connect(self.on_pose_clear_clicked)
        pose_save_load_clear_layout = QHBoxLayout()
        pose_save_load_clear_layout.addWidget(self.pose_save_button)
        pose_save_load_clear_layout.addWidget(self.pose_load_button)
        pose_save_load_clear_layout.addWidget(self.pose_clear_button)

        layout = QVBoxLayout()
        layout.addLayout(pose_name_layout)
        layout.addWidget(self.pose_table_widget)
        layout.addLayout(pose_do_add_to_action_layout)
        layout.addLayout(pose_save_load_clear_layout)

        # GroupBox
        groupbox = QGroupBox("Pose")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    def _init_ui_action_groupbox(self):
        self.interp = Interp()

        # Step, Interval
        action_step_interval_layout = QHBoxLayout()
        action_step_label = QLabel("Step")
        self.action_step_lineedit = QLineEdit()
        self.action_step_lineedit.setText("1")
        action_interval_label = QLabel("Interval [sec]")
        self.action_interval_line_edit = QLineEdit()
        self.action_interval_line_edit.setText("0.02")
        action_step_interval_layout.addWidget(action_step_label)
        action_step_interval_layout.addWidget(self.action_step_lineedit)
        action_step_interval_layout.addWidget(action_interval_label)
        action_step_interval_layout.addWidget(self.action_interval_line_edit)

        # Action Table
        self.action_table_widget = QTableWidget()
        self.action_table_widget.setColumnCount(2)
        self.action_table_widget.setHorizontalHeaderLabels(["Name", "Data"])
        self.action_table_widget.setColumnWidth(0, 100)
        self.action_table_widget.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.Stretch
        )

        # Run, Stop
        action_run_stop_layout = QHBoxLayout()
        self.action_run_button = QPushButton("Run")
        self.action_run_button.clicked.connect(self.on_action_run_clicked)
        self.action_stop_button = QPushButton("Stop")
        self.action_stop_button.clicked.connect(self.on_action_stop_clicked)
        action_run_stop_layout.addWidget(self.action_run_button)
        action_run_stop_layout.addWidget(self.action_stop_button)

        # Up, Down, Remove
        action_up_down_remove_layout = QHBoxLayout()
        self.action_up_button = QPushButton("▲")
        self.action_up_button.clicked.connect(self.on_action_up_clicked)
        self.action_down_button = QPushButton("▼")
        self.action_down_button.clicked.connect(self.on_action_down_clicked)
        self.action_remove_button = QPushButton("Remove")
        self.action_remove_button.clicked.connect(self.on_action_remove_clicked)
        action_up_down_remove_layout.addWidget(self.action_up_button)
        action_up_down_remove_layout.addWidget(self.action_down_button)
        action_up_down_remove_layout.addWidget(self.action_remove_button)

        # Save, Load, Clear
        action_pose_save_load_clear_layout = QHBoxLayout()
        self.action_save_button = QPushButton("Save")
        self.action_save_button.clicked.connect(self.on_action_save_clicked)
        self.action_load_button = QPushButton("Load")
        self.action_load_button.clicked.connect(self.on_action_load_clicked)
        self.action_clear_button = QPushButton("Clear")
        self.action_clear_button.clicked.connect(self.on_action_clear_clicked)
        action_pose_save_load_clear_layout.addWidget(self.action_save_button)
        action_pose_save_load_clear_layout.addWidget(self.action_load_button)
        action_pose_save_load_clear_layout.addWidget(self.action_clear_button)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(action_step_interval_layout)
        layout.addWidget(self.action_table_widget)
        layout.addLayout(action_run_stop_layout)
        layout.addLayout(action_up_down_remove_layout)
        layout.addLayout(action_pose_save_load_clear_layout)

        # GroupBox
        groupbox = QGroupBox("Action")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    # ----------------------------------------
    # 'Pose' API
    # ----------------------------------------
    def update_ui(self):
        self.convert_pose_values()
        self.convert_action_values()
        self.set_action_step()

        if self.is_motor_tick is False and self.model.is_motor_tick is True:
            self.is_motor_tick = True
        elif self.is_motor_tick is True and self.model.is_motor_tick is False:
            self.is_motor_tick = False

    def convert_pose_values(self):
        # Convert angle to tick
        if self.is_motor_tick is False and self.model.is_motor_tick is True:
            for row in range(self.pose_table_widget.rowCount()):
                data = ast.literal_eval(self.pose_table_widget.item(row, 1).text())
                data_new = []
                for i in range(len(data)):
                    tick = self.model.get_motor_converted_tick(i, float(data[i]))
                    data_new.append(int(tick))
                self.pose_table_widget.setItem(row, 1, QTableWidgetItem(str(data_new)))

        # Convert tick to angle
        elif self.is_motor_tick is True and self.model.is_motor_tick is False:
            for row in range(self.pose_table_widget.rowCount()):
                data = ast.literal_eval(self.pose_table_widget.item(row, 1).text())
                data_new = []
                for i in range(len(data)):
                    angle = self.model.get_motor_converted_angle(i, float(data[i]))
                    data_new.append(float(f"{angle:.2f}"))
                self.pose_table_widget.setItem(row, 1, QTableWidgetItem(str(data_new)))

    # ----------------------------------------
    # 'Pose' Event
    # ----------------------------------------
    def on_pose_add_clicked(self):
        print("Pose Add")
        pose_name = self.pose_name_line_edit.text().strip()
        if pose_name:
            # value = [slider.value() for slider in self.model.motor_sliders]

            values = [round(x, 2) for x in self.model.get_motor_values()]
            pose_data = str(values)

            row = self.pose_table_widget.rowCount()
            self.pose_table_widget.insertRow(row)
            self.pose_table_widget.setItem(row, 0, QTableWidgetItem(pose_name))
            self.pose_table_widget.setItem(row, 1, QTableWidgetItem(pose_data))

            self.pose_count += 1
            self.pose_name_line_edit.setText(f"Pose{self.pose_count}")

    """
    def on_pose_do_clicked(self):
        print("Pose Do")
        selected_items = self.pose_table_widget.selectedItems()
        if not selected_items:
            print("Pose Do - No item selected")
            return
        row = selected_items[0].row()
        data = json.loads(self.pose_table_widget.item(row, 1).text())

        self.model.is_motor_slider_rotate = False
        self.model.set_motor_values(data)
        self.model.rotate_all()
        self.model.is_motor_slider_rotate = True
    """

    def on_pose_do_clicked(self):
        print("Pose Do")
        selected_items = self.pose_table_widget.selectedItems()
        if not selected_items:
            print("Pose Do - No item selected")
            return
        row = selected_items[0].row()
        data = json.loads(self.pose_table_widget.item(row, 1).text())

        step = 1
        interval = 0.03

        # Set motor data
        pose_list = []
        pose_list.append(self.model.get_motor_values())
        pose_list.append(json.loads(self.pose_table_widget.item(row, 1).text()))
        data_list = self.interp.get_interp_lists(pose_list, step)

        self.model.is_motor_slider_rotate = False
        for i in range(len(data_list)):
            data = data_list[i]
            self.model.set_motor_values(data)
            self.model.rotate_all()
            time.sleep(interval)
        self.model.is_motor_slider_rotate = True

    def on_pose_add_to_action_clicked(self):
        print("Pose Add to Action")
        selected_items = list(
            set(item.row() for item in self.pose_table_widget.selectedItems())
        )
        if not selected_items:
            print("Pose Add to Action - No item selected")
            return

        for row in selected_items:
            name = self.pose_table_widget.item(row, 0)
            data = self.pose_table_widget.item(row, 1)
            if name and data:
                row_position = self.action_table_widget.rowCount()
                self.action_table_widget.insertRow(row_position)
                self.action_table_widget.setItem(
                    row_position, 0, QTableWidgetItem(name.text())
                )
                self.action_table_widget.setItem(
                    row_position, 1, QTableWidgetItem(data.text())
                )

    def on_pose_save_clicked(self):
        print("Pose Save")
        poses = []
        poses.append({"is_tick": self.model.is_motor_tick})
        for row in range(self.pose_table_widget.rowCount()):
            name = self.pose_table_widget.item(row, 0)
            data = self.pose_table_widget.item(row, 1)
            if name and data:
                poses.append({"name": name.text(), "data": data.text()})
        try:
            with open("Pose.json", "w", encoding="utf-8") as f:
                json.dump(poses, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Pose Save Error - {e}")

    def on_pose_load_clicked(self):
        print("Pose Load")
        if not os.path.exists("Pose.json"):
            print("Pose.json File Not Found")
            return

        try:
            with open("Pose.json", "r", encoding="utf-8") as f:
                poses = json.load(f)
            if len(poses) < 2:
                print("Pose.json File Error")
                return
            self.pose_table_widget.setRowCount(0)
            self.pose_count = 1

            if self.model.is_motor_tick is True and poses[0]["is_tick"] is False:
                for pose in poses[1:]:
                    row = self.pose_table_widget.rowCount()
                    self.pose_table_widget.insertRow(row)
                    self.pose_table_widget.setItem(
                        row, 0, QTableWidgetItem(pose["name"])
                    )
                    data = ast.literal_eval(pose["data"])
                    data_new = []
                    for i in range(len(data)):
                        data_new.append(self.model.convert_angle_to_tick(i, data[i]))
                    self.pose_table_widget.setItem(
                        row, 1, QTableWidgetItem(str(data_new))
                    )
                    self.pose_count = self.pose_count + 1
                self.pose_name_line_edit.setText(f"Pose{self.pose_count}")

            elif self.model.is_motor_tick is False and poses[0]["is_tick"] is True:
                for pose in poses[1:]:
                    row = self.pose_table_widget.rowCount()
                    self.pose_table_widget.insertRow(row)
                    self.pose_table_widget.setItem(
                        row, 0, QTableWidgetItem(pose["name"])
                    )
                    data = ast.literal_eval(pose["data"])
                    data_new = []
                    for i in range(len(data)):
                        data_new.append(self.model.convert_tick_to_angle(i, data[i]))
                    self.pose_table_widget.setItem(
                        row, 1, QTableWidgetItem(str(data_new))
                    )
                    self.pose_count = self.pose_count + 1
                self.pose_name_line_edit.setText(f"Pose{self.pose_count}")

            else:
                for pose in poses[1:]:
                    row = self.pose_table_widget.rowCount()
                    self.pose_table_widget.insertRow(row)
                    self.pose_table_widget.setItem(
                        row, 0, QTableWidgetItem(pose["name"])
                    )
                    self.pose_table_widget.setItem(
                        row, 1, QTableWidgetItem(pose["data"])
                    )
                    self.pose_count = self.pose_count + 1
                self.pose_name_line_edit.setText(f"Pose{self.pose_count}")

        except Exception as e:
            print(f"Pose Load Error - {e}")

    def on_pose_clear_clicked(self):
        print("Pose Clear")
        self.pose_table_widget.setRowCount(0)
        self.pose_count = 1
        self.pose_name_line_edit.setText(f"Pose{self.pose_count}")

    # ----------------------------------------
    # 'Action' API
    # ----------------------------------------
    def convert_action_values(self):
        # Convert angle to tick
        if self.is_motor_tick is False and self.model.is_motor_tick is True:
            for row in range(self.action_table_widget.rowCount()):
                data = ast.literal_eval(self.action_table_widget.item(row, 1).text())
                data_new = []
                for i in range(len(data)):
                    tick = self.model.get_motor_converted_tick(i, float(data[i]))
                    data_new.append(int(tick))
                self.action_table_widget.setItem(
                    row, 1, QTableWidgetItem(str(data_new))
                )

        # Convert tick to angle
        elif self.is_motor_tick is True and self.model.is_motor_tick is False:
            for row in range(self.action_table_widget.rowCount()):
                data = ast.literal_eval(self.action_table_widget.item(row, 1).text())
                data_new = []
                for i in range(len(data)):
                    angle = self.model.get_motor_converted_angle(i, float(data[i]))
                    data_new.append(float(f"{angle:.2f}"))
                self.action_table_widget.setItem(
                    row, 1, QTableWidgetItem(str(data_new))
                )

    def set_action_step(self):
        pass
        """
        if self.model.is_motor_tick is True:
            self.action_step_lineedit.setText("5")
        else:
            self.action_step_lineedit.setText("1")
        """

    # ----------------------------------------
    # 'Action' Event
    # ----------------------------------------
    def on_action_run_clicked(self):
        print("Action Run")
        if self.action_table_widget.rowCount() < 2:
            print("Action Run - At least 2 Pose need")
            return

        step = float(self.action_step_lineedit.text())
        interval = float(self.action_interval_line_edit.text())

        # Set motor data
        pose_list = []
        for row in range(self.action_table_widget.rowCount()):
            data = ast.literal_eval(self.action_table_widget.item(row, 1).text())
            pose_list.append(data)
        data_list = self.interp.get_interp_lists(pose_list, step)

        self.model.is_motor_slider_rotate = False
        for i in range(len(data_list)):
            data = data_list[i]
            self.model.set_motor_values(data)
            self.model.rotate_all()
            time.sleep(interval)
        self.model.is_motor_slider_rotate = True

    def on_action_stop_clicked(self):
        print("Action Stop")

    def on_action_up_clicked(self):
        print("Action Up")
        selected_rows = sorted(
            {item.row() for item in self.action_table_widget.selectedItems()},
            reverse=True,
        )
        if not selected_rows:
            print("Action Up - No item selected")
            return

        for row in selected_rows:
            if row > 0:
                current_row_data = [
                    self.action_table_widget.item(row, col).text()
                    for col in range(self.action_table_widget.columnCount())
                ]
                self.action_table_widget.insertRow(row - 1)
                for col, data in enumerate(current_row_data):
                    self.action_table_widget.setItem(
                        row - 1, col, QTableWidgetItem(data)
                    )
                self.action_table_widget.removeRow(row + 1)
                self.action_table_widget.selectRow(row - 1)

    def on_action_down_clicked(self):
        print("Action Down")
        selected_rows = sorted(
            {item.row() for item in self.action_table_widget.selectedItems()},
            reverse=True,
        )
        if not selected_rows:
            print("Action Down - No item selected")
            return

        for row in selected_rows:
            if row < self.action_table_widget.rowCount() - 1:
                current_row_data = [
                    self.action_table_widget.item(row, col).text()
                    for col in range(self.action_table_widget.columnCount())
                ]
                self.action_table_widget.insertRow(row + 2)
                for col, data in enumerate(current_row_data):
                    self.action_table_widget.setItem(
                        row + 2, col, QTableWidgetItem(data)
                    )
                self.action_table_widget.removeRow(row)
                self.action_table_widget.selectRow(row + 1)

    def on_action_remove_clicked(self):
        print("Action Remove")
        selected_rows = sorted(
            {item.row() for item in self.action_table_widget.selectedItems()},
            reverse=True,
        )
        if not selected_rows:
            print("Action Remove - No item selected")
            return

        for row in selected_rows:
            self.action_table_widget.removeRow(row)

    def on_action_save_clicked(self):
        print("Action Save")
        actions = []
        actions.append({"is_tick": self.model.is_motor_tick})
        for row in range(self.action_table_widget.rowCount()):
            name = self.action_table_widget.item(row, 0)
            data = self.action_table_widget.item(row, 1)
            if name and data:
                actions.append(
                    {
                        "name": name.text(),
                        "data": data.text(),
                    }
                )

        try:
            with open("Action.json", "w", encoding="utf-8") as f:
                json.dump(actions, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Action Save Error - {e}")

    def on_action_load_clicked(self):
        print("Action Load")
        if not os.path.exists("Action.json"):
            print("Action.json file not found")
            return

        try:
            with open("Action.json", "r", encoding="utf-8") as f:
                actions = json.load(f)
            if len(actions) < 2:
                print("Action.json File Error")
                return
            self.action_table_widget.setRowCount(0)

            if self.model.is_motor_tick is True and actions[0]["is_tick"] is False:
                for action in actions[1:]:
                    row = self.action_table_widget.rowCount()
                    self.action_table_widget.insertRow(row)
                    self.action_table_widget.setItem(
                        row, 0, QTableWidgetItem(action["name"])
                    )
                    data = ast.literal_eval(action["data"])
                    data_new = []
                    for i in range(len(data)):
                        data_new.append(self.model.convert_angle_to_tick(i, data[i]))
                    self.action_table_widget.setItem(
                        row, 1, QTableWidgetItem(str(data_new))
                    )

            elif self.model.is_motor_tick is False and actions[0]["is_tick"] is True:
                for action in actions[1:]:
                    row = self.action_table_widget.rowCount()
                    self.action_table_widget.insertRow(row)
                    self.action_table_widget.setItem(
                        row, 0, QTableWidgetItem(action["name"])
                    )
                    data = ast.literal_eval(action["data"])
                    data_new = []
                    for i in range(len(data)):
                        data_new.append(self.model.convert_tick_to_angle(i, data[i]))
                    self.action_table_widget.setItem(
                        row, 1, QTableWidgetItem(str(data_new))
                    )
            else:
                for action in actions[1:]:
                    row = self.action_table_widget.rowCount()
                    self.action_table_widget.insertRow(row)
                    self.action_table_widget.setItem(
                        row, 0, QTableWidgetItem(action["name"])
                    )
                    self.action_table_widget.setItem(
                        row, 1, QTableWidgetItem(action["data"])
                    )

        except Exception as e:
            print(f"Action Load Error - {e}")

    def on_action_clear_clicked(self):
        print("Action Clear")
        self.action_table_widget.setRowCount(0)

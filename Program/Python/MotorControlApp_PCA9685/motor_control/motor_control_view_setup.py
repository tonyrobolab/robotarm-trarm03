# --------------------------------------------------------------------------------
#   File        motor_control_view_setup.py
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
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QRadioButton,
    QVBoxLayout,
    QWidget,
)

from .motor_control_model import CommType


# --------------------------------------------------------------------------------
#   Class - MotorControlView
# --------------------------------------------------------------------------------
class MotorControlViewSetup(QWidget):
    def __init__(self, model):
        super().__init__()
        self.model = model

    # ----------------------------------------
    # UI
    # ----------------------------------------
    def init_ui(self):
        # GroupBox
        self.comm_groupbox = self._init_ui_comm_groupbox()
        self.serial_groupbox = self._init_ui_serial_groupbox()
        self.wifi_groupbox = self._init_ui_wifi_groupbox()
        self.ble_groupbox = self._init_ui_ble_groupbox()
        self.set_comm_type(CommType.SERIAL)

        # Layout
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.comm_groupbox, 0, Qt.AlignTop)
        layout.addWidget(self.serial_groupbox, 0, Qt.AlignTop)
        layout.addWidget(self.wifi_groupbox, 0, Qt.AlignTop)
        layout.addWidget(self.ble_groupbox, 0, Qt.AlignTop)
        layout.addStretch()

        # Widget
        self.widget = QWidget()
        self.widget.setLayout(layout)
        return self.widget

    def _init_ui_comm_groupbox(self):
        # RadioButton
        self.comm_serial_radiobutton = QRadioButton("Serial")
        self.comm_wifi_radiobutton = QRadioButton("WiFi")
        self.comm_ble_radiobutton = QRadioButton("Bluetooth LE")
        self.comm_serial_radiobutton.setChecked(True)

        # ButtonGroup
        self.comm_button_group = QButtonGroup()
        self.comm_button_group.addButton(self.comm_serial_radiobutton, CommType.SERIAL)
        self.comm_button_group.addButton(self.comm_wifi_radiobutton, CommType.WIFI)
        self.comm_button_group.addButton(self.comm_ble_radiobutton, CommType.BLE)
        self.comm_button_group.buttonClicked.connect(self.on_comm_type_clicked)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.comm_serial_radiobutton)
        layout.addWidget(self.comm_wifi_radiobutton)
        layout.addWidget(self.comm_ble_radiobutton)

        # GroupBox
        groupbox = QGroupBox("Comm Type")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    def _init_ui_serial_groupbox(self):
        # Port
        self.serial_port_label = QLabel("Port")
        self.serial_port_combo = QComboBox()
        self.serial_port_combo.addItems(["COM" + str(i) for i in range(1, 10)])
        self.serial_port_combo.setCurrentText("COM4")
        serial_port_layout = QHBoxLayout()
        serial_port_layout.addWidget(self.serial_port_label)
        serial_port_layout.addWidget(self.serial_port_combo)

        # Connect, Disconnect
        self.serial_connect_button = QPushButton("Connect")
        self.serial_connect_button.clicked.connect(self.on_connect_clicked)
        self.serial_disconnect_button = QPushButton("Disconnect")
        self.serial_disconnect_button.clicked.connect(self.on_disconnect_clicked)
        serial_connect_disconnect_layout = QHBoxLayout()
        serial_connect_disconnect_layout.addWidget(self.serial_connect_button)
        serial_connect_disconnect_layout.addWidget(self.serial_disconnect_button)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(serial_port_layout)
        layout.addLayout(serial_connect_disconnect_layout)

        # GroupBox
        groupbox = QGroupBox("Serial Setup")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    def _init_ui_wifi_groupbox(self):
        # IP, Port
        self.wifi_ip_label = QLabel("IP")
        self.wifi_ip_edit = QLineEdit()
        self.wifi_ip_edit.setText("192.168.200.100")
        self.wifi_port_label = QLabel("Port")
        self.wifi_port_edit = QLineEdit()
        self.wifi_port_edit.setText("20000")
        wifi_ip_port_layout = QHBoxLayout()
        wifi_ip_port_layout.addWidget(self.wifi_ip_label)
        wifi_ip_port_layout.addWidget(self.wifi_ip_edit)
        wifi_ip_port_layout.addWidget(self.wifi_port_label)
        wifi_ip_port_layout.addWidget(self.wifi_port_edit)

        # Connect, Disconnect
        self.wifi_connect_button = QPushButton("Connect")
        self.wifi_connect_button.clicked.connect(self.on_connect_clicked)
        self.wifi_disconnect_button = QPushButton("Disconnect")
        self.wifi_disconnect_button.clicked.connect(self.on_disconnect_clicked)
        wifi_connect_disconnect_layout = QHBoxLayout()
        wifi_connect_disconnect_layout.addWidget(self.wifi_connect_button)
        wifi_connect_disconnect_layout.addWidget(self.wifi_disconnect_button)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(wifi_ip_port_layout)
        layout.addLayout(wifi_connect_disconnect_layout)

        # GroupBox
        groupbox = QGroupBox("WiFi Setup")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    def _init_ui_ble_groupbox(self):
        # Target name
        self.ble_target_name_label = QLabel("Target Name")
        self.ble_target_name_edit = QLineEdit()
        self.ble_target_name_edit.setText("ESP32-C3-SuperMini")
        ble_target_name_layout = QHBoxLayout()
        ble_target_name_layout.addWidget(self.ble_target_name_label)
        ble_target_name_layout.addWidget(self.ble_target_name_edit)

        # Characteristic UUID
        self.ble_char_uuid_label = QLabel("Char UUID   ")
        self.ble_char_uuid_edit = QLineEdit()
        self.ble_char_uuid_edit.setText("beb5483e-36e1-4688-b7f5-ea07361b26a8")
        ble_char_uuid_layout = QHBoxLayout()
        ble_char_uuid_layout.addWidget(self.ble_char_uuid_label)
        ble_char_uuid_layout.addWidget(self.ble_char_uuid_edit)

        # Connect, Disconnect
        self.ble_connect_button = QPushButton("Connect")
        self.ble_connect_button.clicked.connect(self.on_connect_clicked)
        self.ble_disconnect_button = QPushButton("Disconnect")
        self.ble_disconnect_button.clicked.connect(self.on_disconnect_clicked)
        ble_connect_disconnect_layout = QHBoxLayout()
        ble_connect_disconnect_layout.addWidget(self.ble_connect_button)
        ble_connect_disconnect_layout.addWidget(self.ble_disconnect_button)

        # Layout
        layout = QVBoxLayout()
        layout.addLayout(ble_target_name_layout)
        layout.addLayout(ble_char_uuid_layout)
        layout.addLayout(ble_connect_disconnect_layout)

        # GroupBox
        groupbox = QGroupBox("BLE Setup")
        groupbox.setLayout(layout)
        groupbox.setFixedWidth(self.model.GROUPBOX_WIDTH)
        return groupbox

    # ----------------------------------------
    # API
    # ----------------------------------------
    def set_comm_type(self, comm_type):
        self.comm_type = comm_type
        self.model.set_comm_type(comm_type)
        if comm_type == CommType.SERIAL:
            self.serial_groupbox.setEnabled(True)
            self.wifi_groupbox.setEnabled(False)
            self.ble_groupbox.setEnabled(False)
        elif comm_type == CommType.WIFI:
            self.serial_groupbox.setEnabled(False)
            self.wifi_groupbox.setEnabled(True)
            self.ble_groupbox.setEnabled(False)
        elif comm_type == CommType.BLE:
            self.serial_groupbox.setEnabled(False)
            self.wifi_groupbox.setEnabled(False)
            self.ble_groupbox.setEnabled(True)

    # ----------------------------------------
    # Event
    # ----------------------------------------
    def on_comm_type_clicked(self, button):
        self.set_comm_type(self.comm_button_group.id(button))

    def on_connect_clicked(self):
        params = []
        if self.comm_type == CommType.SERIAL:
            port = self.serial_port_combo.currentText()
            baud = 115200
            params.append(port)
            params.append(baud)
        elif self.comm_type == CommType.WIFI:
            ip = self.wifi_ip_edit.text().strip()
            port = int(self.setup_wifi_port_edit.text())
            params.append(ip)
            params.append(port)
        elif self.comm_type == CommType.BLE:
            target_name = self.ble_target_name_edit.text().strip()
            char_uuid = self.ble_char_uuid_edit.text().strip()
            params.append(target_name)
            params.append(char_uuid)
        ret = self.model.connect(params)
        if ret is True:
            print("Connect OK")
        else:
            print("Connect NG")

    def on_disconnect_clicked(self):
        ret = self.model.disconnect()
        if ret is True:
            print("Disconnect OK")
        else:
            print("Disconnect NG")

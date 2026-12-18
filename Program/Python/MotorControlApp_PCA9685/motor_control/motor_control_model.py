# --------------------------------------------------------------------------------
#   File        motor_control_model.py
#
#   Version     v0.1  2026.11.10  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
from enum import IntEnum

import numpy as np

from .ble_comm import BleComm
from .serial_comm import SerialComm
from .wifi_comm import WifiComm


# --------------------------------------------------------------------------------
#   Class - Motor
# --------------------------------------------------------------------------------
class Motor:
    def __init__(self, index, ticks, angles, is_inverse):
        self.index = index

        self.tick_min = ticks[0]
        self.tick_max = ticks[1]
        self.tick_init = ticks[2]
        self.tick = self.tick_init
        self.tick_min_max = np.array([self.tick_min, self.tick_max])

        self.angle_min = angles[0]
        self.angle_max = angles[1]
        self.angle_init = angles[2]
        self.angle = self.angle_init
        self.angle_min_max = np.array([self.angle_min, self.angle_max])

        self.is_inverse = is_inverse

    # Tick
    def set_tick_min_max(self, min, max):
        self.tick_min = min
        self.tick_max = max
        self.tick_min_max = np.array([self.tick_min, self.tick_max])

    def set_tick_init(self, init):
        self.tick_init = init
        self.angle_init = float(np.interp(init, self.tick_min_max, self.angle_min_max))

    def set_tick(self, tick):
        self.tick = min(max(tick, self.tick_min), self.tick_max)
        if self.is_inverse:
            tick = self.tick_max + self.tick_min - self.tick
        self.angle = float(np.interp(tick, self.tick_min_max, self.angle_min_max))

    def get_tick_min(self):
        return self.tick_min

    def get_tick_max(self):
        return self.tick_max

    def get_tick_init(self):
        return self.tick_init

    def get_tick(self):
        return self.tick

    # Angle
    def set_angle_min_max(self, min, max):
        self.angle_min = min
        self.angle_max = max
        self.angle_min_max = np.array([self.angle_min, self.angle_max])

    def set_angle_init(self, init):
        self.angle_init = init
        self.tick_init = float(np.interp(init, self.angle_min_max, self.tick_min_max))

    def set_angle(self, angle):
        self.angle = min(max(angle, self.angle_min), self.angle_max)
        if self.is_inverse:
            angle = self.angle_max + self.angle_min - self.angle
        self.tick = float(np.interp(angle, self.angle_min_max, self.tick_min_max))

    def get_angle_min(self):
        return self.angle_min

    def get_angle_max(self):
        return self.angle_max

    def get_angle_init(self):
        return self.angle_init

    def get_angle(self):
        return self.angle

    # Value
    def set_value_init(self):
        self.tick = self.tick_init
        self.angle = self.angle_init

    # Convert
    def get_converted_tick(self, angle):
        angle = min(max(angle, self.angle_min), self.angle_max)
        tick = np.interp(angle, self.angle_min_max, self.tick_min_max)
        return tick

    def get_converted_angle(self, tick):
        tick = min(max(tick, self.tick_min), self.tick_max)
        angle = np.interp(tick, self.tick_min_max, self.angle_min_max)
        return angle


# --------------------------------------------------------------------------------
#   Class - MotorControlModel
# --------------------------------------------------------------------------------
class CommType(IntEnum):
    SERIAL = 1
    WIFI = 2
    BLE = 3


class TickAngleType(IntEnum):
    TICK = 1
    ANGLE = 2


class MotorControlModel:
    def __init__(self):

        # UI
        self.GROUPBOX_WIDTH = 500

        # Comm
        self.comm_type = None
        self.comm = None
        self.comm_serial = SerialComm()
        self.comm_wifi = WifiComm()
        # self.comm_ble = BleComm()
        self.connected = False

        # Motor
        self.motors = []
        # self.motor_sliders = []
        self.is_motor_tick = True
        self.is_motor_slider_rotate = True

    # ----------------------------------------
    # Comm
    # ----------------------------------------
    def set_comm_type(self, comm_type):
        self.comm_type = comm_type
        if comm_type == CommType.SERIAL:
            self.comm = self.comm_serial
        elif comm_type == CommType.WIFI:
            self.comm = self.comm_wifi
        elif comm_type == CommType.BLE:
            self.comm = self.comm_ble

    def get_comm_type(self):
        return self.comm_type

    def connect(self, params):
        if self.comm is None:
            return False
        ret = self.comm.connect(params)
        if ret is True:
            self.connected = True
            return True
        else:
            self.connected = False
            return False

    def disconnect(self):
        if self.comm is None:
            return False
        ret = self.comm.disconnect()
        if ret is True:
            self.connected = False
            return True
        else:
            return False

    def is_connected(self):
        return self.connected

    # ----------------------------------------
    # Motor control
    # ----------------------------------------
    def add_motor(self, motor):
        self.motors.append(motor)

    def get_motor_cnt(self):
        return len(self.motors)

    # Tick
    def set_motor_tick_min_max(self, index, min, max):
        self.motors[index].set_tick_min_max(min, max)

    def set_motor_tick_min_max_init(self, index, min, max, init):
        self.motors[index].set_tick_min_max(min, max)
        self.motors[index].set_tick_init(init)

    def set_motor_tick(self, index, tick):
        self.motors[index].set_tick(tick)

    def get_motor_tick_min(self, index):
        return self.motors[index].get_tick_min()

    def get_motor_tick_max(self, index):
        return self.motors[index].get_tick_max()

    def get_motor_tick_init(self, index):
        return self.motors[index].get_tick_init()

    def get_motor_tick(self, index):
        return self.motors[index].get_tick()

    # Angle
    def set_motor_angle_min_max(self, index, min, max):
        self.motors[index].set_angle_min_max(min, max)

    def set_motor_angle_min_max_init(self, index, min, max, init):
        self.motors[index].set_angle_min_max(min, max)
        self.motors[index].set_angle_init(init)

    def get_motor_angle(self, index):
        return self.motors[index].get_angle()

    # Value
    def set_motor_value(self, index, value):
        if self.is_motor_tick:
            self.motors[index].set_tick(value)
        else:
            self.motors[index].set_angle(value)

    def set_motor_values(self, values):
        if self.is_motor_tick:
            for index in range(len(values)):
                self.motors[index].set_tick(values[index])
        else:
            for index in range(len(values)):
                self.motors[index].set_angle(values[index])

    def set_motor_values_init(self):
        for index in range(len(self.motors)):
            self.motors[index].set_value_init()

    def get_motor_value_min(self, index):
        if self.is_motor_tick:
            value = self.motors[index].get_tick_min()
        else:
            value = self.motors[index].get_angle_min()
        return value

    def get_motor_value_max(self, index):
        if self.is_motor_tick:
            value = self.motors[index].get_tick_max()
        else:
            value = self.motors[index].get_angle_max()
        return value

    def get_motor_value_init(self, index):
        if self.is_motor_tick:
            return self.motors[index].get_tick_init()
        else:
            return self.motors[index].get_angle_init()

    def get_motor_value(self, index):
        if self.is_motor_tick:
            value = self.motors[index].get_tick()
        else:
            value = self.motors[index].get_angle()
        return value

    def get_motor_values(self):
        if self.is_motor_tick:
            return [self.motors[index].get_tick() for index in range(len(self.motors))]
        else:
            return [self.motors[index].get_angle() for index in range(len(self.motors))]

    def is_motor_inverse(self, index):
        return self.motors[index].is_inverse

    # Convert
    def get_motor_converted_angle(self, index, tick):
        return self.motors[index].get_converted_angle(tick)

    def get_motor_converted_tick(self, index, angle):
        return self.motors[index].get_converted_tick(angle)

    # Rotate
    def rotate(self, index):
        # Set comm data
        data = [0xFF, 0xFF, 0x01]
        data.append(0xFF & index)
        data.append(0xFF & (int(self.motors[index].tick) >> 8))
        data.append(0xFF & int(self.motors[index].tick))

        # print(data)
        print(str(data) + " " + str(index) + ":" + str(int(self.motors[index].tick)))

        # TX comm data
        if self.connected:
            self.comm.write(data)

    def rotate_all(self):
        # Set comm data
        data = [0xFF, 0xFF, len(self.motors)]
        ticks = []
        for motor in self.motors:
            data.append(0xFF & motor.index)
            data.append(0xFF & (int(motor.tick) >> 8))
            data.append(0xFF & int(motor.tick))
            ticks.append(int(motor.tick))

        print(str(data) + " " + str(ticks))

        # TX comm data
        if self.connected:
            self.comm.write(data)

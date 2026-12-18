# --------------------------------------------------------------------------------
#   File        wifi_comm.py
#
#   Version     1.0.0  2026.01.02  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
# Import
# --------------------------------------------------------------------------------
import socket


# --------------------------------------------------------------------------------
# Class - WifiComm
# --------------------------------------------------------------------------------
class WifiComm:
    def __init__(self):
        self.ip = None
        self.port = None
        self.comm = None
        self.connected = False

    def connect(self, params):
        try:
            self.ip = params[0]
            self.port = params[1]
            self.comm = socket.socket()
            self.comm.connect((self.ip, self.port))
            self.connected = True
            return True
        except:
            return False

    def disconnect(self):
        try:
            self.comm.close()
            self.connected = False
            return True
        except:
            return False

    def write(self, data):
        if self.connected:
            self.comm.send(bytearray(data))

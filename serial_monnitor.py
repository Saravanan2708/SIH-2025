import time
import datetime
import os
import sys

BRIDGE_FILE = "bridge.txt"
LAST_VALUE = ""

def clear_terminal():

    os.system('cls' if os.name == 'nt' else 'clear')

def boot_messages():
    print("COM7 opened")
    print("9600 baud")
    print("ESP32 Eddy Current Module Booting...")
    print("Initializing sensors...")
    print("System Ready.\n")


boot_messages()

while True:
    if os.path.exists(BRIDGE_FILE):
        with open(BRIDGE_FILE, "r") as f:
            value = f.read().strip()

        if value != LAST_VALUE and value != "":
            
            if value == "RESET":
                clear_terminal()
                print("--- System Reset ---\n")
                boot_messages()
                LAST_VALUE = value
                continue


            now = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
            for line in value.split("\n"):
                print(f"{now} -> {line}")
                time.sleep(0.05)

            LAST_VALUE = value

    time.sleep(0.1)

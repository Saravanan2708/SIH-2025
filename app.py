from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading")

BRIDGE_FILE = "bridge.txt"

RANGES = {
    "gold":    {"voltage": (0.09, 0.12), "current": (9, 12)},
    "gold22":  {"voltage": (0.08, 0.11), "current": (8, 11)},
    "gold18":  {"voltage": (0.07, 0.09), "current": (7, 9)},
    "silver":  {"voltage": (0.10, 0.13), "current": (10, 13)},
    "copper":  {"voltage": (0.09, 0.11), "current": (9, 11)},
    "brass":   {"voltage": (0.06, 0.08), "current": (8, 10)},
}

def rand(min_val, max_val, decimals=3):
    return round(random.uniform(min_val, max_val), decimals)

def generate_packet(material_key):
    if material_key not in RANGES:
        v = rand(0.02, 0.04, 3)
        c = rand(2, 4, 1)
    else:
        rng = RANGES[material_key]
        v = rand(rng["voltage"][0], rng["voltage"][1], 3)
        c = rand(rng["current"][0], rng["current"][1], 1)

    packet = (
        f"Material: {material_key}\n"
        f"Voltage: {v} V\n"
        f"Current: {c} mA\n"
    )
    return packet, v, c

@app.route("/")
def user_page():
    return render_template("user.html")

@app.route("/admin")
def admin_page():
    return render_template("admin.html")

@socketio.on("send_message")
def handle_message(data):
    material = data["message"]

    if material == "reset":
        with open(BRIDGE_FILE, "w") as f:
            f.write("RESET")
        emit("update_ui", {"message": "reset"}, broadcast=True)
        return

        if material == "unknown_sample":
        with open(BRIDGE_FILE, "w") as f:
            f.write("UNKNOWN")   # write something simple

        emit("update_ui", {"message": "unknown_sample"}, broadcast=True)
        return

    packet, v, c = generate_packet(material)

    with open(BRIDGE_FILE, "w") as f:
        f.write(packet)

    emit(
        "update_ui",
        {"message": material, "voltage": v, "current": c},
        broadcast=True  # sends to ALL connected clients
    )

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5003, debug=True, use_reloader=False)

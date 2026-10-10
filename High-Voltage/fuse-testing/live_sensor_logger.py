import csv
import time
from datetime import datetime
from pathlib import Path
from collections import deque

import serial
from serial.tools import list_ports
import matplotlib.pyplot as plt


# ======================================================
# SETTINGS
# ======================================================

BAUD = 115200

# Only this many points are shown during LIVE recording.
# The CSV and final graph still contain ALL points.
DISPLAY_POINTS = 300


# ======================================================
# PATHS
# ======================================================

BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

csv_filename = (
    LOG_DIR /
    f"sensor_log_{timestamp}.csv"
)

plot_filename = (
    LOG_DIR /
    f"sensor_log_{timestamp}.png"
)


# ======================================================
# FIND TEENSY AUTOMATICALLY
# ======================================================

def find_teensy():
    ports = list(list_ports.comports())

    # PJRC USB vendor ID
    for port in ports:
        if port.vid == 0x16C0:
            return port.device

    # Fallback: look for Teensy/PJRC in device information
    for port in ports:
        text = " ".join([
            port.description or "",
            port.manufacturer or "",
            port.product or ""
        ]).lower()

        if "teensy" in text or "pjrc" in text:
            return port.device

    print("\nCould not automatically find Teensy.")
    print("Available serial ports:\n")

    for port in ports:
        print(
            f"{port.device}   "
            f"{port.description}"
        )

    raise RuntimeError(
        "Teensy serial port not found"
    )


# ======================================================
# CONNECT TO TEENSY
# ======================================================

PORT = find_teensy()

print()
print(f"Teensy found: {PORT}")
print(f"Saving CSV to: {csv_filename}")
print(f"Final plot will save to: {plot_filename}")
print()
print("Press Ctrl+C to stop recording.")
print()


ser = serial.Serial(
    PORT,
    BAUD,
    timeout=1
)

# Give USB serial a moment to settle
time.sleep(2)

ser.reset_input_buffer()


# ======================================================
# DATA STORAGE
# ======================================================

# Full run
all_times = []
all_currents = []
all_temperatures = []

# Scrolling live display
live_times = deque(maxlen=DISPLAY_POINTS)
live_currents = deque(maxlen=DISPLAY_POINTS)
live_temperatures = deque(maxlen=DISPLAY_POINTS)

# First Teensy timestamp seen during this recording
start_time = None


# ======================================================
# CREATE LIVE PLOTS
# ======================================================

plt.ion()

fig, (ax_current, ax_temp) = plt.subplots(
    2,
    1,
    sharex=True,
    figsize=(10, 7)
)

fig.canvas.manager.set_window_title(
    "FSAE Sensor Monitor"
)


# Current graph

current_line, = ax_current.plot(
    [],
    []
)

ax_current.set_ylabel("Current (A)")
ax_current.set_title("Current vs Time")
ax_current.grid(True)


# Temperature graph

temp_line, = ax_temp.plot(
    [],
    []
)

ax_temp.set_xlabel("Time (s)")
ax_temp.set_ylabel("Temperature (°C)")
ax_temp.set_title("Temperature vs Time")
ax_temp.grid(True)


fig.tight_layout()


# ======================================================
# RECORD DATA
# ======================================================

try:

    with open(
        csv_filename,
        "w",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "time_s",
            "current_A",
            "temp_C"
        ])


        while True:

            raw_line = ser.readline()

            line = raw_line.decode(
                "utf-8",
                errors="ignore"
            ).strip()


            if not line:
                continue


            # Ignore Teensy CSV header
            if line.startswith("time_s"):
                continue


            try:

                parts = line.split(",")

                if len(parts) != 3:
                    continue

                teensy_time = float(parts[0])
                current = float(parts[1])
                temp = float(parts[2])

            except ValueError:

                print(
                    "Ignored:",
                    line
                )

                continue


            # ==========================================
            # RESET TIME TO ZERO FOR EACH RECORDING
            # ==========================================

            if start_time is None:
                start_time = teensy_time

            t = teensy_time - start_time


            # ==========================================
            # SAVE FULL DATA
            # ==========================================

            all_times.append(t)
            all_currents.append(current)
            all_temperatures.append(temp)


            writer.writerow([
                f"{t:.3f}",
                f"{current:.3f}",
                f"{temp:.2f}"
            ])

            # Immediately flush data to disk
            f.flush()


            # ==========================================
            # LIVE DISPLAY DATA
            # ==========================================

            live_times.append(t)
            live_currents.append(current)
            live_temperatures.append(temp)


            # ==========================================
            # TERMINAL OUTPUT
            # ==========================================

            print(
                f"{t:8.2f} s   "
                f"{current:8.3f} A   "
                f"{temp:6.2f} C"
            )


            # ==========================================
            # UPDATE CURRENT GRAPH
            # ==========================================

            current_line.set_data(
                list(live_times),
                list(live_currents)
            )

            ax_current.relim()
            ax_current.autoscale_view()


            # ==========================================
            # UPDATE TEMPERATURE GRAPH
            # ==========================================

            temp_line.set_data(
                list(live_times),
                list(live_temperatures)
            )

            ax_temp.relim()
            ax_temp.autoscale_view()


            # ==========================================
            # REDRAW WINDOW
            # ==========================================

            fig.canvas.draw_idle()
            fig.canvas.flush_events()

            plt.pause(0.01)


except KeyboardInterrupt:

    print()
    print("Stopping recording...")


finally:

    if ser.is_open:
        ser.close()


# ======================================================
# SHOW ENTIRE RECORDED RUN
# ======================================================

if len(all_times) > 0:

    current_line.set_data(
        all_times,
        all_currents
    )

    temp_line.set_data(
        all_times,
        all_temperatures
    )


    ax_current.relim()
    ax_current.autoscale_view()

    ax_temp.relim()
    ax_temp.autoscale_view()


    ax_current.set_title(
        "Current vs Time - Recorded Run"
    )

    ax_temp.set_title(
        "Temperature vs Time - Recorded Run"
    )


    fig.tight_layout()

    fig.canvas.draw_idle()


    # ==================================================
    # SAVE FINAL GRAPH IMAGE
    # ==================================================

    fig.savefig(
        plot_filename,
        dpi=200,
        bbox_inches="tight"
    )


# ======================================================
# FINISHED
# ======================================================

print()
print("Recording finished.")
print()
print(f"CSV saved:")
print(csv_filename)
print()
print(f"Plot saved:")
print(plot_filename)
print()
print(
    "The completed graph will stay open."
)
print(
    "Close the graph window when you are done viewing it."
)
print()


# Turn off live/interative mode
plt.ioff()


# Keep completed graph open
try:
    plt.show()

except KeyboardInterrupt:
    plt.close("all")
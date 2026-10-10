# Fuse Testing Sensor Logger

## Command Cheat Sheet

### macOS / Linux

For first-time setup, see [Python Environment](#python-environment) below.

Run after first-time setup:

```bash
source .venv/bin/activate
python live_sensor_logger.py
```

Leave the virtual environment:

```bash
deactivate
```

### Windows PowerShell

For first-time setup, see [Python Environment](#python-environment) below.

Run after first-time setup:

```powershell
.\.venv\Scripts\Activate.ps1
python live_sensor_logger.py
```

Leave the virtual environment:

```powershell
deactivate
```

### Windows Command Prompt

Activate:

```cmd
.venv\Scripts\activate.bat
```

Run:

```cmd
python live_sensor_logger.py
```

### Stop a Recording

Press:

```text
Ctrl+C
```

once.

The CSV and final plot are saved automatically.

### Git

Check repository status:

```bash
git status
```

Save changes:

```bash
git add .
git commit -m "describe change"
```

View commit history:

```bash
git log --oneline
```

---

## Overview

This project records current and temperature measurements for the FSAE electronics bench using a Teensy 4.0.

The system currently measures:

- current from a LEM HO 100-S current sensor through an ADS1115 external ADC
- temperature from a 100 kΩ B3950 NTC thermistor using the Teensy 4.0 internal ADC

The Teensy sends measurements to a computer over USB serial.

`live_sensor_logger.py`:

- automatically finds the connected Teensy
- displays Current vs Time live
- displays Temperature vs Time live
- saves every accepted measurement to CSV
- resets each recording to start at approximately 0 seconds
- saves a PNG of the full recorded run
- leaves the completed graphs open after recording stops

---

## Project Structure

```text
High-Voltage/
└── fuse-testing/
    ├── README.md
    ├── legacy-notes.md
    ├── requirements.txt
    ├── live_sensor_logger.py
    ├── teensy_current_temp_monitor/
    │   └── teensy_current_temp_monitor.ino
    └── logs/                         # generated locally, ignored by Git
```

A local `.venv/` is also created inside `fuse-testing/` and is ignored by Git.

---

## Hardware

Current setup:

- Teensy 4.0
- LEM HO 100-S current sensor
- ADS1115 external ADC
- 100 kΩ B3950 NTC thermistor
- 100 kΩ fixed resistor for the thermistor divider
- resistors for the current sensor voltage divider
- USB connection to the host computer

---

## Thermistor Wiring

The thermistor is read directly by the Teensy.

It does not need the ADS1115.

```text
Teensy 3.3V
    |
  100 kΩ
 fixed resistor
    |
    +---------- Teensy pin 16 / A2
    |
100 kΩ B3950
 thermistor
    |
   GND
```

Teensy pin 16 and `A2` refer to the same pin.

The firmware uses:

```cpp
const int THERM_PIN = 16;
```

Thermistor parameters:

```text
Nominal resistance: 100 kΩ
Nominal temperature: 25 °C
Beta: 3950
```

Because this is an NTC thermistor:

```text
temperature increases
        ↓
resistance decreases
```

---

## Current Sensor Wiring

The LEM current sensor is measured through the ADS1115 external ADC.

```text
LEM HO 100-S
      |
      v
   ADS1115
      |
     I2C
      |
      v
 Teensy 4.0
```

Sensor signals:

```text
LEM Uout --> voltage divider --> ADS1115 A0
LEM Uref ---------------------> ADS1115 A1
```

Uout voltage divider:

```text
LEM Uout
   |
  10 kΩ
   |
   +---------- ADS1115 A0
   |
  10 kΩ
   |
  GND
```

The firmware compensates for the 1/2 voltage divider.

ADS1115 connections:

```text
ADS1115 VDD  --> Teensy 3.3V
ADS1115 GND  --> Teensy GND
ADS1115 SDA  --> Teensy pin 18 / SDA
ADS1115 SCL  --> Teensy pin 19 / SCL
ADS1115 ADDR --> GND
```

All grounds must share a common reference.

---

## Teensy Firmware

Firmware location:

```text
teensy_current_temp_monitor/
└── teensy_current_temp_monitor.ino
```

The sketch has two output modes.

### Python Logger Mode

Set:

```cpp
#define HUMAN_READABLE 0
```

Example output:

```text
time_s,current_A,temp_C
123.412,1.083,23.42
124.277,1.079,23.44
125.141,1.091,23.46
```

Use this mode with:

```bash
python live_sensor_logger.py
```

### Arduino Serial Monitor Mode

Set:

```cpp
#define HUMAN_READABLE 1
```

Example output:

```text
Time: 125.14 s   Uout: 2.5116 V   Uref: 2.5030 V   Current: 1.075 A   Temp: 23.46 C
```

This mode is useful for checking sensor values and debugging wiring.

Upload the firmware again after changing `HUMAN_READABLE`.

---

## Python Environment

This project uses Python `venv` rather than Conda.

The logger only needs a small dependency set, so a normal virtual environment keeps the project lightweight and portable.

### macOS / Linux

Create the environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the logger:

```bash
python live_sensor_logger.py
```

### Windows PowerShell

Create the environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the logger:

```powershell
python live_sensor_logger.py
```

### Windows Command Prompt

Activate with:

```cmd
.venv\Scripts\activate.bat
```

Then run:

```cmd
python live_sensor_logger.py
```

Do not copy `.venv` between computers.

Recreate it from `requirements.txt` on each machine.

---

## Dependencies

`requirements.txt` currently contains:

```text
pyserial
matplotlib
```

If dependencies change, the environment can be recorded with:

```bash
python -m pip freeze > requirements.txt
```

---

## Running a Test

### 1. Select Python output mode

In the Teensy firmware:

```cpp
#define HUMAN_READABLE 0
```

### 2. Upload the firmware

Upload `teensy_current_temp_monitor.ino` to the Teensy.

### 3. Close Arduino Serial Monitor

Arduino Serial Monitor and the Python logger should not use the Teensy serial connection at the same time.

### 4. Activate the Python environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Start recording

```bash
python live_sensor_logger.py
```

The program should automatically locate the Teensy.

Possible examples:

macOS:

```text
Teensy found: /dev/cu.usbmodem197582601
```

Linux:

```text
Teensy found: /dev/ttyACM0
```

Windows:

```text
Teensy found: COM4
```

### 6. Record the test

The terminal displays measurements while two graphs update live.

Example:

```text
    0.00 s      1.083 A    23.42 C
    0.87 s      1.079 A    23.44 C
    1.73 s      1.091 A    23.46 C
```

### 7. Stop recording

Press:

```text
Ctrl+C
```

once.

The logger will:

1. stop reading serial data
2. close the serial connection
3. finish the CSV
4. show the complete recorded run
5. save the completed graphs as a PNG
6. leave the final graph window open for inspection

Close the graph window when finished.

---

## Recorded Data

Each run creates a timestamped CSV.

Example:

```text
logs/sensor_log_2026-10-10_15-03-05.csv
```

Format:

```csv
time_s,current_A,temp_C
0.000,1.083,23.42
0.866,1.079,23.44
1.731,1.091,23.46
```

The Teensy itself may already have been running for several minutes.

The Python logger subtracts the timestamp of the first received sample so each recorded test begins at approximately:

```text
0.00 s
```

---

## Saved Plots

Each test also creates a PNG with the same timestamp.

Example:

```text
logs/sensor_log_2026-10-10_15-03-05.png
```

The plot contains:

- Current vs Time
- Temperature vs Time

The two graphs share the same time axis so electrical behavior can be compared with thermal response.

Current and temperature use separate graphs because they have different units and scales.

---

## Live Plot Behavior

During recording, the live plots only keep the most recent points on screen.

The current default is:

```python
DISPLAY_POINTS = 300
```

This only affects the live display.

The CSV still stores every accepted measurement.

When recording stops, the final plot displays the entire run.

---

## Serial Port Detection

The Python logger automatically searches connected serial devices for the Teensy / PJRC USB device.

This avoids hard-coding ports such as:

```text
macOS:
    /dev/cu.usbmodem...

Linux:
    /dev/ttyACM0

Windows:
    COM4
```

This allows the same logger to work across macOS, Linux, and Windows with minimal changes.

---

## Serial Monitor

For Python logging:

```text
close Arduino Serial Monitor
run live_sensor_logger.py
```

For manual debugging:

```text
stop the Python logger
open Arduino Serial Monitor
```

The Teensy uses native USB serial.

The firmware keeps:

```cpp
Serial.begin(115200);
```

but Teensy native USB serial does not depend on the baud-rate selector in the same way as a traditional UART serial connection.

---

## Current Calculation

The firmware currently uses:

```cpp
const float LEM_SENSITIVITY = 0.008;
const float UOUT_DIVIDER = 2.0;
```

Current is calculated from the difference between reconstructed `Uout` and `Uref`.

Conceptually:

```text
current = (Uout - Uref) / sensitivity
```

The voltage-divider correction reconstructs the original `Uout` before the current calculation.

Current measurements are only meaningful when the current sensor and its wiring are connected correctly.

---

## Troubleshooting

If a sensor value looks unreasonable, check the physical setup before changing the code.

Start with:

1. Make sure the sensor is actually connected.
2. Check power and ground connections.
3. Make sure all required grounds are common.
4. Check that wires are connected to the expected Teensy or ADS1115 pins.
5. Check the breadboard rows and jumper placement.
6. Check that the resistor values match the intended circuit.
7. Check for loose jumper wires.
8. Check that the correct firmware was uploaded.
9. Use `HUMAN_READABLE 1` to inspect raw sensor values.

For current measurement, check:

```text
LEM Uout
LEM Uref
ADS1115 A0
ADS1115 A1
common ground
Uout voltage divider
```

If the current sensor is disconnected, the current reading should be ignored because the ADC input may be floating.

For temperature measurement, check:

```text
3.3V
100 kΩ fixed resistor
pin 16 / A2
thermistor
GND
```

A working NTC thermistor should show:

```text
warming sensor:
temperature ↑
resistance ↓
ADC voltage ↓
ADC reading ↓
```

---

## Git

This project is maintained inside the NYU Formula SAE Electronics `Directory` repository under:

```text
High-Voltage/fuse-testing/
```

Normal generated files such as `.venv/`, `logs/`, Python cache files, and compiled Python files are ignored by the repository.

Useful commands:

```bash
git status
git add .
git commit -m "describe change"
git pull --rebase origin main
git push origin main
```

Do not create another `.git` repository inside `fuse-testing/`.

---

## Portability

The project can be used on another computer by cloning or copying the Electronics `Directory` repository and recreating the Python environment.

### macOS / Linux

From `High-Voltage/fuse-testing/`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python live_sensor_logger.py
```

### Windows PowerShell

From `High-Voltage/fuse-testing/`:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python live_sensor_logger.py
```

Do not move `.venv` itself between computers.

Recreate the environment from `requirements.txt`.

The repository keeps the firmware, logger, dependency list, wiring information, and operating instructions together so another team computer can reproduce the setup.
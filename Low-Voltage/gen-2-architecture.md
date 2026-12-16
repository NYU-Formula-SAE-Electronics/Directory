# Gen 2 System Architecture

<img src="LV_Architecture_Diagram.png" alt="LV Architecture Diagram" width="700" />

Four LV boards: **Proteus** (VCU + DAQ), **Dash**, **Steering**, **Comms**.

## Shared architecture

Every LV board reuses the same core blocks (see Proteus / Dash / Steering / Comms schematics):

| Block | Typical parts |
|-------|----------------|
| MCU | STM32G474RET6, 8 MHz crystal, BOOT0 / NRST |
| Debug | Tag-Connect TC2030 SWD (pads only) |
| Power in | Vehicle 12 V + USB-C (`HYCW403`), input protection (`SMBJ18CA`, etc.) |
| Rails | Buck → 5 V → `TLV76733` LDO → 3V3; rail LEDs + test points |
| Power path | eFuse (`TPS26600`) and/or power mux so USB or vehicle can supply the board |
| USB | `USBLC6-2SC6` ESD on D+/D− |
| CAN | `TJA1051` + `ESDCAN01-2BLY`; termination as needed |
| Storage | microSD (`TF-01A`) where logging is needed |
| Connectors | Amphenol ATM series on the harness edge |

Design rules, Git workflow, and library setup live in the [PCB Course](https://nyu-formula-sae-electronics.github.io/PCB-Course/). New LCSC parts go into [fsae-kicad-lib](https://github.com/NYU-Formula-SAE-Electronics/fsae-kicad-lib) via `./import.sh Cxxxxxx`.

## Boards

### Proteus — VCU + DAQ
[Proteus-PCB](https://github.com/NYU-Formula-SAE-Electronics/Proteus-PCB)

- Driver inputs: accel / brake pedals, brake pressure, brake valve driver, RTDS
- Chassis sensing: wheel speeds, tire temps, suspension travel, steering angle; BMI088 IMU
- CAN 1 to motor controller, CAN 2 to the vehicle backbone

### Dash
[Dash-PCB](https://github.com/NYU-Formula-SAE-Electronics/Dash-PCB)

- NHD-7.0 display, nav buttons, IMD / AMS LEDs, RTD button
- CAN 2 to vehicle bus, CAN 3 + 12 V out to steering

### Steering
[Steering-PCB](https://github.com/NYU-Formula-SAE-Electronics/Steering-PCB)

- Nav buttons, regen / power knobs, LED arrays, ambient light sensor
- Single CAN (CAN 3) back to Dash; enclosure CAD notes in [Dash-n-Steering](Dash-n-Steering/README.md)

### Comms (telemetry)
[Comms-PCB](https://github.com/NYU-Formula-SAE-Electronics/Comms-PCB)

- GPS (NEO-M9N), LoRa (RAK3172), LTE (EG912U) + antennas (never TX without load)
- On CAN 2 before accumulator nodes

## CAN map

| Bus | Nodes |
|-----|--------|
| CAN 1 | Proteus (VCU) ↔ Cascadia motor controller |
| CAN 2 | Proteus (VCU) ↔ Proteus (DAQ) ↔ Dash ↔ Comms ↔ BMS ↔ IMD ↔ Pre-Charge |
| CAN 3 | Dash ↔ Steering |

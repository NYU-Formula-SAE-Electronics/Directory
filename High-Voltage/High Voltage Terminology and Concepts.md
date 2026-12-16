# High Voltage Terminology

Quick primer for new members.

**Accumulator** — Energy store: 6 modules × 84 Samsung 25R 18650 cells each, plus team module electronics.

**Tractive system (TS)** — HV outside the pack after the main contactors (inverter, motor, HV cabling).

**AMS / BMS** — Accumulator / battery management: monitors cell voltage, temp, and current; opens contactors on fault. Pack BMS is **Orion BMS 2**.

**BMB (Battery Module Board) / BabyBMS** — Team PCBs on the modules (voltage taps, thermistor mux, isolated CAN) that feed the Orion. Thermistors sit on [Thermistor-FPC](https://github.com/NYU-Formula-SAE-Electronics/Thermistor-FPC) flexes bonded to busbars.

**AIR (Accumulator Isolation Relay)** — Contactors that connect/disconnect the pack from the tractive system.

**Precharge** — Limits inrush when AIRs close into the inverter DC link. Our board also handles TSSI, lamp check, and shutdown-loop logic: [Pre-Charge](https://github.com/NYU-Formula-SAE-Electronics/Pre-Charge).

**IMD** — Insulation Monitoring Device (Bender iso165C-1); trips on a ground fault between TS and GLV/chassis.

**TSSI** — Tractive System Status Indicator; lights when TS voltage is above the rule threshold (implemented on Pre-Charge, not a separate PCB).

**GLV** — Grounded low voltage (12 V system). **GLVMS** — master switch that kills all GLV.

**BRB** — Big red button; opens the shutdown loop.

**Creepage / clearance / isolation** — Surface distance, air distance, and galvanic separation between conductors (esp. HV vs GLV on PCBs).

**SMD (Segment Maintenance Disconnect)** — Per-module disconnect for servicing.

**Inverter / motor** — Cascadia CM200DZ driving Emrax 228.

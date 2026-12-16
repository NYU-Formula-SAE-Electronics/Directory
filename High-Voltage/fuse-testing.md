# Fuse testing

Code and live logger: **[Fuse-Testing](https://github.com/NYU-Formula-SAE-Electronics/Fuse-Testing)** (PlatformIO Teensy firmware, Arduino sketch, Python serial plotter).

## Legacy rig notes (Luke)

Garage fuse-certification setup: Teensy 4.1, LEM current sensor, 250 V high-current supply.

- Rig needs the 250 V outlet by the welder; supply + power resistors make the test current (~90 A class in the old setup)
- Tests: **blow-time** (time to open at set current) and **temperature** (≤50 °C rise over ~10 min at rated current)
- Logging was serial → PlatformIO `monitor_filters = log2file` → rename `.log` to `.csv`
- Competition needs a fuse datasheet (see [2025–2026 fuse datasheet](2025-2026-fuse-datasheet.md))

Full legacy writeup also mirrored in the Fuse-Testing repo as `legacy-notes.md`. Questions: lps5431@nyu.edu

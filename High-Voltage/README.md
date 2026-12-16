# High Voltage

## PCBs
| Repo | Role |
|------|------|
| [Pre-Charge](https://github.com/NYU-Formula-SAE-Electronics/Pre-Charge) | Precharge, AIR control, TSSI, IMD/BMS fault into shutdown loop |
| [BMB-2.0-PCB](https://github.com/NYU-Formula-SAE-Electronics/BMB-2.0-PCB) | Per-module board: voltage taps, thermistor muxes, isolated CAN |
| [BabyBMS-PCB](https://github.com/NYU-Formula-SAE-Electronics/BabyBMS-PCB) | Smaller BMS / thermistor monitoring dev board |
| [Thermistor-FPC](https://github.com/NYU-Formula-SAE-Electronics/Thermistor-FPC) | Flex NTC strips on module busbars |

## Devices
- **IMD:** Bender iso165C-1
  - [Datasheet](https://www.benderinc.com/fileadmin/content/Products/d/e/iso165Cx_D00154_D_XXEN.pdf)
  - [Manual](https://www.bender.de/fileadmin/content/Products/m/e/iso165C_C1_D00154_M_XXEN.pdf)
- **BMS:** Orion BMS 2
  - [Specs](https://www.orionbms.com/downloads/documents/orionbms2_specifications.pdf)
  - [Quick start](https://www.orionbms.com/downloads/documents/quickstart_orion2.pdf)
  - [Wiring manual](https://www.orionbms.com/manuals/pdf/orionbms2_wiring_manual.pdf)
  - [Operation manual](https://www.orionbms.com/manuals/pdf/orionbms2_operational_manual.pdf)
- **Motor controller:** Cascadia CM200DZ
  - [Datasheet](https://www.cascadiamotion.com/_files/ugd/7833d4_f46965a239f843afa9a2fa82f7d5d1ed.pdf)
  - [Hardware manual](https://www.cascadiamotion.com/_files/ugd/c4c070_8835e95327894c4b9045d1d8e16c8bfe.pdf)
  - [Software manual](https://www.cascadiamotion.com/_files/ugd/b5e2cb_e731a297509a4b2786cea7ef36199b7f.pdf)
- **Motor:** EMRAX 228
  - [Datasheet](https://emrax.com/wp-content/uploads/2026/08/EMRAX_228_datasheet_v1.7.pdf)
  - [User manual](https://emrax.com/wp-content/uploads/2026/01/RAZV_ZS_EMRAX_Users_Manual_v1.7.pdf)

## Docs
| File | Notes |
|------|--------|
| [Terminology](High%20Voltage%20Terminology%20and%20Concepts.md) | HV concepts for new members |
| [fuse-testing.md](fuse-testing.md) | Short pointer + legacy rig notes |
| [2025–2026 fuse datasheet](2025-2026-fuse-datasheet.md) | Prior-season fuse writeup |

Code for the fuse rig lives in [Fuse-Testing](https://github.com/NYU-Formula-SAE-Electronics/Fuse-Testing) (PlatformIO firmware, Arduino monitor, Python live logger). Related: [precharge-firmware](https://github.com/NYU-Formula-SAE-Electronics/precharge-firmware).

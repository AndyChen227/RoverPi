<!-- docs/journal/: one entry per working day -->

<p align="right"><a href="README.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › 📅 Journal</sub>

# 📅 Journal

What happened on each working day, including what went wrong. Newest first.

| <a href="2026-08-06-chassis-and-power.md"><img src="../photos/2026-08-06-chassis-and-power/rover-chassis-and-motors.jpg" alt="Aug 6: wheels on" height="140"></a> | <a href="2026-08-07-upper-deck-and-pi.md"><img src="../photos/2026-08-07-upper-deck/two-level-chassis-side-view.jpg" alt="Aug 7: second deck" height="140"></a> | <a href="2026-08-22-lidar-installation.md"><img src="../photos/2026-08-22-lidar-installation/lidar-front-mount.jpg" alt="Aug 22: front sensor" height="140"></a> | <a href="2026-09-10-rplidar-c1-bringup.md"><img src="../photos/2026-09-10-rplidar-c1-mount/c1-side-view.jpg" alt="Sep 10: 360° scanner" height="140"></a> |
| :-: | :-: | :-: | :-: |
| Aug 6: wheels on | Aug 7: second deck | Aug 22: front sensor | Sep 10: 360° scanner |

🔧 building &nbsp;·&nbsp; ⚡ motors &nbsp;·&nbsp; 🎮 controller &nbsp;·&nbsp; 🛑 safety &nbsp;·&nbsp; 📡 sensors &nbsp;·&nbsp; 💡 planning &nbsp;·&nbsp; 🧹 tidying up

| | Date | What happened, in one line |
| :-: | --- | --- |
| 📡 | [Sep 10–11](2026-09-10-rplidar-c1-bringup.md) | Mounted the 360° laser scanner, got its first data and found out which way it faces |
| 📡 | [Sep 4](2026-09-04-lidar-characterization.md) | Tested the front sensor on the car: accurate, but its beam is needle-thin |
| 📡 | [Aug 22](2026-08-22-lidar-installation.md) | Mounted the front laser sensor on the car |
| 📡 | [Aug 21](2026-08-21-stp23l-protocol-decoding.md) | Worked out the front sensor's data format from raw bytes |
| 💡 | [Aug 18](2026-08-18-sensor-planning.md) | Planned what a single laser beam can and cannot do for the car |
| 🧹 | [Aug 18](2026-08-18-repository-audit.md) | Compared the documents with reality and corrected them |
| 🛑 | [Aug 16](2026-08-16-safety-and-shared-modules.md) | Fixed safety gaps in the code, then drove on the floor for the first time |
| 🎮 | [Aug 10](2026-08-10-four-wheel-driving.md) | All four wheels moved, driven by the PS5 controller |
| 🎮 | [Aug 9](2026-08-09-gamepad-input.md) | Read the controller's stick correctly in all directions |
| ⚡ | [Aug 9](2026-08-09-first-motor-test.md) | First motor movement: the left wheels turned for one second |
| 🔧 | [Aug 7–8](2026-08-07-upper-deck-and-pi.md) | Added the upper deck and mounted the Raspberry Pi |
| 🔧 | [Aug 6](2026-08-06-chassis-and-power.md) | Mounted the motors, wheels, battery, fuse and motor driver |

Problems worth a page of their own are in [🐛 Pitfalls](pitfalls/README.md).

## 📝 Reading old entries

Each entry describes what was true **on that day** and is not rewritten later; corrections are marked as such. For today's state, see [current status](../status.md).

The repository was reorganized in December 2026. Old entries still mention the old file names:

| Name in old entries | Where it is now |
| --- | --- |
| `tests/` (motor and controller programs) | [`software/driving/`](../../software/driving/README.md) |
| `tests/` (names containing `lidar`) | [`software/lidar/`](../../software/lidar/README.md) |
| `docs/hardware.md`, `docs/wiring.md`, `hardware/bom.md` | [`hardware/`](../../hardware/README.md) |
| `docs/devlog/` | `docs/journal/` (this folder) |
| `notes/debugging/` | [`docs/journal/pitfalls/`](pitfalls/README.md) |

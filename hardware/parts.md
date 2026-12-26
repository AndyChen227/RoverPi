<p align="right"><a href="parts.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › [🔌 Hardware](README.md) › 🧾 Parts list</sub>

# 🧾 Parts list

## On the car now

| <img src="../docs/photos/2026-09-10-rplidar-c1-mount/c1-top-view.jpg" alt="Upper deck from above" height="300"> | <img src="../docs/photos/2026-08-06-chassis-and-power/rover-electronics-top-view.jpg" alt="Lower deck with battery, fuse and motor driver" height="300"> |
| :-: | :-: |
| **Upper deck:** Raspberry Pi, power bank, scanner | **Lower deck:** battery, fuse, motor driver |

| | Part | Model or size | Qty | What it is for |
| :-: | --- | --- | :-: | --- |
| 🧠 | Main computer | Raspberry Pi 5 | 1 | The brain: runs the programs |
| 🧱 | Chassis | Two-deck aluminum, 305 × 230 mm | 1 | Holds everything |
| ⚙️ | Motors | 12 V, 320 RPM, 30:1 gears, built-in encoders | 4 | Turn the wheels |
| 🛞 | Wheels | 65 mm, high grip | 4 | |
| ⚡ | Motor driver | WHEELTEC dual-channel, high current | 1 | Turns weak control signals into motor power |
| 🔋 | Motor battery | G-Tech 3S LiPo, 11.1 V, 5200 mAh, 50C | 1 | Powers the motors |
| 🔋 | USB power bank | | 1 | Powers the Raspberry Pi |
| 🧯 | Fuse | In line with the motor battery | 1 | Cuts the power if too much current flows |
| 🔘 | Main switch | | 1 | Cuts the motor power by hand |
| 🎮 | Controller | PS5 DualSense | 1 | Driving, over Bluetooth |
| 🧵 | Control wires | Thin jumper wires | 10 | Raspberry Pi to motor driver, see [wiring](wiring.md) |
| 📏 | Front laser sensor | LDROBOT STP-23L, 0.07–7.5 m | 1 | Measures the distance straight ahead |
| 🔌 | Its USB adapter | CH9102F | 1 | Connects the sensor to USB. Still needs to be fastened |
| 📡 | 360° laser scanner | SLAMTEC RPLIDAR C1, 0.05–12 m | 1 | Measures distances all around the car |
| 🔌 | Its USB adapter | CP2102N, came with the scanner | 1 | Connects and powers the scanner |
| 🔼 | Raised plate | Black plate on brass posts | 1 | Lifts the scanner above everything else |

Ranges are the manufacturers' figures. The encoders are inside the motors but not connected yet; that is [Phase 2](../docs/roadmap.md#phase-2).

## Maybe later

| | Part | Phase | Why it is waiting |
| :-: | --- | :-: | --- |
| 🔁 | Servo motor to swing the front sensor | 4 | The 360° scanner may make it unnecessary; not decided |
| 🧭 | Motion sensor (IMU) | 4 | Depends on how much the car drifts in the Phase 3 test |
| 📷 | Raspberry Pi camera | 5 | Comes after the car drives reliably |

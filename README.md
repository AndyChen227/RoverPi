<!-- Home page: what RoverPi is and where it stands -->

<p align="right"><a href="README.zh.md"><img src="docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<div align="center">

# 🚗 RoverPi

**A four-wheel robot car I am building from scratch around a Raspberry Pi 5.**<br>
You drive it with a PS5 controller. I am teaching it to sense the world around it, one tested step at a time.

<img src="docs/photos/2026-09-10-rplidar-c1-mount/c1-side-view.jpg" alt="RoverPi from the side: Raspberry Pi and power bank on the upper deck, motor driver on the lower deck, 360-degree lidar raised at the front" width="80%">

[📘 Docs](docs/README.md) &nbsp;·&nbsp; [💻 Software](software/README.md) &nbsp;·&nbsp; [🔌 Hardware](hardware/README.md) &nbsp;·&nbsp; [🗺️ Roadmap](docs/roadmap.md) &nbsp;·&nbsp; [📷 Photos](docs/photos/README.md)

</div>

## 👀 What it does

You push the stick, and the car drives forward, drives backward, spins or stops. If the controller disconnects, the car stops by itself. Two laser distance sensors are mounted on the front; the next goal is for the car to use them to stop before it hits a wall.

<img src="docs/assets/car-parts.en.svg" alt="Side view of the car: Raspberry Pi and power bank on the upper deck, laser scanner on a raised plate, battery, motor driver and front laser sensor on the lower deck, four wheels below" width="100%">

## 🚦 Where it stands

<img src="docs/assets/progress.en.svg" alt="Progress road with eight stops: building is finished, driving safely is in progress, the rest is ahead" width="100%">

| | Part | Today |
| :-: | --- | --- |
| ✅ | 🎮 Driving with the controller | Forward, backward, stop and spinning in place, tested on the floor for about 10 minutes |
| ✅ | 🛑 Safety stop | Controller switched off while driving: all four wheels stopped immediately |
| ✅ | 📏 Front laser sensor | Mounted, and accurate to 3 mm at 160–300 mm |
| 🔨 | 📡 360° laser scanner | Mounted, connected and spot-checked; not used by my own code yet |
| ⏳ | 🧱 Stopping before obstacles | Not built yet |
| ⏳ | 🤖 Wheel sensors, self-driving | Planned |

<sub>✅ means tested on the real car, not just written in code. Full list with test conditions: [current status](docs/status.md).</sub>

## 🔍 Three things worth a look

- 🔓 **Decoding a sensor with no manual.** I could not find documentation for the front laser sensor's data format, so I worked out its 195-byte messages from the raw data and checked the distances with a tape measure. → [How the data is laid out](docs/sensors/stp23l-protocol.md)
- 🔦 **Finding out what a sensor cannot see.** Its beam is at most 2 mm wide at 300 mm. It finds walls, but it will miss a chair leg slightly to the side. → [The test day](docs/journal/2026-09-04-lidar-characterization.md)
- 🐛 **Writing down mistakes.** A loose fuse that looked like a software bug, and a sensor "finding" I had to take back. → [Pitfalls](docs/journal/pitfalls/README.md)

## 🗂️ What is in this repository

| <a href="docs/README.md"><img src="docs/assets/folder-docs.svg" alt="docs" width="150"></a> | <a href="software/README.md"><img src="docs/assets/folder-software.svg" alt="software" width="150"></a> | <a href="hardware/README.md"><img src="docs/assets/folder-hardware.svg" alt="hardware" width="150"></a> |
| :-: | :-: | :-: |
| **[`docs/`](docs/README.md)** | **[`software/`](software/README.md)** | **[`hardware/`](hardware/README.md)** |
| How it works, current status, roadmap, building journal, photos, glossary | The Python programs that drive the motors and read the sensors, each one explained | How the car is built, the wiring, the parts list |

New to robots? Start with [how it works](docs/README.md) and keep the [glossary](docs/glossary.md) open.

## 🔗 Sister project

[**RoverSpine**](https://github.com/AndyChen227/RoverSpine) is where I design the car's own circuit boards. The first one replaces the loose wires between the Raspberry Pi and the motor driver. It has not been made yet.

---

<sub>The code and documentation are under the [MIT License](LICENSE). It does not cover physical safety: if you build something similar, the wiring and battery handling are your responsibility.</sub>

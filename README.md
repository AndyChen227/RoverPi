<!-- Home page: what RoverPi is and where it stands -->

<p align="right"><a href="README.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<div align="center">

# 🚗 RoverPi

**A four-wheel robot car I am building from scratch around a Raspberry Pi 5.**<br>
You drive it with a PS5 controller. I am teaching it to sense the world around it, one tested step at a time.

<img src="photos/2026-09-10-rplidar-c1-mount/c1-side-view.jpg" alt="RoverPi from the side: Raspberry Pi and power bank on the upper deck, motor driver on the lower deck, 360-degree lidar raised at the front" width="80%">

[🧭 How it works](docs/README.md) &nbsp;·&nbsp; [💻 Software](software/README.md) &nbsp;·&nbsp; [🔌 Hardware](hardware/README.md) &nbsp;·&nbsp; [🗺️ Roadmap](docs/roadmap.md) &nbsp;·&nbsp; [📅 Journal](journal/README.md) &nbsp;·&nbsp; [📷 Photos](photos/README.md)

</div>

## 👀 What it does

You push the stick, and the car drives forward, drives backward, spins or stops. If the controller disconnects, the car stops by itself. Two laser distance sensors are mounted on the front; the next goal is for the car to use them to stop before it hits a wall.

```mermaid
flowchart LR
    A["🎮 PS5 controller<br/>you push the stick"] -->|Bluetooth| B["🧠 Raspberry Pi 5<br/>decides what to do"]
    B -->|control signals| C["⚡ Motor driver<br/>turns signals into power"]
    C --> D["🛞 Four wheels<br/>the car moves"]
    E["📡 Laser sensors<br/>measure distance"] -->|USB| B
```

## 🚦 Where it stands

| | Part | Today |
| :-: | --- | --- |
| ✅ | Driving with the controller | Forward, backward, stop and spinning in place, tested on the floor for about 10 minutes |
| ✅ | Safety stop | Controller switched off while driving: all four wheels stopped immediately |
| ✅ | Front laser sensor | Mounted, and accurate to 3 mm at 160–300 mm |
| 🔨 | 360° laser scanner | Mounted, connected and spot-checked; not used by my own code yet |
| ⏳ | Stopping before obstacles | Not built yet |
| ⏳ | Wheel sensors, self-driving | Planned |

<sub>✅ means tested on the real car, not just written in code. Full list with test conditions: [current status](docs/status.md).</sub>

## 🔍 Three things worth a look

- **Decoding a sensor with no manual.** I could not find documentation for the front laser sensor's data format, so I worked out its 195-byte messages from the raw data and checked the distances with a tape measure. → [How the data is laid out](docs/sensors/stp23l-protocol.md)
- **Finding out what a sensor cannot see.** Its beam is at most 2 mm wide at 300 mm. It finds walls, but it will miss a chair leg slightly to the side. → [The test day](journal/2026-09-04-lidar-characterization.md)
- **Writing down mistakes.** A loose fuse that looked like a software bug, and a sensor "finding" I had to take back. → [Pitfalls](journal/pitfalls/README.md)

## 🗂️ What is in this repository

| Folder | What you find there |
| --- | --- |
| [`docs/`](docs/README.md) | How the car works, current status, roadmap, setup, sensor notes, glossary |
| [`software/`](software/README.md) | The Python programs that drive the motors and read the sensors, each one explained |
| [`hardware/`](hardware/README.md) | How the car is built, the wiring, the parts list |
| [`journal/`](journal/README.md) | What I did on each working day, and the problems I ran into |
| [`photos/`](photos/README.md) | Pictures of the build |

New to robots? Start with [how it works](docs/README.md) and keep the [glossary](docs/glossary.md) open.

## 🔗 Sister project

[**RoverSpine**](https://github.com/AndyChen227/RoverSpine) is where I design the car's own circuit boards. The first one replaces the loose wires between the Raspberry Pi and the motor driver. It has not been made yet.

---

<sub>The code and documentation are under the [MIT License](LICENSE). It does not cover physical safety: if you build something similar, the wiring and battery handling are your responsibility.</sub>

<div align="center">

# 🚗 RoverPi

### A Raspberry Pi 5–Powered Four-Wheel Robotic Rover
### 基于 Raspberry Pi 5 的四轮机器人小车

**Build safely · Verify honestly · Learn continuously · Drive autonomously**

**安全制作 · 真实验证 · 持续学习 · 走向自主**

[![Project Status](https://img.shields.io/badge/status-in%20development-F59E0B?style=for-the-badge)](#project-status)
[![Current Phase](https://img.shields.io/badge/phase%201-basic%20movement-7C3AED?style=for-the-badge)](#development-roadmap)
[![Platform](https://img.shields.io/badge/platform-Raspberry%20Pi%205-C51A4A?style=for-the-badge&logo=raspberrypi&logoColor=white)](https://www.raspberrypi.com/products/raspberry-pi-5/)
[![Language](https://img.shields.io/badge/language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

[![Motor Channels](https://img.shields.io/badge/motor%20channels-2%2F2%20verified-22C55E?style=flat-square)](#verified-motor-control)
[![Movement](https://img.shields.io/badge/FWD%20%7C%20REV%20%7C%20STOP-verified-22C55E?style=flat-square)](#project-status)
[![Turning](https://img.shields.io/badge/spin%20turns-verified-22C55E?style=flat-square)](#verification-boundary)
[![Controller](https://img.shields.io/badge/controller-PS5%20DualSense-2563EB?style=flat-square&logo=playstation&logoColor=white)](#dualsense-control)
[![360 lidar](https://img.shields.io/badge/RPLIDAR%20C1-bring--up-F59E0B?style=flat-square)](docs/rplidar-c1.md)
[![Hardware track](https://img.shields.io/badge/hardware%20track-RoverSpine-8B5CF6?style=flat-square)](https://github.com/AndyChen227/RoverSpine)

### [English](#english) · [中文](#chinese) · [Latest Devlog](docs/devlog/2026-09-10-11-rplidar-c1-bringup.md) · [C1 plan](docs/rplidar-c1.md) · [Wiring](#pi-driver-wiring) · [Tests](tests/README.md) · [Roadmap](docs/roadmap.md) · [RoverSpine](https://github.com/AndyChen227/RoverSpine)

</div>

---

<table>
  <tr>
    <td width="33%" align="center"><img src="photos/2026-08-06/rover-chassis-and-motors.jpg" alt="RoverPi chassis and motors"><br><sub><b>Four-wheel chassis</b></sub></td>
    <td width="33%" align="center"><img src="photos/2026-08-07-08/upper-deck-top-view.jpg" alt="RoverPi upper deck"><br><sub><b>Raspberry Pi upper deck</b></sub></td>
    <td width="33%" align="center"><img src="photos/2026-08-22-lidar-installation/lidar-front-mount.jpg" alt="STP-23L lidar mounted at the front of RoverPi"><br><sub><b>Forward lidar installed</b></sub></td>
  </tr>
</table>

---

## At a Glance

RoverPi is a four-wheel rover I built from scratch around a Raspberry Pi 5. It drives from a PS5 controller, and I'm adding sensors and my own circuit board to it step by step.

- **Power and wiring:** the Pi and the motors run on separate supplies, with a fuse and a main switch on the motor side. [Wiring notes](docs/wiring.md)
- **Safety stop:** if the controller disconnects, the motors stop. I tested this with the rover driving on the ground.
- **Lidar:** I couldn't find documentation for the STP-23L's data format, so I worked out its 195-byte frame from the raw bytes and checked the distances with a tape measure. [Protocol notes](docs/lidar-protocol.md)
- **Custom board (in progress):** I'm designing a board in KiCad, starting with one that replaces the loose wires between the Pi and the motor driver. It has not been made yet. [RoverSpine](https://github.com/AndyChen227/RoverSpine)

**Not done yet:** obstacle stopping, wheel encoders and autonomous driving. The [status table](#project-status) below shows what has been tested and what has not.

---

<a id="english"></a>

# 🇬🇧 English

## ✨ About RoverPi

**RoverPi** is a four-wheel differential-drive robotic rover built around a Raspberry Pi 5. The project is being developed as a sequence of small, observable, and repeatable engineering milestones:

> **First make the mobile base safe and dependable. Then add feedback, intelligence, and autonomy.**

This repository is not only a destination for finished software. It is also a living engineering journal containing:

- 🔌 verified wiring and power decisions;
- 🧪 focused hardware-test programs;
- 📓 bilingual development logs;
- 📷 build photographs and milestone evidence;
- 🧠 debugging lessons and learning notes;
- 🧭 a roadmap from first movement to autonomous navigation.

> [!IMPORTANT]
> RoverPi is an active learning and engineering project. A feature appears as **verified** only after it has been tested on the physical rover. Code that exists but has not been physically tested is labeled separately.

## 🎯 Current Objective

The current goal is to complete a safe, dependable, manually controlled mobile base:

```text
DualSense input
       ↓
Raspberry Pi 5
       ↓
Two-channel motor driver
       ↓
Left motors + Right motors
       ↓
Forward · Backward · Turn · Stop
```

Forward, backward, stop, both spin turns, and stop-on-disconnect are physically verified — and since August 16 they are verified **on the ground**, not only with the wheels lifted. The STP-23L single-point lidar was decoded over USB on August 21, installed facing forward on August 22, and characterized from the mounted position on September 4.

That characterization changed what the obstacle stop can honestly claim. The beam is **≤ 2 mm wide at 300 mm**, which at a plausible stopping distance inspects about **1.4% of the chassis width**. It will find a wall or a closed door every time; a chair leg two centimetres off the axis, a cable on the floor, or the edge of a half-open door will not appear at all. The characterization also showed that `confidence` and the zero-reading count never change, so neither can serve as the validity flag the driver layer was expected to use. The immediate mobile-base milestones are controller discovery and standalone operation; the immediate sensor milestones are braking distance and a fail-safe trigger built from a quantity the sensor actually varies.

On September 10–11 a **SLAMTEC RPLIDAR C1** 360° scanning lidar was mounted at the front of the upper deck and brought up with motor power off: USB link and health verified, 0° measured to point at the chassis front with angles increasing clockwise, and ranging spot-checked within about ±15 mm at two distances. Its role in the obstacle stop, and the future of the STP-23L, are not yet decided. **The next session starts at [Step 1 of `docs/rplidar-c1.md`](docs/rplidar-c1.md#step-1).**

<a id="project-status"></a>

## 📊 Project Status

**Last updated: September 11, 2026**

| Area | Status | What is true today |
|---|:---:|---|
| Mechanical platform | ✅ Complete | Four-wheel, two-level aluminum chassis assembled |
| Raspberry Pi installation | ✅ Complete | Raspberry Pi 5 and dedicated USB power bank mounted on upper deck |
| Protected motor-power path | ✅ Installed | 3S LiPo motor supply routed through fuse and main switch |
| Driver Channel 1 | ✅ Verified | Left-side forward, backward, and stop at 30% PWM |
| Driver Channel 2 | ✅ Verified | Right-side forward, backward, and stop at 30% PWM |
| Four-wheel movement | ✅ Verified | Forward → stop → backward → stop sequence completed |
| DualSense input | ✅ Verified | Bluetooth, Linux input, and Python `evdev` data validated |
| DualSense driving | ✅ Verified | Forward, backward, stop, and both spin turns driven from the controller |
| Left/right turning | ✅ Verified | First confirmed after August 10; re-verified on the ground on August 16 under the dominant-axis rule |
| Controller discovery | ⏳ Pending | Current tests still require the active `/dev/input/eventX` path |
| Disconnect fail-safe | ✅ Verified | Controller powered off mid-drive **on the ground** at 30% PWM; all four wheels stopped immediately |
| Ground driving | ✅ Verified | About 10 continuous minutes on an indoor wood floor at 30% PWM |
| STP-23L lidar | ✅ Installed | Fixed at the front of the lower deck, facing forward (earlier versions of this README said upper deck; corrected 2026-09-11). Its USB adapter was **not connected** during the September 10–11 C1 session; its future role is undecided |
| STP-23L ranging | ✅ Characterized | Perpendicular accuracy within 3 mm at 160–300 mm from the mounted position (2026-09-04) |
| STP-23L beam width | ✅ Measured | **≤ 2 mm at 300 mm.** At a 500 mm stopping distance that is ≈1.4% of the 230 mm chassis width |
| STP-23L validity flags | ⚠️ Proven useless | `confidence` read 100 and `zero_pct` read 0 in every trial, including readings wrong by 200 mm. Neither can gate an obstacle stop |
| RPLIDAR C1 mount | ✅ Installed | Raised plate at the front; scan plane clears the upper deck. Plate rigidity and level not yet checked |
| RPLIDAR C1 link | ✅ Verified | CP2102N USB serial at 460800 baud; firmware 1.02, hardware rev 18, health 0 |
| RPLIDAR C1 angles | ✅ Measured | 0° toward the chassis front, clockwise-increasing. Not yet checked against the driven forward direction |
| RPLIDAR C1 ranging | ⚠️ Spot-checked | Within ≈ ±15 mm at 325 and 665 mm; a proper multi-distance check is pending |
| Obstacle stop | ⏳ Pending | Braking distance, sensor-to-bumper offset, the fail-safe trigger, and which sensor feeds it are all still open |
| Encoder feedback | 🗓️ Planned | Wheel direction, RPM, distance, and odometry |
| Autonomous navigation | 🔭 Future | Added after the mobile base is dependable |

### Milestone trail

```mermaid
flowchart LR
    A["Chassis assembled<br/>✅"] --> B["Channel 1<br/>✅"]
    B --> C["DualSense input<br/>✅"]
    C --> D["Channel 2<br/>✅"]
    D --> E["Four-wheel motion<br/>✅"]
    E --> F["Gamepad FWD/REV/STOP<br/>✅"]
    F --> G["Spin turns<br/>✅"]
    G --> H["Disconnect fail-safe<br/>✅"]
    H --> K["10-min ground drive<br/>✅"]
    K --> L["Forward lidar installed<br/>✅"]
    L --> M["Lidar characterized<br/>✅"]
    M --> N["360° lidar bring-up<br/>✅"]
    N --> I["Controller discovery<br/>🔨 Next"]
    I --> J["Standalone, no SSH<br/>⏳"]

    classDef done fill:#166534,color:#fff,stroke:#22c55e,stroke-width:2px;
    classDef next fill:#92400e,color:#fff,stroke:#f59e0b,stroke-width:2px;
    classDef pending fill:#1f2937,color:#fff,stroke:#64748b,stroke-width:2px;
    class A,B,C,D,E,F,G,H,K,L,M,N done;
    class I next;
    class J pending;
```

## 🧩 System Architecture

```mermaid
flowchart LR
    subgraph INPUT["Human Input"]
        DS["🎮 PS5 DualSense"]
    end

    subgraph COMPUTE["Compute"]
        PI["🍓 Raspberry Pi 5<br/>Python + evdev + gpiozero"]
        USB["🔋 Dedicated USB power bank"]
    end

    subgraph DRIVE["Motor Power & Drive"]
        LIPO["🔋 3S LiPo<br/>11.1 V · 5200 mAh"]
        FUSE["🛡️ Inline fuse"]
        SWITCH["⏻ Main switch"]
        DRIVER["⚡ Dual-channel<br/>motor driver"]
    end

    subgraph MOTION["Motion"]
        LEFT["◀ Left motor pair"]
        RIGHT["Right motor pair ▶"]
    end

    subgraph SENSING["Sensing"]
        LIDAR["STP-23L<br/>single-point lidar"]
        SERIAL["CH9102F<br/>USB serial adapter"]
        C1["RPLIDAR C1<br/>360° scanning lidar"]
        CP["CP2102N<br/>USB serial adapter"]
    end

    DS -->|"Bluetooth / evdev"| PI
    USB --> PI
    PI -->|"PWM + direction"| DRIVER
    LIPO --> FUSE --> SWITCH --> DRIVER
    DRIVER -->|"Channel 1"| LEFT
    DRIVER -->|"Channel 2"| RIGHT
    LEFT -. "Encoder A/B · future" .-> PI
    RIGHT -. "Encoder A/B · future" .-> PI
    LIDAR --> SERIAL -.->|"USB serial · not connected 09-10/11"| PI
    C1 --> CP -->|"USB serial · 460800"| PI
```

> [!CAUTION]
> The 11.1 V LiPo must never be connected directly to the Raspberry Pi. The Pi and motor side use separate positive power domains. Keep the verified signal-reference arrangement, lift the wheels before new motor tests, and keep the main power switch within reach.

## 🔩 Core Hardware

| Component | Specification | Role |
|---|---|---|
| Main computer | Raspberry Pi 5 | Motor commands and future robotics software |
| Chassis | 305 × 230 mm, dual-level aluminum, 4WD | Mechanical platform |
| Motors | 4 × 12 V, 320 RPM encoder DC gear motors | Four-wheel propulsion |
| Gear ratio | 30:1 | Torque and speed balance |
| Encoders | Integrated quadrature A/B | Future wheel feedback and odometry |
| Wheels | 4 × 65 mm high-friction wheels | Traction and ground contact |
| Motor driver | WHEELTEC MOS high-current dual-channel driver | Converts control signals into motor power |
| Motor battery | G-Tech 3S LiPo, 11.1 V, 5200 mAh, 50C | Motor-side power source |
| Pi power | Dedicated USB power bank | Independent Raspberry Pi supply |
| Safety hardware | Inline fuse + main switch | Motor-power protection and physical cutoff |
| Controller | PS5 DualSense | Manual driving input over Bluetooth |
| Forward range sensor | LDROBOT STP-23L, 0.07–7.5 m, 120 Hz | Fixed single-beam ranging; obstacle-stop input after validation |
| Lidar interface | CH9102F USB serial adapter | Reads the lidar without using Pi GPIO UART |
| 360° scanning lidar | SLAMTEC RPLIDAR C1, 0.05–12 m, 10 Hz typical (vendor) | Full-plane ranging around the rover; role under evaluation |
| C1 interface | CP2102N USB serial adapter, 460800 baud | Reads and powers the C1 from a Pi USB port |

See the detailed [hardware notes](docs/hardware.md) and [bill of materials](hardware/bom.md).

<a id="verified-motor-control"></a>

## ⚙️ Verified Motor Control

All GPIO references use **BCM numbering**.

| Side | Driver channel | PWM | Direction A | Direction B | Rover-forward polarity |
|---|---|---:|---:|---:|---|
| Left motors | Channel 1 | GPIO12 | GPIO23 | GPIO24 | `INA1 off` · `INB1 on` |
| Right motors | Channel 2 | GPIO13 | GPIO5 | GPIO6 | `INA2 on` · `INB2 off` |

<a id="pi-driver-wiring"></a>

### 🔌 Pi-to-Driver Wiring — Ten Dupont Wires

If the control wires ever come out, this is how they go back. The driver's control header is **2 × 5 and every pin is used**: each row carries one channel's `V`, `P`, `A`, `B` and `G`.

> [!CAUTION]
> **Power everything off before touching the header:** main motor switch off (or the LiPo unplugged), and the Raspberry Pi shut down and unplugged. `V` is the **3.3 V** supply for the driver's isolated control side and goes to pins 1 and 17 — **never** to the 5 V pins 2 and 4.

<table>
  <tr>
    <th align="center">Driver row</th>
    <th align="center">Label</th>
    <th align="left">Signal</th>
    <th align="center">Pi physical pin</th>
    <th align="center">BCM / rail</th>
    <th align="center">Header row</th>
  </tr>
  <tr>
    <td rowspan="5" align="center">🟦<br><b>Lower row</b><br><sub>Channel 1<br>left motors</sub></td>
    <td align="center"><code>V</code></td>
    <td>Logic supply</td>
    <td align="center"><kbd>17</kbd></td>
    <td align="center">3.3 V</td>
    <td align="center">inner</td>
  </tr>
  <tr>
    <td align="center"><code>P1</code></td>
    <td>Speed · PWM</td>
    <td align="center"><kbd>32</kbd></td>
    <td align="center">GPIO12</td>
    <td align="center">outer</td>
  </tr>
  <tr>
    <td align="center"><code>A1</code></td>
    <td>Direction A</td>
    <td align="center"><kbd>16</kbd></td>
    <td align="center">GPIO23</td>
    <td align="center">outer</td>
  </tr>
  <tr>
    <td align="center"><code>B1</code></td>
    <td>Direction B</td>
    <td align="center"><kbd>18</kbd></td>
    <td align="center">GPIO24</td>
    <td align="center">outer</td>
  </tr>
  <tr>
    <td align="center"><code>G</code></td>
    <td>Signal reference</td>
    <td align="center"><kbd>34</kbd></td>
    <td align="center">GND</td>
    <td align="center">outer</td>
  </tr>
  <tr>
    <td rowspan="5" align="center">🟧<br><b>Upper row</b><br><sub>Channel 2<br>right motors</sub></td>
    <td align="center"><code>V</code></td>
    <td>Logic supply</td>
    <td align="center"><kbd>1</kbd></td>
    <td align="center">3.3 V</td>
    <td align="center">inner</td>
  </tr>
  <tr>
    <td align="center"><code>P2</code></td>
    <td>Speed · PWM</td>
    <td align="center"><kbd>33</kbd></td>
    <td align="center">GPIO13</td>
    <td align="center">inner</td>
  </tr>
  <tr>
    <td align="center"><code>A2</code></td>
    <td>Direction A</td>
    <td align="center"><kbd>29</kbd></td>
    <td align="center">GPIO5</td>
    <td align="center">inner</td>
  </tr>
  <tr>
    <td align="center"><code>B2</code></td>
    <td>Direction B</td>
    <td align="center"><kbd>31</kbd></td>
    <td align="center">GPIO6</td>
    <td align="center">inner</td>
  </tr>
  <tr>
    <td align="center"><code>G</code></td>
    <td>Signal reference</td>
    <td align="center"><kbd>39</kbd></td>
    <td align="center">GND</td>
    <td align="center">inner</td>
  </tr>
</table>

> [!NOTE]
> **Corrected 2026-09-12.** This repository recorded only seven wires — six signals and one ground — from August 10 until today. The control header is 2 × 5 and all ten pins are wired. The six signal rows are unchanged and still match the August 10 verification and [`tests/rover_pins.py`](tests/rover_pins.py); the four `V` and `G` rows are recorded from the session that plugged them, and the 3.3 V rail has not been re-checked with a meter. The August 7–8 devlog had listed "verify the driver logic voltage and signal-ground requirements" as a next step, and that item was never closed.

#### Where the pins are on the 40-pin header

Pin 1 is at the end of the header **farthest from the USB and Ethernet ports**, and its solder pad on the underside is square. Odd pins form the inner row; even pins run along the board edge. To confirm on the Pi itself, run `pinout`.

<table>
  <tr><th colspan="4" align="center">▲ Pin 1 end · away from the USB ports</th></tr>
  <tr><th align="right">Inner row · odd</th><th align="center">Pin</th><th align="center">Pin</th><th align="left">Outer row · board edge · even</th></tr>
  <tr><td align="right">🟧 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>1</kbd></td><td align="center">2</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO2</sub></td><td align="center"><sub>3</sub></td><td align="center">4</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO3</sub></td><td align="center"><sub>5</sub></td><td align="center"><sub>6</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO4</sub></td><td align="center"><sub>7</sub></td><td align="center"><sub>8</sub></td><td><sub>GPIO14</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>9</sub></td><td align="center"><sub>10</sub></td><td><sub>GPIO15</sub></td></tr>
  <tr><td align="right"><sub>GPIO17</sub></td><td align="center"><sub>11</sub></td><td align="center"><sub>12</sub></td><td><sub>GPIO18</sub></td></tr>
  <tr><td align="right"><sub>GPIO27</sub></td><td align="center"><sub>13</sub></td><td align="center"><sub>14</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO22</sub></td><td align="center"><sub>15</sub></td><td align="center"><kbd>16</kbd></td><td>🟦 <b>A1</b> <sub>GPIO23</sub></td></tr>
  <tr><td align="right">🟦 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>17</kbd></td><td align="center"><kbd>18</kbd></td><td>🟦 <b>B1</b> <sub>GPIO24</sub></td></tr>
  <tr><td align="right"><sub>GPIO10</sub></td><td align="center"><sub>19</sub></td><td align="center"><sub>20</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO9</sub></td><td align="center"><sub>21</sub></td><td align="center"><sub>22</sub></td><td><sub>GPIO25</sub></td></tr>
  <tr><td align="right"><sub>GPIO11</sub></td><td align="center"><sub>23</sub></td><td align="center"><sub>24</sub></td><td><sub>GPIO8</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>25</sub></td><td align="center"><sub>26</sub></td><td><sub>GPIO7</sub></td></tr>
  <tr><td align="right"><sub>GPIO0</sub></td><td align="center"><sub>27</sub></td><td align="center"><sub>28</sub></td><td><sub>GPIO1</sub></td></tr>
  <tr><td align="right"><sub>GPIO5</sub> <b>A2</b> 🟧</td><td align="center"><kbd>29</kbd></td><td align="center"><sub>30</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO6</sub> <b>B2</b> 🟧</td><td align="center"><kbd>31</kbd></td><td align="center"><kbd>32</kbd></td><td>🟦 <b>P1</b> <sub>GPIO12</sub></td></tr>
  <tr><td align="right"><sub>GPIO13</sub> <b>P2</b> 🟧</td><td align="center"><kbd>33</kbd></td><td align="center"><kbd>34</kbd></td><td>🟦 <b>G</b> <sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO19</sub></td><td align="center"><sub>35</sub></td><td align="center"><sub>36</sub></td><td><sub>GPIO16</sub></td></tr>
  <tr><td align="right"><sub>GPIO26</sub></td><td align="center"><sub>37</sub></td><td align="center"><sub>38</sub></td><td><sub>GPIO20</sub></td></tr>
  <tr><td align="right"><sub>GND</sub> <b>G</b> 🟧</td><td align="center"><kbd>39</kbd></td><td align="center"><sub>40</sub></td><td><sub>GPIO21</sub></td></tr>
  <tr><th colspan="4" align="center">▼ USB and Ethernet end</th></tr>
</table>

> [!TIP]
> **Easy to remember:** 🟧 **Channel 2 lives entirely on the inner row** — **1 · 29 · 31 · 33 · 39** are **V · A2 · B2 · P2 · G**, the two ends of that row plus a run of three. 🟦 **Channel 1 is on the outer row** — **16 · 18 · 32 · 34** are **A1 · B1 · P1 · G** — with its **V** on inner pin **17**, directly across from B1.

#### After plugging in

1. Count **exactly ten** wires. The only power pins used are 1 and 17 (3.3 V); nothing goes on the 5 V pins 2 and 4, and no other pin is used on either board.
2. Lift all four wheels, power up, and run `tests/test_motor_channel1.py` — the **left** side should turn rover-forward for one second.
3. Run `tests/test_motor_channel2.py` — the **right** side should turn rover-forward.
4. Run `tests/test_all_motors.py` — all four wheels go forward, stop, backward, stop.

| Symptom | Most likely cause |
|---|---|
| The other side moves | Channel 1 and Channel 2 wires swapped |
| Correct side, wrong direction | `A` and `B` swapped on that channel |
| Nothing moves, no sound at all | A `V` or `G` wire loose (pins 1, 17, 34, 39), or a break in the motor-power path — see the [loose fuse holder](notes/debugging/loose-fuse-holder.md) |

Wire colours were never recorded, so match wires by the label printed on the driver board, not by colour. Unused pins in the header map follow the standard Raspberry Pi 40-pin layout.

### Movement truth table

| Command | Left side | Right side | Physical status |
|---|---|---|:---:|
| ⏹️ Stop | Direction inputs off, PWM 0 | Direction inputs off, PWM 0 | ✅ Verified |
| ⬆️ Forward | Forward | Forward | ✅ Verified |
| ⬇️ Backward | Backward | Backward | ✅ Verified |
| ↪️ Spin left | Backward | Forward | ✅ Verified |
| ↩️ Spin right | Forward | Backward | ✅ Verified |

The left and right motors face opposite directions on the chassis, so rover-forward requires opposite electrical direction states on the two channels. The repository records explicit verified pin states rather than trusting a generic library method name.

Full wiring, physical header pins, and safety boundaries are documented in [`docs/wiring.md`](docs/wiring.md).

<a id="dualsense-control"></a>

## 🎮 DualSense Control

The PS5 DualSense is connected through Bluetooth and read in Python with `evdev`.

### Observed left-stick values

| Reader | Left / Forward | Center | Right / Backward |
|---|---:|---:|---:|
| `evdev ABS_X` | Left ≈ `0` | ≈ `128` | Right ≈ `255` |
| `evdev ABS_Y` | Forward ≈ `0` | ≈ `128` | Backward ≈ `255` |
| `jstest` Y | Forward `-32767` | `0` | Backward `+32767` |

> [!NOTE]
> `jstest` and Python `evdev` expose different numeric representations. Their signs and thresholds must not be mixed.

Linux assigns `/dev/input/eventX` dynamically. `event11` was valid during one verified session but is not a permanent controller path. See the [setup guide](docs/setup.md) and [DualSense debugging note](notes/debugging/dualsense-input.md).

## 🧪 Test Suite

The `tests/` directory contains intentionally small, teaching-oriented hardware checks. Every Python file explains what the next line or block does.

Two shared modules hold everything that used to be copied into all seven tests:

| Module | Contents |
|---|---|
| `rover_pins.py` | Verified BCM pin map, verified polarities, 30% test speed, movement commands |
| `rover_input.py` | DualSense path, observed `0..255` calibration, shared dead zone, reading loop |

| Test | Purpose | Status |
|---|---|:---:|
| `test_gamepad_input.py` | Read stick directions without moving motors | ✅ Verified |
| `test_motor_channel1.py` | Run left motors forward briefly | ✅ Verified |
| `test_gamepad_motor_left.py` | Control left side from DualSense Y axis | ✅ Verified |
| `test_motor_channel2.py` | Run right motors forward briefly | ✅ Verified |
| `test_motor_channel2_backward.py` | Run right motors backward briefly | ✅ Verified |
| `test_all_motors.py` | Four-wheel forward/stop/backward sequence | ✅ Verified |
| `test_gamepad_all_motors.py` | Full left-stick driving | ✅ Verified |

> [!NOTE]
> Every entry above except `test_gamepad_motor_left.py` was re-confirmed on the
> rover on August 16, after the safety changes (single dead zone, dominant-axis
> rule, protected reversal, disconnect watchdog). That one test still carries its
> August 10 result and has not been re-run since the dead zone widened.
> `test_gamepad_all_motors.py` was the only test run **on the ground**; the others
> were run with all four wheels lifted. See [`tests/README.md`](tests/README.md).

> [!WARNING]
> These are manual hardware tests, not ordinary automated unit tests. Read [`tests/README.md`](tests/README.md), lift all wheels, verify the current event path, and inspect wiring before running them.

<a id="verification-boundary"></a>

## 🔍 Verification Boundary

### ✅ Physically verified

- Channel 1 left-side forward, backward, and stop;
- Channel 2 right-side forward, backward, and stop;
- four-wheel forward → stop → backward → stop at 30% PWM;
- DualSense-controlled four-wheel forward, backward, and stop;
- spin left: left side backward + right side forward;
- spin right: left side forward + right side backward;
- a single 35-count dead zone shared by the rehearsal and driving tests;
- the dominant-axis rule, so a mostly-forward push drives forward and a mostly-sideways push turns;
- a 50 ms zero-power pause before every direction reversal;
- **stop-on-disconnect**: powering the controller off mid-drive stopped all four wheels immediately;
- the refactored scripts reproducing every movement verified before the refactor;
- **about 10 continuous minutes of ground driving** on an indoor wood floor at 30% PWM, using
  `test_gamepad_all_motors.py`: forward, backward, stop, and both spin turns all behaved on the
  ground as they had with the wheels lifted;
- **spin turns under floor friction**: the rover rotates cleanly in place on wood, without the
  binding that a four-wheel skid-steer platform can show;
- **the disconnect fail-safe on the ground**, with the rover moving under its own weight rather
  than free-spinning in the air;
- **STP-23L perpendicular accuracy from the mounted position**: 300 mm read as 298 mm, 160 mm read
  as 163 mm, across twelve labeled captures at 10 Hz with zero dropped bytes;
- **STP-23L beam width**: ≤ 2 mm at 300 mm by occlusion scan, a divergence of ≤ 0.4°;
- **RPLIDAR C1 link and health**: detected as CP2102N `10c4:ea60` on `/dev/ttyUSB0`, no `sudo`
  needed, health status 0 through the official SDK demo;
- **RPLIDAR C1 angle convention**: a back-to-back capture with and without a book showed 0°
  toward the chassis front; a book on the left appeared near 250°, so angles increase clockwise;
- **RPLIDAR C1 ranging, spot check**: 325 mm and 665 mm perpendicular targets both read within
  about ±15 mm.

### 🔦 Measured, and it constrains the design

The lidar beam is a needle. At a 500 mm stopping distance it is about 3 mm across, against a
chassis 230 mm wide — **it inspects roughly 1.4% of the width the rover has to clear**.

It will find a wall or a closed door every time. A chair leg two centimetres off the axis, a
cable on the floor, the edge of a half-open door, or a foot will not appear at all. This is not
a defect; it is what a fixed single-point rangefinder is. But the Phase 1 behavior must
therefore be described as **stopping for walls directly ahead**, never as *obstacle detection*.
The dangerous failure is not the coverage — it is believing the coverage is higher.

Separately, `confidence` and the zero-reading count were shown to be inert: both held constant
through readings that were wrong by more than 200 mm. **Neither can serve as a validity flag**,
which removes the mechanism the obstacle stop was originally expected to use.

### ⏳ Not implemented yet

- automatic DualSense device discovery;
- stale-input timeout (a held stick emits no events, so this needs its own test);
- analog tank mixing for smooth turns;
- production startup and no-SSH standalone operation;
- any RPLIDAR C1 reader of our own — all C1 data so far came from the SDK demo `ultra_simple`.

### ⚠️ Observed but not yet measured

No drift was noticed during the ground drive, but the operator was steering throughout, so a
human was closing the loop. Open-loop straight-line tracking is therefore **not** an established
result: it needs a fixed-distance run with the command held forward and no steering correction,
with the lateral deviation actually measured.

## 🗂️ Repository Map

```text
RoverPi/
├── README.md                         # Project home / bilingual overview
├── LICENSE                           # MIT, software and documentation only
├── requirements.txt                  # gpiozero, evdev, lgpio
├── tests/                            # Focused hardware-validation scripts
│   ├── README.md                     # Safety, order, and verification status
│   ├── rover_pins.py                 # Verified pin map, polarities, commands
│   ├── rover_input.py                # DualSense calibration and reading loop
│   └── test_*.py                     # Teaching-oriented Python tests
├── docs/
│   ├── devlog/                       # Bilingual milestone logs
│   ├── hardware.md                   # Physical layout and power domains
│   ├── wiring.md                     # Verified GPIO and polarity map
│   ├── setup.md                      # Pi, DualSense, and C1 setup
│   ├── lidar-protocol.md             # STP-23L frame format
│   ├── lidar-characterization.md     # STP-23L trial plan
│   ├── rplidar-c1.md                 # C1 facts and the step-by-step plan
│   └── roadmap.md                    # Detailed phase checklist
├── hardware/
│   └── bom.md                        # Bill of materials
├── notes/
│   └── debugging/                    # Problems, causes, fixes, lessons
└── photos/                           # Build photographs by date/milestone
```

Runtime modules will move into a formal `src/` structure only after turning, device discovery, and safety behavior are stable enough to deserve a reusable control layer.

<a id="development-roadmap"></a>

## 🧭 Development Roadmap

```mermaid
flowchart LR
    P0["Phase 0<br/>Mechanical Assembly<br/>✅"] --> P1["Phase 1<br/>Basic Movement<br/>🔨"]
    P1 --> P2["Phase 2<br/>Encoder Feedback"]
    P2 --> P3["Phase 3<br/>Closed-Loop Control"]
    P3 --> P4["Phase 4<br/>Sensors"]
    P4 --> P5["Phase 5<br/>Computer Vision"]
    P5 --> P6["Phase 6<br/>ROS 2"]
    P6 --> P7["Phase 7<br/>Autonomous Navigation"]

    classDef done fill:#166534,color:#fff,stroke:#22c55e;
    classDef active fill:#92400e,color:#fff,stroke:#f59e0b;
    classDef future fill:#1f2937,color:#e5e7eb,stroke:#64748b;
    class P0 done;
    class P1 active;
    class P2,P3,P4,P5,P6,P7 future;
```

| Phase | Focus | State |
|---:|---|:---:|
| 0 | Mechanical assembly | ✅ Complete |
| 1 | Basic movement, manual control, and safety | 🔨 Active |
| 2 | Quadrature encoder feedback | 🗓️ Planned |
| 3 | PID wheel-speed control and odometry | 🗓️ Planned |
| 4 | Distance sensors and IMU | 🔭 Future |
| 5 | Camera and computer vision | 🔭 Future |
| 6 | ROS 2 software architecture | 🔭 Future |
| 7 | Localization, SLAM, planning, and autonomy | 🔭 Future |

The detailed exit criteria for every phase are maintained in [`docs/roadmap.md`](docs/roadmap.md).

## 🧠 Companion Repository — RoverSpine

Every board on this rover is off-the-shelf, and every safety mechanism it has
lives inside Python. That second fact is the problem:
the dead zone, the protected reversal, and the controller-disconnect watchdog
are all verified and all excellent, and **all of them stop existing the moment
the Pi hangs** — at which instant the last PWM value is still applied to the
pins and the rover keeps driving.

[**RoverSpine**](https://github.com/AndyChen227/RoverSpine) is the separate
repository that answers this, by designing the rover's own electronics from
zero PCB experience over roughly twelve months. The Pi stays the brain; those
boards are the spine, and the point of a spine is that reflexes — a heartbeat
watchdog, an emergency stop, an over-current trip — do not go through the brain.

The two repositories divide by one rule:

> **Facts about the rover live here. Facts about the boards live in RoverSpine.**

The encoder PPR and its output voltage are facts about this rover's motors, so
they get measured and recorded here, and RoverSpine merely references them as
design inputs. Why a board went to revision B, and what its output ripple
measured, live there.

| RoverSpine stage | What it changes on this rover | Meets this roadmap at |
|:---:|---|---|
| 1 | Adds status LEDs, so the rover's state is visible with no terminal | Phase 1 — "run without an active SSH session" |
| 2 | Replaces the ten dupont control wires with keyed connectors, and brings in the encoder inputs | Phase 2 |
| 3 | Adds a hardware watchdog, quadrature decoding, battery monitoring, and an E-stop; retires the CH9102F adapter | Phase 1 and Phase 2 |
| 4 | Replaces the USB power bank with a 5 V regulator | — |
| 5 | Replaces the WHEELTEC driver, and adds per-wheel current sensing | Phase 3 — PID and stall detection |

Nothing has been fabricated yet, and no result from that track is claimed here
until it has been verified **on this rover**, under the same rules as everything
else in this README.

## 📓 Latest Development Log

### September 10–11, 2026 — A 360° lidar on the rover

A SLAMTEC RPLIDAR C1 was mounted on a raised plate at the front and brought up with
motor power off. The official SDK built on the Pi, the unit reported health 0, and a
back-to-back capture with and without a book placed 0° at the chassis front, with
angles increasing clockwise. Two perpendicular targets read within about ±15 mm.

The session also withdrew one of its own readings: returns seen in two captures in a
row were called a fixed object, then vanished in the third. And the purchase itself
came before the fixed-beam obstacle stop had worked on the ground, which the roadmap
had set as the condition for any sweep decision — recorded, not reconciled.

➡️ **[Read the full bilingual bring-up log](docs/devlog/2026-09-10-11-rplidar-c1-bringup.md)** · [C1 facts and step-by-step plan](docs/rplidar-c1.md) · [the withdrawn reading](notes/debugging/c1-baseline-drifted-between-captures.md) · [mount photos](photos/2026-09-11-rplidar-c1-mount/)

### September 4, 2026 — What the mounted lidar can and cannot see

Twelve labeled captures from the installed position. Short-range accuracy is good
(300 mm read as 298 mm), which closes the questionable +72 mm result from the bench
session as a bad reference measurement. Two fields the driver layer was expected to
rely on turned out to be inert: `confidence` read 100 and the zero count read 0 in
every trial, including readings wrong by more than 200 mm.

The result that matters is the beam width. An occlusion scan put it at **≤ 2 mm at
300 mm**, so the sensor inspects roughly **1.4% of the width the rover has to clear**.
The session also produced a tilt-error curve that was published and then withdrawn
when a follow-up showed the error changing sign at a constant angle — it came from
aim-point uncertainty, not from the module.

➡️ **[Read the full bilingual characterization log](docs/devlog/2026-09-04-lidar-characterization.md)** · [the retracted conclusion, written up](notes/debugging/tilt-error-was-aim-point-error.md) · [trial plan and method](docs/lidar-characterization.md)

## 🚀 Next Actions

**Next session:** continue the RPLIDAR C1 plan at [Step 1 of `docs/rplidar-c1.md`](docs/rplidar-c1.md#step-1) —
mechanical checks, geometry, forward-direction check, a proper ranging test, power margin,
port discovery, then a reader of our own. The list below is the wider Phase 1 backlog.

0. 📡 Decide the roles of the RPLIDAR C1 and the STP-23L in the obstacle stop
   (see [§5 of the C1 plan](docs/rplidar-c1.md#open-decisions)).
1. 🔧 Secure the CH9102F adapter and loose lidar cables clear of the wheels, then measure
   sensor height and the sensor-face-to-bumper offset.
2. 🔎 Discover the DualSense by identity instead of fixed `eventX`.
3. 📡 Finish the STP-23L characterization: a true no-echo condition, the dark-target range
   limit, and a beam-alignment scan at a second distance. *(Accuracy, beam width, and the
   validity-flag question were settled on September 4.)*
4. 🛑 Add an obstacle stop that vetoes a forward command, with the braking distance at
   30% PWM measured first so the threshold comes from data rather than a guess.
5. 🔌 Run safely without an active SSH session, and at planned startup.
6. 📏 Measure open-loop straight-line tracking: hold forward over a fixed distance with no
   steering correction and record the lateral deviation.
7. 🎚️ Add analog differential mixing for smoother steering.
8. 🧱 Extract the stable logic from `tests/` into a real `src/` control layer.
9. 🔬 Begin Phase 2: read the wheel encoders — starting with encoder output voltage, because
   Raspberry Pi 5 GPIO is not 5 V tolerant. This phase gates any trajectory plot.

## 💡 Engineering Principles

1. **Make it safe before making it fast.**
2. **Verify one subsystem at a time.**
3. **Document what physically happened—not what code merely suggests.**
4. **Keep completed work separate from future plans.**
5. **Preserve every debugging lesson.**
6. **Let the repository mature with the rover.**

---

<a id="chinese"></a>

# 🇨🇳 中文

## ✨ RoverPi 项目简介

**RoverPi** 是一台以 Raspberry Pi 5 为主控的四轮差速机器人小车。整个项目按照可观察、可重复、可验证的小阶段逐步开发：

> **先把移动底盘做得安全可靠，再加入反馈、智能与自主能力。**

这个仓库不只是存放最终代码的地方，也是一份持续成长的工程记录，包含：

- 🔌 已验证的接线方式与电源设计；
- 🧪 单一目的、容易排错的硬件测试程序；
- 📓 中英双语开发日志；
- 📷 制作照片与阶段证据；
- 🧠 调试经验和学习笔记；
- 🧭 从第一次移动走向自主导航的路线图。

> [!IMPORTANT]
> RoverPi 仍在持续开发中。只有经过实体小车测试的功能才会标记为“已验证”；已经写入代码但尚未实测的功能会单独标明，绝不会混在已完成功能中。

## 🎯 当前目标

当前目标是完成一个安全、可靠、可以手动遥控的移动底盘：

```text
DualSense 手柄输入
         ↓
Raspberry Pi 5
         ↓
双通道电机驱动板
         ↓
左侧电机 + 右侧电机
         ↓
前进 · 后退 · 转向 · 停止
```

前进、后退、停止、左右原地转向和断线自动停车都已完成实体测试——并且从 8 月 16 日起，这些验证是在**地面**上完成的，不再只是架空。STP-23L 单点激光测距仪已于 8 月 21 日通过 USB 完成协议解码，8 月 22 日固定朝前安装，9 月 4 日在安装位置完成第一轮受控标定。

这轮标定改变了障碍停车能够如实宣称的内容。光束在 300 mm 处**宽度不超过 2 mm**，在一个合理的刹车距离上只检查**约 1.4% 的车宽**。它每次都能发现墙和关着的门；偏离光轴两厘米的椅子腿、地上的电线、半开门的边缘则完全不会出现。标定同时证明 `confidence` 和零值计数从不变化，因此都无法充当驱动层原本预期使用的有效性标志。移动底盘的下一项里程碑是手柄自动发现和无 SSH 独立运行；传感器的下一项里程碑是制动距离，以及用一个传感器真正会变化的量来构造失效保护。

9 月 10–11 日，一台**思岚 RPLIDAR C1** 360° 扫描激光雷达装到了上层平台车头，并在电机断电状态下完成调试：USB 连接与健康状态已验证；实测 0° 朝车头、角度顺时针增加；两个距离上的测距抽查误差约 ±15 mm 以内。它在障碍停车中的角色、以及 STP-23L 以后怎么处理，都还没有决定。**下次从 [`docs/rplidar-c1.md` 第 1 步](docs/rplidar-c1.md#step-1)开始。**

## 📊 项目状态

**最后更新：2026 年 9 月 11 日**

| 部分 | 状态 | 当前真实情况 |
|---|:---:|---|
| 机械底盘 | ✅ 已完成 | 四轮双层铝合金底盘已组装 |
| 树莓派安装 | ✅ 已完成 | Raspberry Pi 5 与独立 USB 充电宝安装在上层 |
| 电机保护供电 | ✅ 已安装 | 3S LiPo 经过保险丝与总开关为电机侧供电 |
| 驱动 Channel 1 | ✅ 已验证 | 左侧前进、后退、停止，30% PWM |
| 驱动 Channel 2 | ✅ 已验证 | 右侧前进、后退、停止，30% PWM |
| 四轮联动 | ✅ 已验证 | 已完成前进 → 停止 → 后退 → 停止 |
| DualSense 输入 | ✅ 已验证 | 蓝牙、Linux 输入与 Python `evdev` 均已验证 |
| DualSense 驾驶 | ✅ 已验证 | 手柄控制前进、后退、停止与左右原地转向均已实测 |
| 左右转向 | ✅ 已验证 | 8 月 10 日后首次确认；8 月 16 日在地面按主导轴规则重新验证 |
| 手柄自动发现 | ⏳ 待完成 | 当前仍需填写本次连接的 `/dev/input/eventX` |
| 断线安全停车 | ✅ 已验证 | **地面** 30% PWM 行驶中关闭手柄电源，四轮立即停止 |
| 地面行驶 | ✅ 已验证 | 室内木地板，30% PWM，连续约 10 分钟 |
| STP-23L 激光 | ✅ 已安装 | 固定在下层平台车头，朝前（本 README 早先写作上层，2026-09-11 更正）。9 月 10–11 日调试 C1 期间其 USB 转接板**未接入**；以后的角色未定 |
| STP-23L 测距精度 | ✅ 已标定 | 安装位置下，160–300 mm 垂直目标误差在 3 mm 以内（2026-09-04） |
| STP-23L 光束宽度 | ✅ 已测量 | **300 mm 处 ≤ 2 mm。** 在 500 mm 刹车距离上约占 230 mm 车宽的 1.4% |
| STP-23L 有效性字段 | ⚠️ 已证明无用 | 所有试验中 `confidence` 恒为 100、零值恒为 0，包括错了 200 mm 的读数。两者都不能作为障碍停车的判据 |
| RPLIDAR C1 安装 | ✅ 已安装 | 车头垫高板；扫描面高于上层部件。垫高板刚度与水平未检查 |
| RPLIDAR C1 连接 | ✅ 已验证 | CP2102N USB 串口，460800 波特率；固件 1.02、硬件版本 18、健康状态 0 |
| RPLIDAR C1 角度 | ✅ 已测量 | 0° 朝车头，顺时针增加。尚未与实际前进方向核对 |
| RPLIDAR C1 测距 | ⚠️ 已抽查 | 325 与 665 mm 处误差约 ±15 mm 以内；正式的多距离检查待做 |
| 障碍停车 | ⏳ 待完成 | 制动距离、探头到车头偏移、失效保护触发条件、以及用哪个传感器，均未确定 |
| 编码器反馈 | 🗓️ 已规划 | 测量方向、转速、距离与里程 |
| 自主导航 | 🔭 未来阶段 | 移动底盘可靠后再加入 |

### 里程碑轨迹

```mermaid
flowchart LR
    A["完成底盘<br/>✅"] --> B["Channel 1<br/>✅"]
    B --> C["DualSense 输入<br/>✅"]
    C --> D["Channel 2<br/>✅"]
    D --> E["四轮运动<br/>✅"]
    E --> F["手柄前进/后退/停止<br/>✅"]
    F --> G["原地左右转<br/>✅"]
    G --> H["断线安全停车<br/>✅"]
    H --> K["10 分钟地面行驶<br/>✅"]
    K --> L["前向激光已安装<br/>✅"]
    L --> M["激光完成标定<br/>✅"]
    M --> N["360° 雷达调试<br/>✅"]
    N --> I["手柄自动发现<br/>🔨 下一步"]
    I --> J["无 SSH 独立运行<br/>⏳"]

    classDef done fill:#166534,color:#fff,stroke:#22c55e,stroke-width:2px;
    classDef next fill:#92400e,color:#fff,stroke:#f59e0b,stroke-width:2px;
    classDef pending fill:#1f2937,color:#fff,stroke:#64748b,stroke-width:2px;
    class A,B,C,D,E,F,G,H,K,L,M,N done;
    class I next;
    class J pending;
```

## 🧩 系统架构

```mermaid
flowchart LR
    subgraph INPUT["人工输入"]
        DS["🎮 PS5 DualSense"]
    end

    subgraph COMPUTE["计算与控制"]
        PI["🍓 Raspberry Pi 5<br/>Python + evdev + gpiozero"]
        USB["🔋 独立 USB 充电宝"]
    end

    subgraph DRIVE["电机供电与驱动"]
        LIPO["🔋 3S LiPo<br/>11.1 V · 5200 mAh"]
        FUSE["🛡️ 保险丝"]
        SWITCH["⏻ 总电源开关"]
        DRIVER["⚡ 双通道电机驱动板"]
    end

    subgraph MOTION["运动机构"]
        LEFT["◀ 左侧两个电机"]
        RIGHT["右侧两个电机 ▶"]
    end

    subgraph SENSING["感知"]
        LIDAR["STP-23L<br/>单点激光"]
        SERIAL["CH9102F<br/>USB 转串口"]
        C1["RPLIDAR C1<br/>360° 扫描激光雷达"]
        CP["CP2102N<br/>USB 转串口"]
    end

    DS -->|"蓝牙 / evdev"| PI
    USB --> PI
    PI -->|"PWM + 方向信号"| DRIVER
    LIPO --> FUSE --> SWITCH --> DRIVER
    DRIVER -->|"Channel 1"| LEFT
    DRIVER -->|"Channel 2"| RIGHT
    LEFT -. "编码器 A/B · 未来" .-> PI
    RIGHT -. "编码器 A/B · 未来" .-> PI
    LIDAR --> SERIAL -.->|"USB 串口 · 09-10/11 未接入"| PI
    C1 --> CP -->|"USB 串口 · 460800"| PI
```

> [!CAUTION]
> 绝对不能把 11.1 V LiPo 直接连接到 Raspberry Pi。树莓派与电机侧使用独立的正极供电区域，并保持已经验证的信号参考地连接。新电机测试前必须架空轮子，并确保总电源开关触手可及。

## 🔩 核心硬件

| 元件 | 规格 | 用途 |
|---|---|---|
| 主控 | Raspberry Pi 5 | 电机命令与未来机器人软件 |
| 底盘 | 305 × 230 mm 双层铝合金四驱底盘 | 机械平台 |
| 电机 | 4 × 12 V、320 RPM 编码器直流减速电机 | 四轮驱动 |
| 减速比 | 30:1 | 平衡速度和扭矩 |
| 编码器 | 电机集成 AB 相正交编码器 | 未来轮速反馈与里程计 |
| 车轮 | 4 × 65 mm 高摩擦轮胎 | 接触地面并提供抓地力 |
| 电机驱动 | WHEELTEC MOS 大电流双通道驱动板 | 将控制信号转换为电机功率 |
| 电机电池 | G-Tech 3S LiPo，11.1 V，5200 mAh，50C | 电机侧动力电源 |
| 树莓派电源 | 独立 USB 充电宝 | 为 Raspberry Pi 单独供电 |
| 安全硬件 | 串联保险丝 + 总开关 | 电机电源保护与实体断电 |
| 遥控器 | PS5 DualSense | 通过蓝牙提供手动驾驶输入 |
| 前向测距 | LDROBOT STP-23L，0.07–7.5 m，120 Hz | 固定单束测距；验证后作为障碍停车输入 |
| 激光接口 | CH9102F USB 转串口模块 | 不占用树莓派 GPIO UART 读取激光数据 |
| 360° 扫描激光雷达 | 思岚 RPLIDAR C1，0.05–12 m，典型 10 Hz（厂商数据） | 车身周围整个平面的测距；角色评估中 |
| C1 接口 | CP2102N USB 转串口模块，460800 波特率 | 通过树莓派 USB 口读取并供电 |

详细资料请查看[硬件说明](docs/hardware.md)和[物料清单](hardware/bom.md)。

## ⚙️ 已验证电机控制

所有 GPIO 均采用 **BCM 编号**。

| 位置 | 驱动通道 | PWM | 方向 A | 方向 B | 小车前进极性 |
|---|---|---:|---:|---:|---|
| 左侧电机 | Channel 1 | GPIO12 | GPIO23 | GPIO24 | `INA1 off` · `INB1 on` |
| 右侧电机 | Channel 2 | GPIO13 | GPIO5 | GPIO6 | `INA2 on` · `INB2 off` |

<a id="pi-driver-wiring-zh"></a>

### 🔌 树莓派 → 驱动板接线（10 根杜邦线）

控制线一旦拔下来，按这里插回去。驱动板的控制接口是 **2 × 5，10 个针全部用上**：每一排是一个通道的 `V`、`P`、`A`、`B`、`G`。

> [!CAUTION]
> **碰排针之前先全部断电：** 关闭电机总开关（或拔掉 LiPo），树莓派关机并拔掉电源。`V` 是驱动板隔离控制侧的 **3.3 V** 供电，接 1 号和 17 号针，**绝不能**接 2、4 号的 5 V 针。

<table>
  <tr>
    <th align="center">驱动板排</th>
    <th align="center">丝印</th>
    <th align="left">信号</th>
    <th align="center">树莓派物理针脚</th>
    <th align="center">BCM / 电源</th>
    <th align="center">所在排</th>
  </tr>
  <tr>
    <td rowspan="5" align="center">🟦<br><b>下排</b><br><sub>Channel 1<br>左侧电机</sub></td>
    <td align="center"><code>V</code></td>
    <td>逻辑供电</td>
    <td align="center"><kbd>17</kbd></td>
    <td align="center">3.3 V</td>
    <td align="center">内排</td>
  </tr>
  <tr>
    <td align="center"><code>P1</code></td>
    <td>速度 · PWM</td>
    <td align="center"><kbd>32</kbd></td>
    <td align="center">GPIO12</td>
    <td align="center">外排</td>
  </tr>
  <tr>
    <td align="center"><code>A1</code></td>
    <td>方向 A</td>
    <td align="center"><kbd>16</kbd></td>
    <td align="center">GPIO23</td>
    <td align="center">外排</td>
  </tr>
  <tr>
    <td align="center"><code>B1</code></td>
    <td>方向 B</td>
    <td align="center"><kbd>18</kbd></td>
    <td align="center">GPIO24</td>
    <td align="center">外排</td>
  </tr>
  <tr>
    <td align="center"><code>G</code></td>
    <td>参考地</td>
    <td align="center"><kbd>34</kbd></td>
    <td align="center">GND</td>
    <td align="center">外排</td>
  </tr>
  <tr>
    <td rowspan="5" align="center">🟧<br><b>上排</b><br><sub>Channel 2<br>右侧电机</sub></td>
    <td align="center"><code>V</code></td>
    <td>逻辑供电</td>
    <td align="center"><kbd>1</kbd></td>
    <td align="center">3.3 V</td>
    <td align="center">内排</td>
  </tr>
  <tr>
    <td align="center"><code>P2</code></td>
    <td>速度 · PWM</td>
    <td align="center"><kbd>33</kbd></td>
    <td align="center">GPIO13</td>
    <td align="center">内排</td>
  </tr>
  <tr>
    <td align="center"><code>A2</code></td>
    <td>方向 A</td>
    <td align="center"><kbd>29</kbd></td>
    <td align="center">GPIO5</td>
    <td align="center">内排</td>
  </tr>
  <tr>
    <td align="center"><code>B2</code></td>
    <td>方向 B</td>
    <td align="center"><kbd>31</kbd></td>
    <td align="center">GPIO6</td>
    <td align="center">内排</td>
  </tr>
  <tr>
    <td align="center"><code>G</code></td>
    <td>参考地</td>
    <td align="center"><kbd>39</kbd></td>
    <td align="center">GND</td>
    <td align="center">内排</td>
  </tr>
</table>

> [!NOTE]
> **2026-09-12 更正。** 从 8 月 10 日到今天，本仓库只记了 7 根线——6 根信号加 1 根地。实际控制接口是 2 × 5，10 个针全部接线。6 根信号行未改动，仍与 8 月 10 日的验证和 [`tests/rover_pins.py`](tests/rover_pins.py) 一致；新增的 4 行 `V` 与 `G` 来自当初插线那次的记录，3.3 V 供电尚未用万用表复核。8 月 7–8 日的日志里曾把"确认驱动板逻辑电平与信号地要求"列为待办，这一条一直没有收尾。

#### 这些针在 40 针排针上的位置

1 号针在排针**远离 USB 口和网口**的那一端，背面焊盘是方形的。奇数针是靠里的内排，偶数针沿着板子边缘排列。想在树莓派上确认，可以运行 `pinout`。

<table>
  <tr><th colspan="4" align="center">▲ 1 号针一端 · 远离 USB 口</th></tr>
  <tr><th align="right">内排 · 奇数</th><th align="center">针</th><th align="center">针</th><th align="left">外排 · 板边 · 偶数</th></tr>
  <tr><td align="right">🟧 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>1</kbd></td><td align="center">2</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO2</sub></td><td align="center"><sub>3</sub></td><td align="center">4</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO3</sub></td><td align="center"><sub>5</sub></td><td align="center"><sub>6</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO4</sub></td><td align="center"><sub>7</sub></td><td align="center"><sub>8</sub></td><td><sub>GPIO14</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>9</sub></td><td align="center"><sub>10</sub></td><td><sub>GPIO15</sub></td></tr>
  <tr><td align="right"><sub>GPIO17</sub></td><td align="center"><sub>11</sub></td><td align="center"><sub>12</sub></td><td><sub>GPIO18</sub></td></tr>
  <tr><td align="right"><sub>GPIO27</sub></td><td align="center"><sub>13</sub></td><td align="center"><sub>14</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO22</sub></td><td align="center"><sub>15</sub></td><td align="center"><kbd>16</kbd></td><td>🟦 <b>A1</b> <sub>GPIO23</sub></td></tr>
  <tr><td align="right">🟦 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>17</kbd></td><td align="center"><kbd>18</kbd></td><td>🟦 <b>B1</b> <sub>GPIO24</sub></td></tr>
  <tr><td align="right"><sub>GPIO10</sub></td><td align="center"><sub>19</sub></td><td align="center"><sub>20</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO9</sub></td><td align="center"><sub>21</sub></td><td align="center"><sub>22</sub></td><td><sub>GPIO25</sub></td></tr>
  <tr><td align="right"><sub>GPIO11</sub></td><td align="center"><sub>23</sub></td><td align="center"><sub>24</sub></td><td><sub>GPIO8</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>25</sub></td><td align="center"><sub>26</sub></td><td><sub>GPIO7</sub></td></tr>
  <tr><td align="right"><sub>GPIO0</sub></td><td align="center"><sub>27</sub></td><td align="center"><sub>28</sub></td><td><sub>GPIO1</sub></td></tr>
  <tr><td align="right"><sub>GPIO5</sub> <b>A2</b> 🟧</td><td align="center"><kbd>29</kbd></td><td align="center"><sub>30</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO6</sub> <b>B2</b> 🟧</td><td align="center"><kbd>31</kbd></td><td align="center"><kbd>32</kbd></td><td>🟦 <b>P1</b> <sub>GPIO12</sub></td></tr>
  <tr><td align="right"><sub>GPIO13</sub> <b>P2</b> 🟧</td><td align="center"><kbd>33</kbd></td><td align="center"><kbd>34</kbd></td><td>🟦 <b>G</b> <sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO19</sub></td><td align="center"><sub>35</sub></td><td align="center"><sub>36</sub></td><td><sub>GPIO16</sub></td></tr>
  <tr><td align="right"><sub>GPIO26</sub></td><td align="center"><sub>37</sub></td><td align="center"><sub>38</sub></td><td><sub>GPIO20</sub></td></tr>
  <tr><td align="right"><sub>GND</sub> <b>G</b> 🟧</td><td align="center"><kbd>39</kbd></td><td align="center"><sub>40</sub></td><td><sub>GPIO21</sub></td></tr>
  <tr><th colspan="4" align="center">▼ USB 口与网口一端</th></tr>
</table>

> [!TIP]
> **好记的规律：** 🟧 **Channel 2 全部在内排**——**1 · 29 · 31 · 33 · 39** 依次是 **V · A2 · B2 · P2 · G**，即内排的两端加中间连着的三根。🟦 **Channel 1 在外排**——**16 · 18 · 32 · 34** 依次是 **A1 · B1 · P1 · G**；它的 **V** 在内排 **17** 号，正对着 B1。

#### 插完之后

1. 数一数，**正好 10 根**线；用到的电源针只有 1 号和 17 号（3.3 V），2、4 号的 5 V 针不接，两块板子上也不接其他针。
2. 四轮架空，上电后运行 `tests/test_motor_channel1.py`——**左侧**应朝小车前进方向转 1 秒。
3. 运行 `tests/test_motor_channel2.py`——**右侧**应朝小车前进方向转。
4. 运行 `tests/test_all_motors.py`——四轮依次前进、停止、后退、停止。

| 现象 | 最可能的原因 |
|---|---|
| 动的是另一侧 | Channel 1 与 Channel 2 的线整组插反 |
| 侧别对，方向反 | 该通道的 `A`、`B` 两根线插反 |
| 完全不动，也没有声音 | 某根 `V` 或 `G` 松了（1、17、34、39 号针），或电机供电回路断开——参见[保险丝座松动](notes/debugging/loose-fuse-holder.md) |

仓库从未记录每根线的颜色，请按驱动板上印的标签对应，不要按颜色。排针图中未使用的针脚按树莓派标准 40 针布局标注。

### 运动真值表

| 命令 | 左侧 | 右侧 | 实测状态 |
|---|---|---|:---:|
| ⏹️ 停止 | 方向输入关闭，PWM 为 0 | 方向输入关闭，PWM 为 0 | ✅ 已验证 |
| ⬆️ 前进 | 前进 | 前进 | ✅ 已验证 |
| ⬇️ 后退 | 后退 | 后退 | ✅ 已验证 |
| ↪️ 原地左转 | 后退 | 前进 | ✅ 已验证 |
| ↩️ 原地右转 | 前进 | 后退 | ✅ 已验证 |

左右电机在底盘上的安装方向相反，所以小车前进时两路驱动需要相反的电气方向输入。仓库记录的是实体测试确认过的引脚状态，而不是依赖通用库函数名称来猜测方向。

完整 BCM/物理针脚、接线和安全边界请查看 [`docs/wiring.md`](docs/wiring.md)。

## 🎮 DualSense 控制

PS5 DualSense 通过蓝牙连接，并由 Python `evdev` 读取输入。

### 左摇杆实测数值

| 读取方式 | 左 / 前 | 中心 | 右 / 后 |
|---|---:|---:|---:|
| `evdev ABS_X` | 左 ≈ `0` | ≈ `128` | 右 ≈ `255` |
| `evdev ABS_Y` | 前 ≈ `0` | ≈ `128` | 后 ≈ `255` |
| `jstest` Y | 前 `-32767` | `0` | 后 `+32767` |

> [!NOTE]
> `jstest` 与 Python `evdev` 使用不同的数值表示方式，不能混用正负方向和阈值。

Linux 会动态分配 `/dev/input/eventX`。`event11` 只在某一次实测连接中有效，并不是永久手柄路径。详细连接步骤和排错经验请查看[设置说明](docs/setup.md)与[DualSense 调试笔记](notes/debugging/dualsense-input.md)。

## 🧪 测试代码

`tests/` 保存单一目的、容易理解和排错的硬件验证脚本。每个 Python 文件都包含教学式注释，说明下一行或下一组代码的作用。

原本被复制到 7 个测试文件里的引脚定义和手柄常量，现在集中在两个共享模块：

| 模块 | 内容 |
|---|---|
| `rover_pins.py` | 已验证的 BCM 引脚映射、方向极性、30% 测试速度与运动命令 |
| `rover_input.py` | DualSense 设备路径、实测 `0..255` 标定、统一死区与读取循环 |

| 测试文件 | 作用 | 状态 |
|---|---|:---:|
| `test_gamepad_input.py` | 只读取摇杆方向，不驱动电机 | ✅ 已验证 |
| `test_motor_channel1.py` | 左侧电机短暂前进 | ✅ 已验证 |
| `test_gamepad_motor_left.py` | DualSense Y 轴控制左侧 | ✅ 已验证 |
| `test_motor_channel2.py` | 右侧电机短暂前进 | ✅ 已验证 |
| `test_motor_channel2_backward.py` | 右侧电机短暂后退 | ✅ 已验证 |
| `test_all_motors.py` | 四轮前进/停止/后退流程 | ✅ 已验证 |
| `test_gamepad_all_motors.py` | 左摇杆控制全部四轮 | ✅ 已验证 |

> [!NOTE]
> 除 `test_gamepad_motor_left.py` 外，上表每一项都已在 8 月 16 日安全改动（统一死区、
> 主导轴规则、换向保护、断线看门狗）之后于实车上重新确认。那一项仍沿用 8 月 10 日的
> 结果，死区放宽后未再重跑。其中只有 `test_gamepad_all_motors.py` 是在**地面**上运行的，
> 其余均为四轮架空。详见 [`tests/README.md`](tests/README.md)。

> [!WARNING]
> 这些是手动硬件测试，不是普通自动单元测试。运行前必须阅读 [`tests/README.md`](tests/README.md)、架空四轮、确认当前手柄 event 路径并检查所有接线。

## 🔍 验证边界

### ✅ 已完成实体测试

- Channel 1 左侧前进、后退和停止；
- Channel 2 右侧前进、后退和停止；
- 30% PWM 四轮前进 → 停止 → 后退 → 停止；
- DualSense 控制四轮前进、后退和停止；
- 原地左转：左侧后退 + 右侧前进；
- 原地右转：左侧前进 + 右侧后退；
- 预演脚本与驾驶脚本共用同一个 35 计数死区；
- 主导轴规则：偏前推就前进，偏横推就转向，斜推不再误触发；
- 每次换向前先把两路 PWM 归零并等待 50 毫秒；
- **手柄断线自动停车**：行驶中关闭手柄电源，四轮立即停止；
- 重构后的脚本复现了重构前验证过的全部动作；
- **连续约 10 分钟地面行驶**：室内木地板、30% PWM，使用 `test_gamepad_all_motors.py`，
  前进、后退、停止与左右原地转在地面上的表现与架空一致；
- **地面摩擦下的原地转向**：小车在木地板上能干脆地原地旋转，没有出现四轮滑移底盘常见的卡滞；
- **地面状态下的断线安全停车**：小车承载自身重量行进中断线，而非架空空转；
- **安装位置下的 STP-23L 垂直测距精度**：300 mm 读到 298 mm，160 mm 读到 163 mm，
  共 12 次带标注采集，帧率 10 Hz，丢弃字节为 0；
- **STP-23L 光束宽度**：遮挡扫描测得 300 mm 处 ≤ 2 mm，发散角 ≤ 0.4°；
- **RPLIDAR C1 连接与健康状态**：识别为 CP2102N `10c4:ea60`，设备 `/dev/ttyUSB0`，无需 `sudo`，
  官方 SDK 演示程序报告健康状态 0；
- **RPLIDAR C1 角度约定**：放书与不放书紧挨着采集，显示 0° 朝车头；书放左侧时出现在约 250°，
  所以角度顺时针增加；
- **RPLIDAR C1 测距抽查**：325 mm 与 665 mm 两个垂直目标，误差都在约 ±15 mm 以内。

### 🔦 已测量，并且限制了设计

激光光束是一根针。在 500 mm 的刹车距离上，它大约 3 mm 宽，而底盘宽 230 mm——
**它检查的宽度约占小车必须通过的宽度的 1.4%**。

墙和关着的门每次都能发现。偏离光轴两厘米的椅子腿、地上的电线、半开门的边缘、人的脚，
则完全不会出现。这不是缺陷，这就是固定单点测距的本来面目。但因此第 1 阶段的功能必须
描述为**对正前方的墙面停车**，绝不能描述为"障碍探测"。危险的不是这个覆盖率，而是
**以为覆盖率比这高**。

另外，`confidence` 与零值计数已被证明是死的：在错了 200 mm 以上的读数中两者依然不变。
**它们都不能充当有效性标志**，而这正是障碍停车原本预期使用的机制。

### ⏳ 尚未实现

- 自动发现 DualSense 主输入设备；
- 输入超时停车（摇杆保持不动时手柄不发事件，需要单独实测确认）；
- 模拟差速混合与平滑转向；
- 正式开机启动和无 SSH 独立运行；
- 自己写的 RPLIDAR C1 读取程序——目前所有 C1 数据都来自 SDK 演示程序 `ultra_simple`。

### ⚠️ 观察到但尚未测量

地面行驶过程中没有发现跑偏，但全程有人在打方向，也就是说闭环是由操作者完成的。因此
**不能**据此认定开环直线性良好：需要一次固定距离、命令保持前进、不做任何修正的实测，
并真正测量横向偏移量。

## 🗂️ 仓库结构

```text
RoverPi/
├── README.md                         # 项目主页 / 中英双语概览
├── LICENSE                           # MIT，仅覆盖软件与文档
├── requirements.txt                  # gpiozero、evdev、lgpio
├── tests/                            # 单项硬件验证脚本
│   ├── README.md                     # 安全说明、顺序与验证状态
│   ├── rover_pins.py                 # 已验证引脚映射、极性与运动命令
│   ├── rover_input.py                # DualSense 标定与读取循环
│   └── test_*.py                     # 带教学注释的 Python 测试
├── docs/
│   ├── devlog/                       # 中英双语阶段日志
│   ├── hardware.md                   # 物理布局和供电区域
│   ├── wiring.md                     # 已验证 GPIO 与极性
│   ├── setup.md                      # 树莓派、手柄与 C1 设置
│   ├── lidar-protocol.md             # STP-23L 帧格式
│   ├── lidar-characterization.md     # STP-23L 试验计划
│   ├── rplidar-c1.md                 # C1 已确认事实与分步计划
│   └── roadmap.md                    # 详细阶段清单
├── hardware/
│   └── bom.md                        # 物料清单
├── notes/
│   └── debugging/                    # 问题、原因、解决方案与经验
└── photos/                           # 按日期和里程碑保存的照片
```

等转向、设备自动发现和安全停止足够稳定后，再把控制逻辑提取为正式 `src/` 运行模块，避免过早把实验代码包装成生产代码。

## 🧭 开发路线图

```mermaid
flowchart LR
    P0["阶段 0<br/>机械组装<br/>✅"] --> P1["阶段 1<br/>基础移动<br/>🔨"]
    P1 --> P2["阶段 2<br/>编码器反馈"]
    P2 --> P3["阶段 3<br/>闭环控制"]
    P3 --> P4["阶段 4<br/>传感器"]
    P4 --> P5["阶段 5<br/>计算机视觉"]
    P5 --> P6["阶段 6<br/>ROS 2"]
    P6 --> P7["阶段 7<br/>自主导航"]

    classDef done fill:#166534,color:#fff,stroke:#22c55e;
    classDef active fill:#92400e,color:#fff,stroke:#f59e0b;
    classDef future fill:#1f2937,color:#e5e7eb,stroke:#64748b;
    class P0 done;
    class P1 active;
    class P2,P3,P4,P5,P6,P7 future;
```

| 阶段 | 重点 | 状态 |
|---:|---|:---:|
| 0 | 机械组装 | ✅ 已完成 |
| 1 | 基础移动、手动控制与安全 | 🔨 进行中 |
| 2 | 正交编码器反馈 | 🗓️ 已规划 |
| 3 | PID 轮速控制与里程计 | 🗓️ 已规划 |
| 4 | 测距传感器与 IMU | 🔭 未来 |
| 5 | 摄像头与计算机视觉 | 🔭 未来 |
| 6 | ROS 2 软件架构 | 🔭 未来 |
| 7 | 定位、SLAM、规划与自主导航 | 🔭 未来 |

每个阶段的详细完成条件记录在 [`docs/roadmap.md`](docs/roadmap.md)。

## 🧠 配套仓库——RoverSpine

这台车上的每一块电路板都是买来的成品，而它拥有的每一个安全机制都活在 Python 里。
问题出在后面这一点：死区规则、换向前的断电保护、手柄断线看门狗，全都经过实测验证、
也都写得很好，但**它们在 Pi 死机的那一刻同时消失**——而在那一刻，最后一个 PWM 值
仍然挂在引脚上，车会继续往前开。

[**RoverSpine**](https://github.com/AndyChen227/RoverSpine) 是回答这个问题的独立
仓库：用大约十二个月，从完全没有 PCB 经验开始，自己设计这台车的电子系统。Pi 仍然是
大脑，那些板子是脊髓——而脊髓的意义就在于，**反射弧不经过大脑**：心跳看门狗、急停
按钮、过流保护，每一个都是大脑不在了也必须发生的动作。

两个仓库按一条规矩分工：

> **关于车的事实住在这里，关于板子的事实住在 RoverSpine。**

编码器的 PPR 和输出电平是**这台车上电机的事实**，所以在这边测量和记录，RoverSpine
只把它当作设计输入来引用。某块板为什么改到 B 版、它的输出纹波是多少，是**板子的
事实**，住在那边。

| RoverSpine 阶段 | 对这台车的改动 | 与本路线图的交汇 |
|:---:|---|---|
| 1 | 增加状态指示灯，不用终端也能看到车的状态 | 第 1 阶段——"脱离 SSH 独立运行" |
| 2 | 用带锁扣的连接器替换 10 根杜邦控制线，并接入编码器输入 | 第 2 阶段 |
| 3 | 增加硬件看门狗、正交解码、电池监测与急停；同时淘汰 CH9102F 转接板 | 第 1、2 阶段 |
| 4 | 用 5V 稳压替换充电宝 | — |
| 5 | 替换 WHEELTEC 驱动板，并增加单轮电流采样 | 第 3 阶段——PID 与堵转检测 |

目前那边还没有打样过任何板子。在**这台车上**验证通过之前，那条线的任何结果都不会
写进本文档——和本 README 里其他所有内容适用同一条规矩。

## 📓 最新开发日志

### 2026 年 9 月 10–11 日——车上有了 360° 激光雷达

一台思岚 RPLIDAR C1 装到了车头的垫高板上，并在电机断电状态下完成调试。官方 SDK 在 Pi 上编译通过，
设备报告健康状态 0；放书与不放书紧挨着采集，确定 0° 朝车头、角度顺时针增加。两个垂直目标的读数误差
约 ±15 mm 以内。

本次也撤回了自己的一个判断：连续两次采集都出现的回波被当成固定物体，第三次却消失了。另外，这次购买
发生在固定单束障碍停车于地面跑通之前，而路线图原本把它设为做任何扫描决定的前提——如实记录，不做抹平。

➡️ **[阅读完整中英双语调试日志](docs/devlog/2026-09-10-11-rplidar-c1-bringup.md)** · [C1 事实与分步计划](docs/rplidar-c1.md) · [被撤回的判断](notes/debugging/c1-baseline-drifted-between-captures.md) · [安装照片](photos/2026-09-11-rplidar-c1-mount/)

### 2026 年 9 月 4 日——安装后的激光能看见什么、看不见什么

在安装位置完成 12 次带标注采集。近距精度良好（300 mm 读到 298 mm），这把台面测试中
那个可疑的 +72 mm 结果判定为参考距离量错，而不是模组非线性。两个原本预期供驱动层使用的
字段被证明是死的：所有试验中 `confidence` 恒为 100、零值计数恒为 0，包括那些错了
200 mm 以上的读数。

真正重要的结果是光束宽度。遮挡扫描测得**300 mm 处 ≤ 2 mm**，也就是说传感器检查的宽度
只占**小车必须通过的宽度的约 1.4%**。本次还得出过一条斜面误差曲线，随后被撤回——后续
试验显示误差在角度不变时变了号，那来自瞄准点的不确定性，不是模组特性。

➡️ **[阅读完整中英双语标定日志](docs/devlog/2026-09-04-lidar-characterization.md)** · [被撤回结论的完整记录](notes/debugging/tilt-error-was-aim-point-error.md) · [试验计划与方法](docs/lidar-characterization.md)

## 🚀 接下来要做什么

**下次调试：** 从 [`docs/rplidar-c1.md` 第 1 步](docs/rplidar-c1.md#step-1)继续 RPLIDAR C1 计划——
机械检查、几何尺寸、前进方向核对、正式测距、供电余量、端口发现，然后写自己的读取程序。下面是第 1 阶段更大范围的待办。

0. 📡 决定 RPLIDAR C1 与 STP-23L 在障碍停车中各自的角色（见 [C1 计划第 5 节](docs/rplidar-c1.md#open-decisions)）。
1. 🔧 把 CH9102F 转接模块与松散激光线束固定好并远离车轮，再测量传感器高度和探头面到车头的偏移量。
2. 🔎 根据设备身份自动寻找 DualSense，不再写死 `eventX`。
3. 📡 完成 STP-23L 剩余标定：真正的无回波条件、深色目标量程上限、以及在第二个距离上
   做光束指向扫描。*（精度、光束宽度与有效性字段问题已于 9 月 4 日解决。）*
4. 🛑 加入否决前进命令的障碍停车，先测出 30% PWM 下的制动距离，让阈值来自数据而不是猜测。
5. 🔌 验证无 SSH 连接和开机自启动时也能安全独立运行。
6. 📏 实测开环直线性：固定距离内保持前进命令、不做任何修正，记录横向偏移。
7. 🎚️ 加入模拟差速混合，实现更平滑的转向。
8. 🧱 把 `tests/` 里稳定的逻辑提取成正式的 `src/` 控制层。
9. 🔬 进入第 2 阶段：读取轮式编码器——先确认编码器输出电压，因为 Raspberry Pi 5 的
   GPIO 不耐 5 V。本阶段是轨迹图的前置条件。

## 💡 工程原则

1. **先保证安全，再追求速度。**
2. **每次只验证一个子系统。**
3. **记录实体硬件真正发生的结果，而不是代码看起来应该发生的结果。**
4. **明确区分已经完成的功能与未来计划。**
5. **保存每一次调试学到的经验。**
6. **让仓库和 Rover 一起成长。**

---

<div align="center">

## 🚗 Build · Test · Learn · Improve · Repeat
## 制作 · 测试 · 学习 · 改进 · 再出发

**RoverPi — from first wheel movement to autonomous exploration.**

**RoverPi——从车轮第一次转动，走向自主探索。**

</div>

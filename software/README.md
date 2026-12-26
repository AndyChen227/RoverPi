<!-- software/: Python programs that run on the car -->

<p align="right"><a href="README.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › 💻 Software</sub>

# 💻 Software

These are the Python programs that run on the car's Raspberry Pi. Each one is small and checks one thing, so a problem is easy to locate.

```mermaid
flowchart LR
    PAD["🎮 PS5 controller"] --> D["<b>driving/</b><br/>decides the movement"] --> W["🛞 Motors and wheels"]
    LAS["📏 Front laser sensor"] --> LI["<b>lidar/</b><br/>works out the distance"] --> SCR["🖥️ Screen and test table"]
    LI -.->|"next goal: stop before a wall"| D
```

| | Folder | In plain words | Moves the wheels? |
| :-: | --- | --- | :-: |
| 🎮 | [`driving/`](driving/README.md) | Turn the motors, read the PS5 controller, drive the car | Yes |
| 📡 | [`lidar/`](lidar/README.md) | Read the front laser distance sensor | No |

The file names in `driving/` start with `test_` because each program is a **hands-on hardware check**. They are not automatic software tests: a person runs them and watches the car.

## ▶️ Running a program

On the Raspberry Pi, from the top folder of this repository:

```bash
pip install -r software/requirements.txt         # once
python3 software/driving/test_gamepad_input.py   # example: only prints what the stick says
```

[Setup](../docs/setup.md) explains how to connect the controller first.

<a id="safety"></a>

## ⚠️ Before any program that moves the wheels

1. Compare the wiring with the [wiring page](../hardware/wiring.md).
2. Check the battery, fuse, switch and cables.
3. Lift all four wheels off the ground, away from people and cables.
4. Keep the main power switch within reach. Ctrl+C stops the program, but only the switch really cuts the power.
5. Leave the speed at 30%.

## 📏 How the code is organized

- **Every fact lives in one place.** Pin numbers are only in `rover_pins.py`, controller settings only in `rover_input.py`, and the laser data format in `rover_lidar.py`. (Two early laser scripts, `lidar_frame_probe.py` and `lidar_live.py`, still carry their own copy.)
- **Nothing decides "there is an obstacle" yet.** That needs measurements I have not made, such as the braking distance.
- **There is no program for the 360° scanner yet.** It was tested with the manufacturer's demo; see the [RPLIDAR C1 notes](../docs/sensors/rplidar-c1.md).

`requirements.txt` lists the extra Python packages these programs need.

<p align="right"><a href="setup.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › [🧭 Docs](README.md) › 🛠️ Setup</sub>

# 🛠️ Setup

What to do on the Raspberry Pi before running the [programs](../software/README.md).

## 📦 1. Install the Python packages

```bash
pip install -r software/requirements.txt
```

On Raspberry Pi OS, the system packages also work: `sudo apt install python3-gpiozero python3-evdev python3-lgpio python3-serial joystick`.

## 🎮 2. Connect the PS5 controller

1. Hold **Create + PS** until the light flashes quickly.
2. Run `bluetoothctl`, then type these one after another:

```text
power on
agent on
default-agent
devices                        ← find "DualSense" and copy its address
pair <controller-address>      ← only the first time
trust <controller-address>
connect <controller-address>
info <controller-address>      ← should say Paired, Trusted and Connected: yes
```

3. Leave with `exit`.

<a id="controller-address"></a>

## 🔎 3. Tell the program where the controller is

```bash
cat /proc/bus/input/devices | grep -A 8 "DualSense Wireless Controller"
```

Find the entry whose line contains both `js0` and `eventX`, for example `event11`. The controller also shows up as a motion sensor and a touchpad; those are the wrong ones.

Write that number into `GAMEPAD` in [`rover_input.py`](../software/driving/rover_input.py). **It can change after every reconnect or restart**, so check it again each time.

Test it without moving a wheel:

```bash
python3 software/driving/test_gamepad_input.py
```

> [!NOTE]
> The tool `jstest` shows the same stick with different numbers (−32767 to 32767 instead of 0 to 255). Do not mix the two. [Why this matters](journal/pitfalls/dualsense-input.md)

## 📡 4. Connect the 360° scanner (optional)

The motor power can stay off. The manufacturer's demo program is enough for a first look:

```bash
lsusb                              # should list 10c4:ea60 Silicon Labs CP210x
ls -l /dev/serial/by-id/           # shows the port, usually ttyUSB0
groups                             # must include dialout

cd ~ && git clone https://github.com/Slamtec/rplidar_sdk.git
cd rplidar_sdk && make -j4

# record 5 seconds into a file
timeout -s INT 5 ./output/Linux/Release/ultra_simple --channel --serial /dev/ttyUSB0 460800 > ~/c1_capture.txt
head -n 7 ~/c1_capture.txt         # should show health status 0
```

Always send the output to a file, because thousands of lines per second would flood the screen. More in the [RPLIDAR C1 notes](sensors/rplidar-c1.md).

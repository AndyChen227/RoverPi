<p align="right"><a href="setup.md"><img src="assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🧭 文档](README.zh.md) › 🛠️ 设置说明</sub>

# 🛠️ 设置说明

运行[程序](../software/README.zh.md)之前，需要在树莓派上做的事。

## 📦 1. 安装 Python 软件包

```bash
pip install -r software/requirements.txt
```

在 Raspberry Pi OS 上也可以用系统软件包：`sudo apt install python3-gpiozero python3-evdev python3-lgpio python3-serial joystick`。

## 🎮 2. 连接 PS5 手柄

1. 按住 **Create + PS**，直到灯快速闪烁。
2. 运行 `bluetoothctl`，然后依次输入：

```text
power on
agent on
default-agent
devices                 ← 找到 "DualSense"，复制它的地址
pair <手柄地址>          ← 只有第一次需要
trust <手柄地址>
connect <手柄地址>
info <手柄地址>          ← Paired、Trusted、Connected 都应该是 yes
```

3. 输入 `exit` 退出。

<a id="controller-address"></a>

## 🔎 3. 告诉程序手柄在哪里

```bash
cat /proc/bus/input/devices | grep -A 8 "DualSense Wireless Controller"
```

找到同时包含 `js0` 和 `eventX` 的那一项，比如 `event11`。手柄还会显示成运动传感器和触摸板，那两项不是我们要的。

把这个编号填进 [`rover_input.py`](../software/driving/rover_input.py) 的 `GAMEPAD`。**每次重新连接或重启后它都可能变**，所以每次都要再查一遍。

不动轮子先测试：

```bash
python3 software/driving/test_gamepad_input.py
```

> [!NOTE]
> 工具 `jstest` 显示同一个摇杆时用的是另一套数字（−32767 到 32767，而不是 0 到 255），两者不要混用。[为什么重要](journal/pitfalls/dualsense-input.zh.md)

## 📡 4. 连接 360° 激光雷达（可选）

电机电源可以保持关闭。第一次看效果，用厂家的演示程序就够了：

```bash
lsusb                              # 应该有 10c4:ea60 Silicon Labs CP210x
ls -l /dev/serial/by-id/           # 显示端口，通常是 ttyUSB0
groups                             # 必须包含 dialout

cd ~ && git clone https://github.com/Slamtec/rplidar_sdk.git
cd rplidar_sdk && make -j4

# 录 5 秒，存进文件
timeout -s INT 5 ./output/Linux/Release/ultra_simple --channel --serial /dev/ttyUSB0 460800 > ~/c1_capture.txt
head -n 7 ~/c1_capture.txt         # 健康状态应该是 0
```

输出一定要存进文件，否则每秒几千行会把屏幕刷满。更多内容见 [RPLIDAR C1 资料](sensors/rplidar-c1.zh.md)。

# Setup Notes / 设置说明

## Required Python packages

The current tests use `gpiozero` for GPIO output and `evdev` for DualSense input. The Linux joystick tools provide `jstest` for independent controller inspection.

## Reconnect the DualSense / 重新连接 DualSense

1. Put the controller into pairing/connection mode if necessary.
2. Start `bluetoothctl`.
3. Run `power on`, `agent on`, and `default-agent`.
4. Use `devices` or `paired-devices` to find the controller without publishing a private MAC address in this repository.
5. Run `trust <controller-address>` and `connect <controller-address>`.
6. Run `info <controller-address>` and confirm `Paired: yes`, `Trusted: yes`, and `Connected: yes`.
7. Exit `bluetoothctl`.

如有需要，先让手柄进入配对状态，再在 `bluetoothctl` 中打开电源与 agent，通过 `devices` 找到手柄地址，执行 `trust`、`connect`，最后用 `info` 确认已配对、已信任且已连接。本仓库不记录私人设备 MAC 地址。

## Find the current Linux input device

Run:

```bash
cat /proc/bus/input/devices | grep -A 8 "DualSense Wireless Controller"
```

Find the main controller line containing both `eventX` and `js0`. Motion-sensor and touchpad event devices are separate and should not be substituted for the main controller. Update the `GAMEPAD` path in [`tests/rover_input.py`](../tests/rover_input.py) before running any gamepad test — it is now defined in one place instead of three.

`/dev/input/eventX` is dynamically assigned after reconnects and reboots. `event11` was the main controller during the verified session, but it is not a permanent identifier.

## Do not mix `jstest` and `evdev` scales

| Tool/API | Forward/up | Center | Backward/down |
|---|---:|---:|---:|
| `jstest` Y | `-32767` | `0` | `+32767` |
| Python `evdev` `ABS_Y` | approximately `0` | approximately `128` | approximately `255` |

`ABS_X` in the verified `evdev` session followed the same `0..255` scale: left ≈ `0`, center ≈ `128`, right ≈ `255`.

两个工具读取的是同一个摇杆，但数值范围不同。`jstest` 的前推是负值；当前 Python `evdev` 的前推则接近 0。排错时必须先确认使用的是哪套 API。

## Current driving status

- DualSense input detection: verified.
- Left-side control from `ABS_Y`: verified.
- Four-wheel forward, backward, and stop from `ABS_Y`: verified at 30% PWM.
- Left/right spin turns: verified in a driving session after 2026-08-10, and re-verified on the ground 2026-08-16.
- Dominant-axis rule for choosing a command: unified and verified 2026-08-16.
- Disconnect fail-safe: verified 2026-08-16 by powering the controller off mid-drive, on the ground.
- Ground driving: verified 2026-08-16, about 10 continuous minutes on an indoor wood floor at 30% PWM.
- Open-loop straight-line tracking: not measured; the operator was steering during the ground drive.
- Automatic controller discovery: not implemented.

The shared dead zone is 35 counts either side of `128`, so the driving range is
below `93` for forward and above `163` for backward.
Whichever axis the stick is pushed furthest along decides the command.

统一死区为中心值 `128` 两侧各 35 计数。摇杆往哪个方向推得更多，就执行哪个方向的
命令。

## RPLIDAR C1 / RPLIDAR C1 设置

Nothing here touches GPIO, so motor power can stay off. Run in the VS Code Remote-SSH
terminal on the Pi (**View → Terminal**). Full reference and the next steps:
[`rplidar-c1.md`](rplidar-c1.md).

这里不碰 GPIO，电机电源可以保持关闭。在 VS Code Remote-SSH 窗口的 Pi 终端里运行（**View → Terminal**）。
完整参考与后续步骤见 [`rplidar-c1.md`](rplidar-c1.md)。

```bash
lsusb                              # 10c4:ea60 Silicon Labs CP210x UART Bridge
ls -l /dev/serial/by-id/           # ...CP2102N... -> ../../ttyUSB0
groups                             # must include dialout

# Official SDK, built once outside this repository
cd ~ && git clone https://github.com/Slamtec/rplidar_sdk.git
cd rplidar_sdk && make -j4

# 5-second capture to a file; timeout sends the same signal as Ctrl+C
timeout -s INT 5 ./output/Linux/Release/ultra_simple --channel --serial /dev/ttyUSB0 460800 > ~/c1_capture.txt
head -n 7 ~/c1_capture.txt         # expect health status 0
```

- The C1 uses **460800 baud**. The STP-23L constants in `tests/rover_lidar.py`
  (CH9102F, `/dev/ttyACM0`, 230400) do not apply. / C1 使用 **460800** 波特率，
  `tests/rover_lidar.py` 里的 STP-23L 常量不适用。
- Do not let scan output scroll in the terminal; redirect it to a file. /
  不要让扫描输出在终端里刷屏，重定向到文件。
- `/dev/ttyUSB0` is assigned dynamically, like `/dev/input/eventX`. /
  `/dev/ttyUSB0` 和 `/dev/input/eventX` 一样是动态分配的。

Always lift the wheels for the first run, confirm the current event path, keep the main power switch reachable, and use Ctrl+C only as a software stop—not as a substitute for a hardware power cutoff.

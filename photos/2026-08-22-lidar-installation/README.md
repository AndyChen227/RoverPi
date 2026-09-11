# STP-23L lidar installation / STP-23L 激光测距仪安装

**Date / 日期:** 2026-08-22  
**Status on the day these were taken / 拍摄当天的状态:** mechanically installed and connected over USB; post-installation ranging and obstacle-stop behavior were not yet verified.  
**拍摄当天状态：** 已完成机械安装并通过 USB 接入；安装后的测距表现与障碍停车功能尚未验证。

**Since then / 之后的进展:** ranging from this mounted position was characterized on 2026-09-04 — see the [characterization log](../../docs/devlog/2026-09-04-lidar-characterization.md). The obstacle stop is still unverified.  
**之后：** 2026-09-04 已在此安装位置完成测距标定，见[标定日志](../../docs/devlog/2026-09-04-lidar-characterization.md)；障碍停车仍未验证。

This milestone puts the LDROBOT STP-23L single-point time-of-flight rangefinder on
the rover in its intended fixed, forward-facing position. The sensor sits in a
bracket at the front of the lower deck, below the upper deck, while its CH9102F USB
serial adapter connects to the Raspberry Pi on the upper deck. The adapter and cable routing still need permanent
retention and strain relief before driving tests.

本次里程碑将 LDROBOT STP-23L 单点飞行时间测距模块装到小车上，并固定为朝向正前方。
传感器用支架固定在下层平台车头、上层平台下方，CH9102F USB 转串口模块在上层与 Raspberry Pi 连接。
正式行驶测试前，转接模块与线束仍需进一步固定并做好拉力缓解。

*(Corrected 2026-09-11: earlier versions of this document said "upper deck". The sensor has always been on the lower deck; the August 22 front photograph shows it there.)*

*（2026-09-11 更正：本文档早先写的是"上层平台"。传感器一直装在下层平台，8 月 22 日的正面照片显示的就是下层。）*

## Photographs / 照片

### Upper-deck USB interface / 上层平台 USB 接口

![Top view of the STP-23L USB interface on RoverPi](lidar-usb-interface-top-view.jpg)

The top view shows the CH9102F adapter beside the Raspberry Pi power bank, its
short USB cable connected to the Pi, and the sensor harness passing toward the
front of the chassis. This is the same USB path used for the successful bench
protocol work; it avoids connecting the sensor directly to the Pi GPIO header.

俯视图展示了位于树莓派充电宝旁的 CH9102F 转接模块、连接树莓派的短 USB 线，以及通往
车头传感器的线束。这与台面协议测试使用的是同一条 USB 路径，可避免把传感器直接接到
树莓派 GPIO 排针。

### Fixed front-facing mount / 车头固定朝前安装

![Front view of the fixed STP-23L mount](lidar-front-mount.jpg)

The front view shows the sensor centered at the front of the lower deck, under the
upper deck, and aimed straight ahead. This position supports a future forward obstacle stop, but
a single fixed beam cannot see to either side and may pass over objects below its
mounting height.

正面图显示传感器位于下层平台车头中部、上层平台下方，并朝向正前方。这个位置可支持后续的正前方
障碍停车，但固定单束激光无法观察左右两侧，也可能从低于安装高度的障碍物上方掠过。

### Side view and cable route / 侧面与线束走向

![Side view of the lidar installation and wiring](lidar-wiring-side-view.jpg)

The side view records the sensor's height and the current cable route between the
decks. Before motion testing, the loose cable and adapter must be secured clear of
the wheels and other moving parts. The sensor-to-bumper offset and beam height must
also be measured rather than estimated from the photograph.

侧面图记录了传感器安装高度与当前上下层之间的线束走向。开始行驶测试前，需要把松散线束
和转接模块固定好，避免接近车轮和其他运动部件；同时应实际测量探头到车头的偏移量与光束
离地高度，不能根据照片估算。

## Verification boundary / 验证边界

These photographs verify the physical installation only. They do **not** verify
post-installation accuracy, low-confidence or no-echo behavior, braking distance,
or the software obstacle stop. Those remain separate tests in the roadmap.

这些照片只证明机械安装已经完成，**不能**证明安装后的精度、低置信度或无回波行为、制动
距离，也不能证明软件障碍停车已经有效。上述项目仍需按路线图分别测试。


# Hardware / 硬件

## Current physical layout / 当前物理布局

RoverPi uses a two-level aluminum 4WD chassis.

- **Lower deck:** four 12 V encoder gear motors and wheels, 3S LiPo motor battery, inline fuse, main switch, and dual-channel motor driver.
- **Upper deck:** Raspberry Pi 5, its dedicated USB power bank, and the CH9102F
  USB serial adapter for the lidar.
- **Front of lower deck:** fixed, forward-facing LDROBOT STP-23L single-point
  lidar in a bracket, below the upper deck. Its harness runs up to the CH9102F
  adapter on the upper deck. The adapter and loose cable route still need permanent
  retention and strain relief before motion testing. *(Earlier versions of this
  file said "front of upper deck"; corrected 2026-09-11.)*
- **Front of upper deck, raised:** SLAMTEC RPLIDAR C1 360° scanning lidar, screwed to a
  black plate on brass standoffs that overhangs the chassis front. Its CP2102N USB adapter
  sits near the Pi. Plate rigidity and level have not been checked.
- **Between decks:** ten dupont wires between the Pi header and the driver's 2 × 5
  control header — per channel a 3.3 V logic supply, PWM, two direction lines, and a
  ground. The six signal lines are the map verified on August 10, 2026; the supply and
  ground lines went unrecorded until 2026-09-12. Full map:
  [`wiring.md`](wiring.md).

RoverPi 使用双层铝合金四驱底盘。下层放置四个电机、电机电池、保险丝、总开关和双路驱动板；
上层放置 Raspberry Pi 5、独立 USB 充电宝与激光测距仪的 CH9102F USB 转串口模块；STP-23L
用支架固定在下层平台车头、上层平台下方，朝向正前方，线束向上连到上层的转接模块（本文件早先写作
"上层平台车头"，2026-09-11 更正）。正式行驶测试前，转接模块与松散线束仍需可靠固定并做好
拉力缓解。上下层之间用 10 根杜邦线连接树莓派排针与驱动板 2 × 5 控制接口：每个通道一根 3.3 V 逻辑供电、一根 PWM、两根方向线和一根地。其中 6 根信号线是 2026 年 8 月 10 日验证过的映射，供电与地线直到 2026-09-12 才补进记录，完整映射见 [`wiring.md`](wiring.md)。
上层车头另有铜柱垫高的黑色板，上面用螺丝固定思岚 RPLIDAR C1 360° 扫描激光雷达，板子伸出车头之外；
它的 CP2102N USB 转接板在树莓派附近。垫高板的刚度与水平尚未检查。

## Lidar installation — August 22, 2026 / 激光安装——2026 年 8 月 22 日

- The STP-23L is mechanically installed in the intended fixed, forward-facing position.
- USB serial communication was decoded on the bench on August 21 at 230400 baud,
  but post-installation ranging has not yet been re-verified.
- Sensor-face-to-bumper offset and beam height still need physical measurement.
- The fixed beam cannot see left or right and can miss obstacles below its mounting height.
- Photographic record: [`photos/2026-08-22-lidar-installation/`](../photos/2026-08-22-lidar-installation/).

- STP-23L 已在预定位置完成固定朝前的机械安装；
- 8 月 21 日已在台面上以 230400 波特率解出 USB 串口数据，但安装后的测距尚未重新验证；
- 探头面到车头的偏移量与光束离地高度仍需实体测量；
- 固定单束激光无法观察左右，也可能漏掉低于安装高度的障碍物；
- 照片记录见 [`photos/2026-08-22-lidar-installation/`](../photos/2026-08-22-lidar-installation/)。

## RPLIDAR C1 installation — September 10, 2026 / RPLIDAR C1 安装——2026 年 9 月 10 日

- Mounted on a raised plate at the front end of the upper deck. Side and front
  photographs show every upper-deck component below the scan window, and a
  capture with nothing nearby showed no persistent returns at 100–400 mm.
- Angle convention, measured 2026-09-11: 0° toward the chassis front, angles increasing
  clockwise viewed from above (90° right, 270° left).
- Powered and read through a Pi USB port (CP2102N adapter, 460800 baud). Vendor figure:
  5 V, about 230 mA typical at 10 Hz. Power margin on the power-bank supply is unmeasured.
- The STP-23L's CH9102F adapter was not connected by USB during this session.
- Not yet measured: C1 offset to the chassis front and centreline, scan-plane height
  above the floor, plate rigidity and level. A loose screw was seen on the lower deck
  near the driver terminals and should be removed before powering the motors.
- Photographs: [`photos/2026-09-11-rplidar-c1-mount/`](../photos/2026-09-11-rplidar-c1-mount/).
  Full facts and plan: [`rplidar-c1.md`](rplidar-c1.md).

- 安装在上层平台车头一端的垫高板上。侧面和正面照片显示上层所有部件都低于扫描窗口；
  附近不放东西的采集中，100–400 mm 范围内没有固定回波。
- 角度约定（2026-09-11 实测）：0° 朝车头，从上往下看角度顺时针增加（90° 在右，270° 在左）。
- 通过树莓派 USB 口读取并供电（CP2102N 转接板，460800 波特率）。厂商数据：5 V，10 Hz 时典型约 230 mA。
  充电宝供电下的余量尚未测量。
- 本次调试期间，STP-23L 的 CH9102F 转接板没有插 USB。
- 尚未测量：C1 到车头与车身中线的偏移、扫描面离地高度、垫高板的刚度与水平。下层驱动板接线端子附近
  看到一颗散落的螺丝，给电机通电前应先拿走。
- 照片见 [`photos/2026-09-11-rplidar-c1-mount/`](../photos/2026-09-11-rplidar-c1-mount/)；
  完整事实与计划见 [`rplidar-c1.md`](rplidar-c1.md)。

## Power domains / 供电区域

| Domain | Source | Verified state |
|---|---|---|
| Motors and motor driver | 3S LiPo, 11.1 V, through protected motor-power path | Both channels powered and moved under Pi control |
| Raspberry Pi 5 | Dedicated USB power bank | Powered independently during tests |
| RPLIDAR C1 | Raspberry Pi 5 USB port, through the CP2102N adapter | Ran for about three minutes continuously on 2026-09-11; under-voltage flags not checked |

> [!CAUTION]
> Never connect the 3S LiPo directly to the Raspberry Pi. Keep the two positive power domains separate and retain the verified signal-ground arrangement. Stop immediately if wiring heats, insulation moves, or motor behavior differs from the documented direction table.

## Verified physical behavior — August 10, 2026

- Channel 1 drove both left-side motors forward, backward, and stop.
- Channel 2 drove both right-side motors forward, backward, and stop.
- All four wheels completed a forward → stop → backward → stop sequence.
- The four-wheel tests used 30% PWM and short controlled intervals.
- The DualSense controlled four-wheel forward, backward, and stop.
- Left/right spin turns were verified in a later driving session: the rover spins in the commanded direction under gamepad control.

## Verified physical behavior — August 16, 2026 (ground drive)

- The full gamepad driving test ran on an indoor wood floor at 30% PWM for about ten continuous minutes.
- Forward, backward, stop, and both spin turns behaved on the ground as they had with the wheels lifted.
- The rover rotates in place cleanly under floor friction, without the binding a four-wheel skid-steer platform can show.
- The disconnect fail-safe was triggered mid-drive on the ground: all four wheels stopped immediately.
- No drift was noticed on straight runs, but the operator was steering throughout, so open-loop straight-line tracking remains unmeasured.

以上前进、后退和停止为 8 月 10 日实测结果；原地左右转在其后的一次驾驶中实测通过。
8 月 16 日的完整手柄驾驶测试在室内木地板上以 30% PWM 连续行驶约 10 分钟，地面表现与架空一致，
地面摩擦下能干脆原地旋转，断线安全停车也在地面行驶中验证通过。直线未见跑偏，但全程有人打方向，
开环直线性仍未测量。

## Safety checklist

1. Inspect LiPo condition, fuse, switch, polarity, insulation, and cable strain relief.
2. Lift all wheels before a new or changed motor test. Ground driving is only for sequences already verified in the air.
3. Confirm the BCM pin map and current DualSense event path.
4. Start stopped and keep the documented three-second warning delay.
5. Use 30% PWM until the next stage is separately validated.
6. Keep a physical power cutoff within reach.

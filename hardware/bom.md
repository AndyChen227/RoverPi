# Bill of Materials / 物料清单

Everything in the first table is physically installed on the rover. Hardware that
has been acquired but not yet mounted, and hardware that is only planned, are kept
in separate sections below, so this file never implies more than the rover actually
carries.

第一张表只记录实际装在小车上的元件。已购买但尚未安装的硬件、以及仅在计划中的硬件，分别列在下方独立小节，避免让清单看起来比实车更完整。

## Installed / 已安装

| # | Component | 元件 | Specification / 规格 | Qty | Role / 用途 |
|---:|---|---|---|---:|---|
| 1 | Main computer | 主控 | Raspberry Pi 5 | 1 | Motor commands and future robotics software |
| 2 | Chassis | 底盘 | 305 × 230 mm dual-level aluminum, 4WD | 1 | Mechanical platform |
| 3 | Gear motors | 减速电机 | 12 V, 320 RPM, 30:1, integrated quadrature encoder | 4 | Four-wheel propulsion |
| 4 | Wheels | 车轮 | 65 mm high-friction | 4 | Traction and ground contact |
| 5 | Motor driver | 电机驱动板 | WHEELTEC MOS high-current dual channel | 1 | Converts PWM + direction into motor power |
| 6 | Motor battery | 电机电池 | G-Tech 3S LiPo, 11.1 V, 5200 mAh, 50C | 1 | Motor-side power source |
| 7 | Pi power | 树莓派电源 | Dedicated USB power bank | 1 | Independent Raspberry Pi supply |
| 8 | Inline fuse | 保险丝 | Series fuse on the motor-power path | 1 | Overcurrent protection |
| 9 | Main switch | 总开关 | Physical motor-power cutoff | 1 | Emergency power removal |
| 10 | Controller | 遥控器 | PS5 DualSense | 1 | Manual driving input over Bluetooth |
| 11 | Control wiring | 控制线 | Pi header to driver Channel 1 and Channel 2 | 7 | PWM, direction, and signal reference |
| 12 | Single-point lidar | 单点激光测距模块 | LDROBOT STP-23L, 0.07–7.5 m, 120 Hz, UART | 1 | Fixed forward ranging; obstacle-stop input after validation |

The encoders in item 3 are physically present but not yet wired to the Pi.
They belong to Phase 2 of the roadmap.

第 3 项电机自带的编码器已经在车上，但尚未接到树莓派，属于路线图第 2 阶段。

The STP-23L was installed at the front of the upper deck on 2026-08-22. Installation
photographs are in [`photos/2026-08-22-lidar-installation/`](../photos/2026-08-22-lidar-installation/).
Ranging from the mounted position was characterized on 2026-09-04: perpendicular
accuracy within 3 mm at 160–300 mm, and a beam **≤ 2 mm wide at 300 mm**, which
inspects roughly 1.4% of the 230 mm chassis width at a 500 mm stopping distance.
The obstacle-stop behavior itself is still unverified — braking distance and the
sensor-face-to-bumper offset remain unmeasured. See the
[characterization log](../docs/devlog/2026-09-04-lidar-characterization.md).

STP-23L 已于 2026-08-22 安装在上层平台车头。安装照片见
[`photos/2026-08-22-lidar-installation/`](../photos/2026-08-22-lidar-installation/)。
2026-09-04 已在安装位置完成测距标定：160–300 mm 垂直目标误差 3 mm 以内，光束在
300 mm 处**宽度 ≤ 2 mm**，在 500 mm 刹车距离上只覆盖 230 mm 车宽的约 1.4%。
障碍停车行为本身仍未验证——制动距离与探头面到车头的偏移量都还没有测量。详见
[标定日志](../docs/devlog/2026-09-04-lidar-characterization.md)。

## Acquired interface, final retention pending / 已购接口，待最终固定

| Component | 元件 | Specification / 规格 | Qty | Intended role / 计划用途 |
|---|---|---|---:|---|
| USB serial adapter | USB 转串口模块 | CH9102F, with Type-C cable and 20 cm harness | 1 | Reads the lidar over USB, bypassing GPIO logic levels |

The adapter is connected and in use on the upper deck, but the photographs show
that its final mechanical retention and cable strain relief are still pending.
The USB protocol was decoded on the bench on 2026-08-21. See the
[`protocol devlog`](../docs/devlog/2026-08-21-stp23l-protocol-decoding.md).

转接模块已在上层平台接入使用，但照片显示其最终机械固定与线缆拉力缓解仍待完成。
USB 协议已于 2026-08-21 在台面上解出，详见
[`协议开发日志`](../docs/devlog/2026-08-21-stp23l-protocol-decoding.md)。

## Power domains / 供电区域

| Domain | Source | Note |
|---|---|---|
| Motors and driver | 3S LiPo 11.1 V, through fuse and main switch | Never connect to the Pi |
| Raspberry Pi 5 | Dedicated USB power bank | Separate positive rail |

> [!CAUTION]
> The two positive rails must never be bridged. See [`docs/wiring.md`](../docs/wiring.md)
> for the verified control map and the signal-reference arrangement.
>
> 两路正极禁止连接。已验证的控制映射和信号参考地见 [`docs/wiring.md`](../docs/wiring.md)。

## Planned, not yet purchased / 计划中，尚未购买

| Component | 元件 | Phase | Note |
|---|---|---|---|
| Servo for lidar sweep | 激光扫描舵机 | Phase 4 | Deliberately deferred until the fixed sensor shows where it falls short |
| IMU | 惯性测量单元 | Phase 4 | Decide from the heading error measured in the Phase 3 square test |
| Raspberry Pi camera | 树莓派摄像头 | Phase 5 | — |

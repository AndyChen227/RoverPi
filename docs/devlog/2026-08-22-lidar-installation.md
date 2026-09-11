# August 22, 2026 — Installing the STP-23L on the rover

# 2026 年 8 月 22 日——将 STP-23L 安装到小车上

> [!NOTE]
> **Correction added 2026-09-11.** This log says the sensor was installed at the front
> of the **upper** deck. It was installed at the front of the **lower** deck, below the
> upper deck — which is what the front photograph shows. Only its CH9102F adapter is on
> the upper deck. The original text below is left unchanged as the record of that day.
>
> **2026-09-11 补充更正。** 本日志写的是传感器装在**上层**平台车头。实际装在**下层**平台车头、
> 上层平台下方，正面照片显示的就是这个位置；只有 CH9102F 转接模块在上层。下面的原文保持不变，
> 作为当天的记录。

---

## English

### What changed

The LDROBOT STP-23L single-point lidar is now physically installed at the front
of RoverPi's upper deck in a fixed, forward-facing position. Its sensor harness
runs to the CH9102F USB serial adapter on the upper deck, and the adapter uses the
same USB connection path that produced trustworthy bench readings on August 21.

Three photographs record the upper-deck interface, the front-facing mount, and the
side cable route in [`photos/2026-08-22-lidar-installation/`](../../photos/2026-08-22-lidar-installation/).

### What this milestone proves

- The sensor has moved from acquired bench hardware to a component carried by the rover.
- Its fixed field of view is aligned with the rover's forward direction.
- The current USB interface and cable route can be inspected and documented on the assembled vehicle.

### What it does not prove

Mounting is not sensing validation. No claim is made here about accuracy after
installation, invalid-return behavior, braking distance, or obstacle-stop safety.
The adapter and loose cable route also need permanent retention and strain relief
before the rover moves. The next sensor session must therefore:

1. secure the adapter and cables clear of wheels and moving parts;
2. measure the sensor-face-to-bumper offset and beam height;
3. repeat tape-measure checks from the mounted position;
4. deliberately test no-echo, low-return, dark, and angled targets;
5. measure stopping distance at 30% PWM before choosing an obstacle threshold.

This keeps the repository's verification rule intact: a photograph establishes
where the hardware is, while a controlled test establishes what it can safely do.

---

## 中文

### 本次改动

LDROBOT STP-23L 单点激光测距模块现已安装在 RoverPi 上层平台车头位置，并固定朝向正前方。
传感器线束连接到上层平台上的 CH9102F USB 转串口模块；转接模块沿用 8 月 21 日台面测试中
已经取得可信测距数据的 USB 接入方式。

三张照片分别记录上层接口、车头朝前安装位置与侧面线束走向，保存在
[`photos/2026-08-22-lidar-installation/`](../../photos/2026-08-22-lidar-installation/)。

### 这次里程碑证明了什么

- 传感器已经从台面上的已购硬件变成由小车实际承载的部件；
- 固定视场与小车前进方向对齐；
- 可以在整车状态下检查并记录当前 USB 接口与线束走向。

### 这次里程碑没有证明什么

安装完成不等于传感功能通过验证。本文不宣称安装后精度、无效返回行为、制动距离或障碍停车
安全性已经验证。正式行驶前，还必须把转接模块和松散线束可靠固定并做好拉力缓解。下一次
传感器测试应当：

1. 固定转接模块与线束，使其远离车轮和运动部件；
2. 测量探头面到车头的偏移量和光束离地高度；
3. 在安装位置重新完成卷尺对照测试；
4. 主动制造无回波、弱回波、深色与斜面目标条件；
5. 在设置障碍阈值前，先实测 30% PWM 下的制动距离。

这样可以继续遵守项目的验证原则：照片证明硬件在哪里，受控测试才证明它能安全做什么。


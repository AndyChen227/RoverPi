<p align="right"><a href="2026-08-09-first-motor-test.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › [📅 开发日志](README.zh.md) › 2026-08-09 · 第一次电机测试与手柄配对</sub>

# 2026-08-09 · 第一次电机测试与手柄配对

> ⚡ **一句话**：电机第一次转动：左侧轮子转了一秒。

## 今日已验证

- 确认电机驱动板 Channel 1 控制左侧两个电机。
- 使用 `gpiozero` 测试 Channel 1：BCM GPIO12（`PWM1`）、GPIO23（`INA1`）和 GPIO24（`INB1`）。
- 等待 3 秒安全提示后，左侧两个电机以 30% PWM 成功转动约 1 秒，随后停止。
- 观察到的方向看起来是前进，但在整车方向和极性验证完成前，这仍是暂定判断。
- 通过蓝牙完成 PS5 DualSense 无线手柄的配对、连接和信任设置。
- 本次会话中，Linux 将主控制器识别为 `js0` 和 `/dev/input/event11`，运动传感器识别为 `js1` 和 `/dev/input/event12`，触摸板识别为 `/dev/input/event13`。
- 当天最初把 `jstest` 的 Y 轴正负方向记反了。8 月 10 日重新验证后的正确结果是：前推 `-32767`、居中 `0`、后拉 `+32767`；Python `evdev` 使用另一套数值范围，详见 8 月 10 日日志。
- 安装并使用 `python3-evdev` 和 joystick 软件包，通过 Linux 与 Python 完成手柄验证。

## 重要边界

- 重新连接或重启后，`/dev/input/event*` 编号可能变化；不应将 `event11` 当作永久路径。
- 右侧电机控制尚未验证。
- 整车前进、后退、转向以及手柄控制行驶尚未实现或验证。

## 下一步

- 使用相同的受控测试方式验证 Channel 2 和右侧电机。
- 在安全架空底盘的情况下确认相对于整车的实际电机方向。
- 将固定的手柄 event 路径改为可靠的设备自动发现。
- 只有在两个电机通道和停止行为均验证后，才把手柄输入映射到电机命令。

---

<p align="center"><sub><a href="2026-08-07-upper-deck-and-pi.zh.md">← 上一篇</a> &nbsp;·&nbsp; <a href="README.zh.md">📅 开发日志</a> &nbsp;·&nbsp; <a href="2026-08-09-gamepad-input.zh.md">下一篇 →</a></sub></p>

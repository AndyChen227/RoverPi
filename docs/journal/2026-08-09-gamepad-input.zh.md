<p align="right"><a href="2026-08-09-gamepad-input.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › [📅 开发日志](README.zh.md) › 2026-08-09 · 读取手柄摇杆</sub>

# 2026-08-09 · 读取手柄摇杆

> 🎮 **一句话**：正确读出手柄摇杆的各个方向。

已通过 `evdev` 成功验证 PS5 DualSense 手柄的方向输入解析，五种状态
`FORWARD`、`BACKWARD`、`LEFT`、`RIGHT` 和 `STOP` 均已测试正确。

测试程序持续记录 `ABS_X` 和 `ABS_Y`，并使用 `CENTER = 128` 与
`DEAD_ZONE = 35`。左摇杆的实测值约为：

- X：左 `0`、中间 `128`、右 `255`
- Y：上 `0`、中间 `128`、下 `255`

本次会话中主控制器路径为 `/dev/input/event11`。Linux 的 event 编号在
重新连接或重启后可能变化，因此不能把这个路径视为永久固定值。

本次只验证了方向输入解析；手柄尚未控制小车电机。

---

<p align="center"><sub><a href="2026-08-09-first-motor-test.zh.md">← 上一篇</a> &nbsp;·&nbsp; <a href="README.zh.md">📅 开发日志</a> &nbsp;·&nbsp; <a href="2026-08-10-four-wheel-driving.zh.md">下一篇 →</a></sub></p>

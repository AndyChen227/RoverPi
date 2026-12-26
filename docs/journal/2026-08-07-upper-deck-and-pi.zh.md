<p align="right"><a href="2026-08-07-upper-deck-and-pi.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › [📅 开发日志](README.zh.md) › 2026-08-07 至 08-08 · 上层平台与树莓派</sub>

# 2026-08-07 至 08-08 · 上层平台与树莓派

> 🔧 **一句话**：加装上层平台，装上树莓派。

本文合并记录 RoverPi 在 2026 年 8 月 7 日和 8 月 8 日完成的制作工作。

## 已完成

- 将小车从单层底盘升级为双层底盘。
- 将 Raspberry Pi 5 安装到上层平台。
- 将树莓派专用 USB 充电宝安装到上层平台。
- 使用排线/杜邦控制线连接 Raspberry Pi 与电机驱动板。
- 保持树莓派供电与 3S LiPo 电机动力线路相互独立。

## 当前状态

机械升级以及上述物理安装和连接已经完成。当前**尚未记录为已经成功通电或移动**。具体 GPIO 映射、驱动板逻辑接口要求、控制信号、电机方向、停止行为及完整移动功能仍需受控验证。

## 项目照片

### 上层平台俯视图

![上层平台上的 Raspberry Pi 5 与独立 USB 充电宝](../photos/2026-08-07-upper-deck/upper-deck-top-view.jpg)

### 双层底盘侧视图

![展示 RoverPi 双层底盘结构的侧视图](../photos/2026-08-07-upper-deck/two-level-chassis-side-view.jpg)

### Raspberry Pi 与控制线

![Raspberry Pi 5 与已经安装的控制线](../photos/2026-08-07-upper-deck/raspberry-pi-and-control-wiring.jpg)

## 下一步

- 记录并复查 GPIO 至驱动板的准确引脚映射。
- 确认驱动板逻辑电平和信号地/参考地要求。
- 固定上层硬件，并为控制线提供应力释放。
- 检查全部电源正负极和端子连接。
- 将车轮架空，先验证停止行为，再逐个测试电机通道。
- 只有测试成功后，才记录通电和移动结果。

> [!CAUTION]
> 保持 11.1 V LiPo 电机电源与树莓派正极供电相互隔离。更改接线前必须断电。

---

<p align="center"><sub><a href="2026-08-06-chassis-and-power.zh.md">← 上一篇</a> &nbsp;·&nbsp; <a href="README.zh.md">📅 开发日志</a> &nbsp;·&nbsp; <a href="2026-08-09-first-motor-test.zh.md">下一篇 →</a></sub></p>

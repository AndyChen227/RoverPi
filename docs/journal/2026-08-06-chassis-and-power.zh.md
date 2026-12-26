<p align="right"><a href="2026-08-06-chassis-and-power.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › [📅 开发日志](README.zh.md) › 2026-08-06 · 底盘、电源与电机驱动板</sub>

# 2026-08-06 · 底盘、电源与电机驱动板

> 🔧 **一句话**：装好电机、车轮、电池、保险丝和电机驱动板。

今天，RoverPi 的机械结构和大电流电气部分取得了一个重要进展。

## 今日完成

- 将四个带编码器的直流减速电机和轮胎安装到铝合金底盘上。
- 将 3S LiPo 电池固定到底盘上。
- 安装双路大电流电机驱动板。
- 在电池主电源线路中加入串联保险丝，用于短路和过流保护。
- 将各电机的红线和白线接入电机驱动板输出端子。
- 初步整理电机线与编码器线，为后续控制接线和测试做准备。

## 当前状态

主要机械部件和电机大电流线路已经完成物理安装。目前**尚未记录为已经成功通电或移动**。接下来还需要完成 Raspberry Pi 稳压供电、控制信号接线、线路检查以及受控电机测试。

## 项目照片

### 电池、保险丝与电机驱动板安装

![RoverPi 电池、保险丝和电机驱动板俯视图](../photos/2026-08-06-chassis-and-power/rover-electronics-top-view.jpg)

### 铝合金底盘、四个电机与轮胎

![安装四个电机和轮胎后的 RoverPi 铝合金底盘](../photos/2026-08-06-chassis-and-power/rover-chassis-and-motors.jpg)

## 下一步

- 通电前固定并进一步整理线路。
- 检查正负极、保险丝规格、接线端子松紧程度和共地要求。
- 为 Raspberry Pi 5 增加合适的 5 V 稳压供电线路。
- 将 Raspberry Pi 控制信号连接到电机驱动板。
- 让车轮离地，逐个测试电机通道。
- 确认停止功能可靠后，再进行第一次移动测试。

> [!CAUTION]
> 绝对不能把 11.1 V LiPo 电池直接连接到 Raspberry Pi 5。修改接线时必须断开电池；第一次电机通电测试时，应先将车轮架空。

---

<p align="center"><sub><a href="README.zh.md">📅 开发日志</a> &nbsp;·&nbsp; <a href="2026-08-07-upper-deck-and-pi.zh.md">下一篇 →</a></sub></p>

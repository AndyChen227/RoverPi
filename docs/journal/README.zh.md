<!-- docs/journal/: one entry per working day -->

<p align="right"><a href="README.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › 📅 开发日志</sub>

# 📅 开发日志

每个工作日发生了什么，包括哪里出了错。最新的在最上面。

| <a href="2026-08-06-chassis-and-power.zh.md"><img src="../photos/2026-08-06-chassis-and-power/rover-chassis-and-motors.jpg" alt="8 月 6 日：装上轮子" height="140"></a> | <a href="2026-08-07-upper-deck-and-pi.zh.md"><img src="../photos/2026-08-07-upper-deck/two-level-chassis-side-view.jpg" alt="8 月 7 日：加装上层" height="140"></a> | <a href="2026-08-22-lidar-installation.zh.md"><img src="../photos/2026-08-22-lidar-installation/lidar-front-mount.jpg" alt="8 月 22 日：车头传感器" height="140"></a> | <a href="2026-09-10-rplidar-c1-bringup.zh.md"><img src="../photos/2026-09-10-rplidar-c1-mount/c1-side-view.jpg" alt="9 月 10 日：激光雷达" height="140"></a> |
| :-: | :-: | :-: | :-: |
| 8 月 6 日：装上轮子 | 8 月 7 日：加装上层 | 8 月 22 日：车头传感器 | 9 月 10 日：激光雷达 |

🔧 组装 &nbsp;·&nbsp; ⚡ 电机 &nbsp;·&nbsp; 🎮 手柄 &nbsp;·&nbsp; 🛑 安全 &nbsp;·&nbsp; 📡 传感器 &nbsp;·&nbsp; 💡 规划 &nbsp;·&nbsp; 🧹 整理

| | 日期 | 一句话概括 |
| :-: | --- | --- |
| 📡 | [9 月 10–11 日](2026-09-10-rplidar-c1-bringup.zh.md) | 装上 360° 激光雷达，拿到第一批数据，弄清它朝哪边 |
| 📡 | [9 月 4 日](2026-09-04-lidar-characterization.zh.md) | 在车上测试车头传感器：很准，但光束细得像针 |
| 📡 | [8 月 22 日](2026-08-22-lidar-installation.zh.md) | 把车头激光传感器装到车上 |
| 📡 | [8 月 21 日](2026-08-21-stp23l-protocol-decoding.zh.md) | 从原始字节推出车头传感器的数据格式 |
| 💡 | [8 月 18 日](2026-08-18-sensor-planning.zh.md) | 规划一束激光能为小车做什么、不能做什么 |
| 🧹 | [8 月 18 日](2026-08-18-repository-audit.zh.md) | 把文档和实际情况逐条对照并改正 |
| 🛑 | [8 月 16 日](2026-08-16-safety-and-shared-modules.zh.md) | 修复代码里的安全漏洞，第一次在地面上行驶 |
| 🎮 | [8 月 10 日](2026-08-10-four-wheel-driving.zh.md) | 四个轮子都动了，由 PS5 手柄控制 |
| 🎮 | [8 月 9 日](2026-08-09-gamepad-input.zh.md) | 正确读出手柄摇杆的各个方向 |
| ⚡ | [8 月 9 日](2026-08-09-first-motor-test.zh.md) | 电机第一次转动：左侧轮子转了一秒 |
| 🔧 | [8 月 7–8 日](2026-08-07-upper-deck-and-pi.zh.md) | 加装上层平台，装上树莓派 |
| 🔧 | [8 月 6 日](2026-08-06-chassis-and-power.zh.md) | 装好电机、车轮、电池、保险丝和电机驱动板 |

值得单独写一页的问题放在 [🐛 踩坑记录](pitfalls/README.zh.md)。

## 📝 怎么看旧日志

每篇日志写的是**当天**的情况，之后不会改写；更正会单独注明。想知道现在的情况，看[当前状态](../status.zh.md)。

仓库在 2026 年 12 月重新整理过，旧日志里仍然是旧的文件名：

| 旧日志里的名字 | 现在的位置 |
| --- | --- |
| `tests/`（电机和手柄程序） | [`software/driving/`](../../software/driving/README.zh.md) |
| `tests/`（名字里带 `lidar` 的） | [`software/lidar/`](../../software/lidar/README.zh.md) |
| `docs/hardware.md`、`docs/wiring.md`、`hardware/bom.md` | [`hardware/`](../../hardware/README.zh.md) |
| `docs/devlog/` | `docs/journal/`（就是这个文件夹） |
| `notes/debugging/` | [`docs/journal/pitfalls/`](pitfalls/README.zh.md) |

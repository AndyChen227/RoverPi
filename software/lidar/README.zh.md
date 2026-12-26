<!-- software/lidar/: front laser sensor -->

<p align="right"><a href="README.md"><img src="../../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [💻 软件](../README.zh.md) › 📡 激光传感器</sub>

# 📡 激光传感器程序

这些程序读取车头的小型激光传感器 **STP-23L**。它就像一把激光卷尺，报告正前方一个点的距离。这些程序只读数据，不会让轮子动，所以请在关闭电机电源的情况下运行。

| | 文件 | 作用 | 什么时候用 |
| :-: | --- | --- | --- |
| 🧱 | `rover_lidar.py` | 共用的基础文件：找到传感器，把数据流切成一条条消息，再换算成距离 | 由 `lidar_characterize.py` 调用，不直接运行 |
| 👀 | `lidar_live.py` | 在屏幕上持续显示距离 | 快速看一眼"它正常吗？" |
| 📋 | `lidar_characterize.py` | 记录一次带标注的测量，结果存成表格里的一行 | 以后需要复查的正式测试 |
| 💾 | `lidar_raw_dump.py` | 保存两秒原始数据 | 解码第一步，证明能收到数据 |
| 🕰️ | `lidar_frame_probe.py` | 比较距离数值可能在的两个位置 | 解码第二步。**仅作历史保留**：它用的位置后来被更正，不要再照搬 |

它们都成功运行过：`lidar_characterize.py` 于 9 月 4 日在车上运行，其余三个于 8 月 21 日在桌面上运行。这些文件的注释和屏幕文字是中文。

## ▶️ 例子

在仓库最上层文件夹运行：

```bash
python3 software/lidar/lidar_live.py
python3 software/lidar/lidar_characterize.py --label A2-tape-600 --truth 600
```

第二行的意思是"卷尺量出来是 600 mm，记录传感器读到多少"。它会在运行位置下的 `data/lidar/characterization.csv` 里追加一行。

## 🔢 传感器发来的是什么

传感器每秒发十条消息，每条里有十二次距离测量。`rover_lidar.py` 负责找到每条消息的开头，再把距离读出来。

<img src="../../docs/assets/message.zh.svg" alt="一条 195 字节的消息：开头、十二次各 15 字节的测量、结尾；每次测量最前面是距离" width="100%">

## 📖 继续了解

- [传感器的数据是怎么排列的](../../docs/sensors/stp23l-protocol.zh.md)
- [测试计划](../../docs/sensors/stp23l-test-plan.zh.md)和[第一次结果](../../docs/journal/2026-09-04-lidar-characterization.zh.md)

这些程序不适用于另一个传感器，即 360° 的 [RPLIDAR C1](../../docs/sensors/rplidar-c1.zh.md)，两者的数据格式完全不同。

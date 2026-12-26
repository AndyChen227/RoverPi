<!-- Home page: what RoverPi is and where it stands -->

<p align="right"><a href="README.md"><img src="assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<div align="center">

# 🚗 RoverPi

**我以树莓派 5 为核心、从零开始制作的四轮机器人小车。**<br>
用 PS5 手柄驾驶。我正在一步一步教它感知周围，每一步都先实测再往下走。

<img src="photos/2026-09-10-rplidar-c1-mount/c1-side-view.jpg" alt="RoverPi 侧面：上层是树莓派和充电宝，下层是电机驱动板，车头垫高处是 360° 激光雷达" width="80%">

[🧭 工作原理](docs/README.zh.md) &nbsp;·&nbsp; [💻 软件](software/README.zh.md) &nbsp;·&nbsp; [🔌 硬件](hardware/README.zh.md) &nbsp;·&nbsp; [🗺️ 路线图](docs/roadmap.zh.md) &nbsp;·&nbsp; [📅 开发日志](journal/README.zh.md) &nbsp;·&nbsp; [📷 照片](photos/README.zh.md)

</div>

## 👀 它能做什么

推动摇杆，小车就会前进、后退、原地转向或停止。如果手柄断开连接，小车会自己停下。车头装了两个激光测距传感器，下一个目标是让小车用它们在撞墙之前停住。

```mermaid
flowchart LR
    A["🎮 PS5 手柄<br/>你推动摇杆"] -->|蓝牙| B["🧠 树莓派 5<br/>决定做什么"]
    B -->|控制信号| C["⚡ 电机驱动板<br/>把信号变成动力"]
    C --> D["🛞 四个轮子<br/>小车动起来"]
    E["📡 激光传感器<br/>测量距离"] -->|USB| B
```

## 🚦 现在做到哪了

| | 部分 | 目前情况 |
| :-: | --- | --- |
| ✅ | 手柄驾驶 | 前进、后退、停止、原地转向，在地面上连续测试约 10 分钟 |
| ✅ | 安全停车 | 行驶中关闭手柄，四个轮子立即停止 |
| ✅ | 车头激光传感器 | 已安装，160–300 mm 范围内误差不超过 3 mm |
| 🔨 | 360° 激光雷达 | 已安装、已连通、已抽查测距；还没有接入我自己的程序 |
| ⏳ | 遇到障碍自动停车 | 还没做 |
| ⏳ | 车轮传感器、自动驾驶 | 计划中 |

<sub>✅ 表示在真车上测试过，而不只是写了代码。完整清单和测试条件见[当前状态](docs/status.zh.md)。</sub>

## 🔍 三个值得看的地方

- **没有说明书，自己解出传感器的数据。** 我找不到车头激光传感器的数据格式文档，于是从原始数据里推出了它每条 195 字节的消息结构，再用卷尺核对距离。→ [数据是怎么排列的](docs/sensors/stp23l-protocol.zh.md)
- **弄清楚传感器看不见什么。** 它的光束在 300 mm 处最多只有 2 mm 宽。墙能发现，稍微偏一点的椅子腿就会漏掉。→ [测试当天的记录](journal/2026-09-04-lidar-characterization.zh.md)
- **把错误也写下来。** 一个看起来像软件 bug 的松动保险丝，一个后来不得不撤回的"发现"。→ [踩坑记录](journal/pitfalls/README.zh.md)

## 🗂️ 仓库里有什么

| 文件夹 | 内容 |
| --- | --- |
| [`docs/`](docs/README.zh.md) | 小车的工作原理、当前状态、路线图、设置方法、传感器资料、术语表 |
| [`software/`](software/README.zh.md) | 驱动电机、读取传感器的 Python 程序，每个都有说明 |
| [`hardware/`](hardware/README.zh.md) | 小车的结构、接线和零件清单 |
| [`journal/`](journal/README.zh.md) | 每个工作日做了什么，遇到了什么问题 |
| [`photos/`](photos/README.zh.md) | 制作过程的照片 |

第一次接触机器人？先看[工作原理](docs/README.zh.md)，遇到生词查[术语表](docs/glossary.zh.md)。

## 🔗 姊妹项目

[**RoverSpine**](https://github.com/AndyChen227/RoverSpine) 是我为这台车自己设计电路板的地方。第一块板用来替换树莓派和电机驱动板之间的散线，目前还没有制作出来。

---

<sub>代码和文档采用 [MIT 许可证](LICENSE)。许可证不涉及实体安全：如果你要做类似的东西，接线和电池安全需要自己负责。</sub>

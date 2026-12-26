<!-- docs/: how the car works, status, plans and sensor notes -->

<p align="right"><a href="README.md"><img src="assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../README.zh.md) › 🧭 文档</sub>

# 🧭 工作原理

RoverPi 一直在重复做三件事，每秒好几次。

```mermaid
flowchart LR
    S["👂 <b>感知</b><br/>驾驶的人想做什么？<br/>周围有什么？"] --> T["🧠 <b>决定</b><br/>前进、后退、转向还是停？"] --> A["🛞 <b>行动</b><br/>转动轮子"] --> S
```

| 步骤 | 由谁完成 | 目前情况 |
| --- | --- | --- |
| 👂&nbsp;**感知** | 蓝牙连接的 PS5 手柄，USB 连接的激光传感器 | 手柄已可用。传感器还在测试，不影响驾驶 |
| 🧠&nbsp;**决定** | 树莓派上的 Python 程序 | 从五个命令里选一个：前进、后退、左转、右转、停止 |
| 🛞&nbsp;**行动** | 电机驱动板和四个电机 | 以 30% 速度运行 |

## 🛞 它怎么转弯

<img src="assets/steering.zh.svg" alt="前进：两侧都向前。后退：两侧都向后。原地左转：左侧向后，右侧向前。原地右转：相反。停止：两侧都不动" width="100%">

轮子本身不会偏转。它像坦克一样，让左右两侧的轮子朝相反方向转来转弯。

## 🛑 出故障怎么办

手柄断开时，程序会停止电机。但如果树莓派自己死机，电机会保持最后一个命令。所以现在车上有总开关，[RoverSpine](https://github.com/AndyChen227/RoverSpine) 也计划做一个不依赖树莓派的安全电路。

## 👁️ 两个激光传感器

它们都会发出看不见的激光，再根据反射回来的光算出距离。

<img src="assets/sensors-view.zh.svg" alt="俯视图：车头传感器看得见墙，看不见旁边的椅子腿；激光雷达看得见四周，看不见地上的电线" width="100%">

| | 车头传感器（STP-23L） | 激光雷达（RPLIDAR C1） |
| --- | --- | --- |
| 好比 | 激光卷尺 | 每秒转 10 圈的灯塔 |
| 看得见 | 正前方的一个点 | 与它同一高度的一整圈 |
| 看不见 | 稍微偏一点的东西 | 比扫描面低或高的东西 |

## 📚 这个文件夹里有什么

| | 页面 | 什么时候看 |
| :-: | --- | --- |
| 🚦 | [当前状态](status.zh.md) | 想知道哪些真的能用，是怎么测的 |
| 🗺️ | [路线图](roadmap.zh.md) | 想知道接下来做什么，按什么顺序 |
| 📅 | [开发日志](journal/README.zh.md) | 想知道每个工作日发生了什么 |
| 🐛 | [踩坑记录](journal/pitfalls/README.zh.md) | 想知道哪里出过错，学到了什么 |
| 📷 | [照片](photos/README.zh.md) | 想看小车一步步变成什么样 |
| 🛠️ | [设置说明](setup.zh.md) | 想连接手柄和激光雷达 |
| 📖 | [术语表](glossary.zh.md) | 遇到不懂的词 |
| 🎨 | [插图](assets/README.zh.md) | 想知道这些页面上的图是怎么画的 |

**给工程师看的**传感器详细资料，在 `sensors/` 里：

| | 页面 | 内容 |
| :-: | --- | --- |
| 🔓 | [STP-23L 数据格式](sensors/stp23l-protocol.zh.md) | 从原始数据推出的每个字节的含义 |
| 🧪 | [STP-23L 测试计划](sensors/stp23l-test-plan.zh.md) | 怎么弄清传感器什么时候会失效，已经测了什么 |
| 📡 | [RPLIDAR C1 资料](sensors/rplidar-c1.zh.md) | 已确认的事实和接下来的八个步骤 |

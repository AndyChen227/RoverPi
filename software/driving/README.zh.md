<!-- software/driving/: motors and PS5 controller -->

<p align="right"><a href="README.md"><img src="../../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [💻 软件](../README.zh.md) › 🎮 驾驶</sub>

# 🎮 驾驶程序

这些程序负责转动电机和读取 PS5 手柄。运行会让轮子动的程序之前，请先看[安全步骤](../README.zh.md#safety)。

## 🧱 两个共用的基础文件

它们不需要直接运行，由其他程序调用。

```mermaid
flowchart LR
    P["🎮 手柄"] --> I["<b>rover_input.py</b><br/>摇杆 → 一个词"] --> T["<b>test_gamepad_…</b><br/>把这个词传下去"] --> R["<b>rover_pins.py</b><br/>词 → 电机信号"] --> M["🛞 车轮"]
```

| | 文件 | 作用 |
| :-: | --- | --- |
| 📍 | `rover_pins.py` | 记录树莓派哪个引脚控制哪个电机，并提供简单的命令：前进、后退、左转、右转、停止。换方向之前会先断电 0.05 秒，保护电子元件 |
| 🕹️ | `rover_input.py` | 读取左摇杆，把位置变成一个词，比如"前进"。它会忽略很小的晃动，也能发现手柄断开 |

## ▶️ 七项检查，从最安全到完整驾驶

| # | 文件 | 会发生什么 | 真车测试 |
| :-: | --- | --- | --- |
| 1 | `test_gamepad_input.py` | 打印摇杆方向，**轮子不动** | ✅ 8 月 16 日 |
| 2 | `test_motor_channel1.py` | 左侧轮子前进 1 秒 | ✅ 8 月 16 日 |
| 3 | `test_gamepad_motor_left.py` | 摇杆只控制左侧轮子 | ✅ 8 月 10 日；8 月 16 日加大摇杆忽略范围后还没有重跑 |
| 4 | `test_motor_channel2.py` | 右侧轮子前进 1 秒 | ✅ 8 月 16 日 |
| 5 | `test_motor_channel2_backward.py` | 右侧轮子后退 1 秒 | ✅ 8 月 16 日 |
| 6 | `test_all_motors.py` | 四个轮子：前进、停、后退、停 | ✅ 8 月 16 日 |
| 7 | `test_gamepad_all_motors.py` | **用手柄完整驾驶** | ✅ 8 月 16 日，在木地板上连续约 10 分钟 |

第 1–6 项是在轮子架空时运行的。

## 🕹️ 摇杆怎么变成动作

<img src="../../docs/assets/stick.zh.svg" alt="左摇杆示意图：上是前进，下是后退，左右是原地转，中间小方块是停止" width="80%">

<img src="../../docs/assets/steering.zh.svg" alt="前进：两侧都向前。后退：两侧都向后。原地左转：左侧向后，右侧向前。原地右转：相反。停止：两侧都不动" width="100%">

摇杆会报告两个 0 到 255 的数字，128 是正中间。

1. 两个方向离中间都不到 35：**停止**。这叫"死区"，所以松开摇杆时小车不会动。
2. 否则，推得最多的方向说了算。主要往前推就前进，主要往旁边推就原地转。

如果手柄消失，程序会停止两侧电机。摇杆保持不动时不会发送任何数据，所以单纯没有消息并不会让小车停下。

## 🔧 常见修改

| | 想改什么 | 在哪里 |
| :-: | --- | --- |
| 🎮 | 手柄地址（重新连接后可能变化） | `rover_input.py` 里的 `GAMEPAD`；[怎么查](../../docs/setup.zh.md#controller-address) |
| 🏎️ | 速度 | `rover_pins.py` 里的 `SPEED`。目前只测试过 30% |
| 📍 | 改线后的引脚 | `rover_pins.py` 开头，以及[接线页](../../hardware/wiring.zh.md) |

8 月 16 日为什么做这些安全改动：[当天日志](../../docs/journal/2026-08-16-safety-and-shared-modules.zh.md)。

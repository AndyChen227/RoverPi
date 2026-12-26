<p align="right"><a href="dualsense-input.md"><img src="../../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../../README.zh.md) › [🧭 文档](../../README.zh.md) › [📅 开发日志](../README.zh.md) › [🐛 踩坑记录](README.zh.md) › DualSense 输入：`jstest`、`evdev` 与会变的 `eventX`</sub>

# DualSense 输入：`jstest`、`evdev` 与会变的 `eventX`

> 🎮 **看起来**：手柄不见了，方向还好像反了。<br>
> 💡 **其实是**：它的地址会变，而且两个工具的数字不一样。

## 现象

- 之前使用 `/dev/input/event11` 的脚本，在重新连接后打不开手柄了。
- 把 `jstest` 里看到的数值当成 Python `evdev` 的数值来理解时，摇杆方向好像反了。

## 根本原因

### 1. Linux 的 event 编号是动态的

`/dev/input/event11` 只描述了某一次连接，不是手柄的永久身份。重新连接或重启后可能分配到不同的 `eventX`。DualSense 还会分别显示为主手柄、运动传感器和触摸板三个接口。

查看当前设备：

```bash
cat /proc/bus/input/devices | grep -A 8 "DualSense Wireless Controller"
```

使用主手柄那一项，通常是同时包含 `js0` 和 `eventX` 的那一行。不要选运动传感器或触摸板。

### 2. `jstest` 和 `evdev` 的数值范围不同

| 读取方式 | 上/前 | 居中 | 下/后 |
|---|---:|---:|---:|
| `jstest` Y | `-32767` | `0` | `+32767` |
| Python `evdev ABS_Y` | ≈ `0` | ≈ `128` | ≈ `255` |

实测的 `evdev ABS_X` 范围是：左 ≈ `0`，居中 ≈ `128`，右 ≈ `255`。

两种结果都可以是对的，因为它们来自不同的 Linux 接口和表示方式。把一个工具的阈值或正负号照搬到读取另一个接口的代码里，就会出错。

## 目前的安全做法

Python 测试程序读取的是 `evdev`，所以使用中心值 `128` 和一个死区。`ABS_Y` 数值低表示前进，数值高表示后退，中间范围表示停止。

## 差速驱动说明

- 前进：两侧都朝小车前方转。
- 后退：两侧都朝小车后方转。
- 原地左转：左侧后退，右侧前进。
- 原地右转：左侧前进，右侧后退。
- 以后可以用模拟量混控让一侧比另一侧慢，转弯会更平滑。

五个动作现在都已实测。前进、后退和停止于 2026 年 8 月 10 日验证；两个原地转向在之后的一次驾驶中验证。

## 以后的改进

用基于主手柄身份和能力的自动发现，代替固定的 event 路径。加入输入超时或断线处理，在手柄事件停止时立即停止两个 PWM 通道。

<p align="right"><a href="2026-08-10-four-wheel-driving.md"><img src="../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › [📅 开发日志](README.zh.md) › 2026-08-10 · 四轮行驶，手柄控制</sub>

# 2026-08-10 · 四轮行驶，手柄控制

> 🎮 **一句话**：四个轮子都动了，由 PS5 手柄控制。

## 今日里程碑

RoverPi 从“只验证一个电机驱动通道”推进到了“两路驱动、四轮前进/后退/停止均已实测”，并且已由 PS5 DualSense 左摇杆实际控制四轮前进、后退和停止。

## 按顺序完成的工作

1. 重新连接 DualSense，并排查之前的 `event11` 为什么消失。
2. 确认 `/dev/input/eventX` 会在重连或重启后动态变化。
3. 区分两套摇杆数值：`jstest` 前推为 `-32767`、居中为 `0`、后拉为 `+32767`；Python `evdev ABS_Y` 前推约为 `0`、居中约为 `128`、后拉约为 `255`。
4. 用 DualSense 控制左侧 Channel 1 前进、停止和后退。
5. 确认左侧实际前进极性为 `INA1 off / INB1 on`。
6. 接入并测试 Channel 2：PWM=BCM13、A=BCM5、B=BCM6。
7. 验证右侧前进、停止和后退，实际前进极性为 `INA2 on / INB2 off`。
8. 让四轮以 30% PWM 完成前进 → 停止 → 后退 → 停止。
9. 用 DualSense `ABS_Y` 实际控制四轮前进、后退和停止。
10. 加入 `ABS_X` 左右原地差速转向函数。

## 已验证的 GPIO 与极性

| 侧 | PWM | A | B | 前进 | 后退 |
|---|---:|---:|---:|---|---|
| 左侧 / Channel 1 | BCM12 | BCM23 | BCM24 | A 关，B 开 | A 开，B 关 |
| 右侧 / Channel 2 | BCM13 | BCM5 | BCM6 | A 开，B 关 | A 关，B 开 |

## 已实测

- 左侧 Channel 1 前进、后退、停止。
- 右侧 Channel 2 前进、后退、停止。
- 四轮定时前进、停止、后退、停止。
- DualSense 控制四轮前进、后退、停止。

## 只实现、尚未实测

- 左转：左侧后退，右侧前进。
- 右转：左侧前进，右侧后退。
- 当前离散控制中，X 轴转向命令优先于 Y 轴。

在完成架空测试和受控地面测试之前，不能把左右转写成已完成能力。

## 调试经验

- `event11` 不是永久设备名；重连后必须重新查找，后续需要自动发现设备。
- `jstest` 与 `evdev` 虽然读取同一个摇杆，但数值范围和方向表示不同；阈值必须与实际使用的 API 匹配。

## 下一步

先架空实测左右转，再加入手柄自动发现、断线/输入超时安全停止以及无 SSH 独立运行。安全行为稳定后，再把验证过的控制逻辑提取到正式 `src/` 模块。

---

<p align="center"><sub><a href="2026-08-09-gamepad-input.zh.md">← 上一篇</a> &nbsp;·&nbsp; <a href="README.zh.md">📅 开发日志</a> &nbsp;·&nbsp; <a href="2026-08-16-safety-and-shared-modules.zh.md">下一篇 →</a></sub></p>

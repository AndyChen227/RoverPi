<p align="right"><a href="loose-fuse-holder.md"><img src="../../assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../../README.zh.md) › [🧭 文档](../../README.zh.md) › [📅 开发日志](../README.zh.md) › [🐛 踩坑记录](README.zh.md) › 松动的保险丝，看起来完全像软件 bug</sub>

# 松动的保险丝，看起来完全像软件 bug

> 🧯 **看起来**：新代码不能让轮子转动。<br>
> 💡 **其实是**：保险丝松了。

## 现象

一次验证测试中，连续运行了三个电机测试：

| 测试 | 结果 |
|---|---|
| `test_motor_channel2.py`：右侧，两个电机 | ✅ 转动 |
| `test_motor_channel2_backward.py`：右侧，两个电机 | ✅ 转动 |
| `test_all_motors.py`：全部四个电机 | ❌ 正确打印了 `FORWARD`、`STOP`、`BACKWARD`，但没有一个轮子转动 |

程序没有报错，也没有异常信息。每条打印都按时出现，只是轮子不转。

## 为什么看起来像软件问题

当时正在验证刚重构的代码，而成功的两个测试和失败的测试走的是不同的代码路径：单通道测试调用 `left_only()` / `right_only()`，四轮测试调用 `forward()` 和 `backward()`，会经过 `_apply()`。这个函数从未在硬件上跑过。新路径失败、旧路径正常，是一条非常有说服力的错误线索。

## 怎么定位的

关键的一步是完全绕开新模块，用一条内联命令，按最初已经验证过的写法直接操作引脚：

```bash
python3 -c "
from gpiozero import PWMOutputDevice, DigitalOutputDevice
from time import sleep
PWM1=PWMOutputDevice(12); INA1=DigitalOutputDevice(23); INB1=DigitalOutputDevice(24)
PWM2=PWMOutputDevice(13); INA2=DigitalOutputDevice(5);  INB2=DigitalOutputDevice(6)
sleep(3)
INA1.off(); INB1.on(); INA2.on(); INB2.off()
PWM1.value=0.30; PWM2.value=0.30
sleep(1)
PWM1.value=0; PWM2.value=0
"
```

这条命令同样不转。既然这段代码已知可用，问题就一定在电路，而不在逻辑。

## 真正原因

串联保险丝在保险丝座里松了。接触电阻还能承受两个电机的电流，但在四个电机更大的启动电流下会时断时续。重新插紧后一切正常，三个测试全部通过。

## 教训

**硬件故障会挑负载。** "两个电机能转，四个不能"听起来像电流不够，也确实是，但原因可能是接触不良，而不是电池没电。先检查连接，再判断是不是 LiPo 没电了。

**新代码失败时，先在同一套硬件上重跑已知可用的代码。** 一条内联命令就区分了"我的新模块坏了"和"车根本没通电"。没有这一步，接下来的一个小时都会花在阅读一个从来没有错的函数上。

**没有声音也是线索。** 电机完全没有声音。驱动板收到信号但供不上电流时，通常会有一点响动；完全安静说明问题在更上游的供电侧。

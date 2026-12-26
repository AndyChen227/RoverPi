<!-- software/: Python programs that run on the car -->

<p align="right"><a href="README.md"><img src="../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../README.zh.md) › 💻 软件</sub>

# 💻 软件

这里是运行在小车树莓派上的 Python 程序。每个程序都很小，只检查一件事，这样出了问题很容易定位。

```mermaid
flowchart LR
    PAD["🎮 PS5 手柄"] --> D["<b>driving/</b><br/>决定怎么动"] --> W["🛞 电机和车轮"]
    LAS["📏 车头激光传感器"] --> LI["<b>lidar/</b><br/>算出距离"] --> SCR["🖥️ 屏幕和测试表格"]
    LI -.->|"下一个目标：撞墙前停住"| D
```

| | 文件夹 | 简单来说 | 会让轮子动吗？ |
| :-: | --- | --- | :-: |
| 🎮 | [`driving/`](driving/README.zh.md) | 转动电机、读取 PS5 手柄、驾驶小车 | 会 |
| 📡 | [`lidar/`](lidar/README.zh.md) | 读取车头的激光测距传感器 | 不会 |

`driving/` 里的文件名以 `test_` 开头，因为每个程序都是一次**动手的硬件检查**。它们不是自动运行的软件测试，需要有人运行并看着小车。

## ▶️ 运行程序

在树莓派上，从仓库最上层文件夹运行：

```bash
pip install -r software/requirements.txt         # 只需一次
python3 software/driving/test_gamepad_input.py   # 例子：只打印摇杆方向
```

要先连接手柄，方法见[设置说明](../docs/setup.zh.md)。

<a id="safety"></a>

## ⚠️ 运行会让轮子动的程序之前

1. 对照[接线页](../hardware/wiring.zh.md)检查接线。
2. 检查电池、保险丝、开关和线缆。
3. 把四个轮子架空，远离人和线缆。
4. 主电源开关放在手边。Ctrl+C 只能停止程序，真正断电要靠开关。
5. 速度保持在 30%。

## 📏 代码是怎么组织的

- **每个事实只写在一个地方。** 引脚编号只在 `rover_pins.py`，手柄参数只在 `rover_input.py`，激光数据格式在 `rover_lidar.py`。（两个早期的激光脚本 `lidar_frame_probe.py` 和 `lidar_live.py` 仍带着自己的一份。）
- **还没有任何代码判断"前面有障碍"。** 这需要一些我还没测的数据，比如刹车距离。
- **360° 激光雷达还没有自己的程序。** 它是用厂家的演示程序测试的，见 [RPLIDAR C1 资料](../docs/sensors/rplidar-c1.zh.md)。

`requirements.txt` 列出这些程序需要的额外 Python 软件包。

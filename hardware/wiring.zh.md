<p align="right"><a href="wiring.md"><img src="../docs/assets/lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../README.zh.md) › [🔌 硬件](README.zh.md) › 🧵 接线</sub>

# 🧵 接线

十根细线把树莓派的命令送到电机驱动板。只看这一页，就能从零把它们全部插回去。

> [!CAUTION]
> **先全部断电：** 关掉电机总开关或拔掉电池，树莓派关机并拔掉电源。两根 `V` 线接 **3.3 V**（1 号和 17 号针），**绝对不要**接到 5 V 的 2 号和 4 号针。

## 📋 十根线

驱动板的接口有两排，每排五个针。每一排控制小车的一侧。

| 哪一侧 | 驱动板上的标记 | 作用 | 树莓派针脚 | GPIO 编号 |
| --- | :-: | --- | :-: | :-: |
| 🟦 **左侧轮子**<br>下排，通道 1 | `V` | 给驱动板的信号部分供电 | **17** | 3.3 V |
| | `P1` | 速度 | **32** | 12 |
| | `A1` | 方向 A | **16** | 23 |
| | `B1` | 方向 B | **18** | 24 |
| | `G` | 地线（共同的参考点） | **34** | GND |
| 🟧 **右侧轮子**<br>上排，通道 2 | `V` | 给驱动板的信号部分供电 | **1** | 3.3 V |
| | `P2` | 速度 | **33** | 13 |
| | `A2` | 方向 A | **29** | 5 |
| | `B2` | 方向 B | **31** | 6 |
| | `G` | 地线（共同的参考点） | **39** | GND |

"针脚"是在板子上的位置，"GPIO 编号"是[代码](../software/driving/README.zh.md)里用的名字。插线时看驱动板上印的标记，不要看颜色，线的颜色从来没有记录过。

## 📍 针脚在哪里

1 号针在**离 USB 口和网口最远**的一端。在树莓派上运行 `pinout` 可以看到同样的图。

<table>
  <tr><th colspan="4" align="center">▲ 1 号针这一端 · 远离 USB 口</th></tr>
  <tr><th align="right">内侧一排 · 单数</th><th align="center">针</th><th align="center">针</th><th align="left">外侧一排 · 靠板边 · 双数</th></tr>
  <tr><td align="right">🟧 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>1</kbd></td><td align="center">2</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO2</sub></td><td align="center"><sub>3</sub></td><td align="center">4</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO3</sub></td><td align="center"><sub>5</sub></td><td align="center"><sub>6</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO4</sub></td><td align="center"><sub>7</sub></td><td align="center"><sub>8</sub></td><td><sub>GPIO14</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>9</sub></td><td align="center"><sub>10</sub></td><td><sub>GPIO15</sub></td></tr>
  <tr><td align="right"><sub>GPIO17</sub></td><td align="center"><sub>11</sub></td><td align="center"><sub>12</sub></td><td><sub>GPIO18</sub></td></tr>
  <tr><td align="right"><sub>GPIO27</sub></td><td align="center"><sub>13</sub></td><td align="center"><sub>14</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO22</sub></td><td align="center"><sub>15</sub></td><td align="center"><kbd>16</kbd></td><td>🟦 <b>A1</b> <sub>GPIO23</sub></td></tr>
  <tr><td align="right">🟦 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>17</kbd></td><td align="center"><kbd>18</kbd></td><td>🟦 <b>B1</b> <sub>GPIO24</sub></td></tr>
  <tr><td align="right"><sub>GPIO10</sub></td><td align="center"><sub>19</sub></td><td align="center"><sub>20</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO9</sub></td><td align="center"><sub>21</sub></td><td align="center"><sub>22</sub></td><td><sub>GPIO25</sub></td></tr>
  <tr><td align="right"><sub>GPIO11</sub></td><td align="center"><sub>23</sub></td><td align="center"><sub>24</sub></td><td><sub>GPIO8</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>25</sub></td><td align="center"><sub>26</sub></td><td><sub>GPIO7</sub></td></tr>
  <tr><td align="right"><sub>GPIO0</sub></td><td align="center"><sub>27</sub></td><td align="center"><sub>28</sub></td><td><sub>GPIO1</sub></td></tr>
  <tr><td align="right"><sub>GPIO5</sub> <b>A2</b> 🟧</td><td align="center"><kbd>29</kbd></td><td align="center"><sub>30</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO6</sub> <b>B2</b> 🟧</td><td align="center"><kbd>31</kbd></td><td align="center"><kbd>32</kbd></td><td>🟦 <b>P1</b> <sub>GPIO12</sub></td></tr>
  <tr><td align="right"><sub>GPIO13</sub> <b>P2</b> 🟧</td><td align="center"><kbd>33</kbd></td><td align="center"><kbd>34</kbd></td><td>🟦 <b>G</b> <sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO19</sub></td><td align="center"><sub>35</sub></td><td align="center"><sub>36</sub></td><td><sub>GPIO16</sub></td></tr>
  <tr><td align="right"><sub>GPIO26</sub></td><td align="center"><sub>37</sub></td><td align="center"><sub>38</sub></td><td><sub>GPIO20</sub></td></tr>
  <tr><td align="right"><sub>GND</sub> <b>G</b> 🟧</td><td align="center"><kbd>39</kbd></td><td align="center"><sub>40</sub></td><td><sub>GPIO21</sub></td></tr>
  <tr><th colspan="4" align="center">▼ USB 和网口这一端</th></tr>
</table>

**好记的办法：** 🟧 右侧只用内侧一排（1、29、31、33、39）。🟦 左侧用外侧一排（16、18、32、34），再加上 17 号针。

## ✅ 插好之后

1. 数一数，**正好十根**线，5 V 的 2 号和 4 号针上什么都没有。
2. 把四个轮子架空，再通电。
3. 依次运行这些[检查](../software/driving/README.zh.md)：`test_motor_channel1.py`（左侧前进）、`test_motor_channel2.py`（右侧前进）、`test_all_motors.py`（四个轮子）。

| 看到的现象 | 最可能的原因 |
| --- | --- |
| 动的是另一侧 | 两排插反了 |
| 侧对了，方向反了 | 那一侧的 `A` 和 `B` 插反了 |
| 完全不动，也没有声音 | `V` 或 `G` 松了，或者电机没有电，比如[保险丝松了](../docs/journal/pitfalls/loose-fuse-holder.zh.md) |

## 🔁 哪些信号对应哪个动作

| 动作 | A1 | B1 | A2 | B2 |
| --- | :-: | :-: | :-: | :-: |
| 停止 | 关 | 关 | 关 | 关 |
| 前进 | 关 | **开** | **开** | 关 |
| 后退 | **开** | 关 | 关 | **开** |
| 原地左转 | **开** | 关 | **开** | 关 |
| 原地右转 | 关 | **开** | 关 | **开** |

五个动作都在真车上以 30% 速度测试过。两侧的"前进"信号相反，是因为左右电机的安装方向相反。

## 📝 哪些已经确认

六根信号线通过实际行驶验证过。四根 `V` 和 `G` 线来自当初插线那天的记录，3.3 V 供电还没有用万用表测过。2026 年 9 月 12 日之前，这一页错误地只列了七根线：[事情经过](../docs/journal/pitfalls/control-wiring-recorded-as-seven-wires.zh.md)。

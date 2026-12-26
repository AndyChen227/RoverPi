<!-- docs/assets/: the drawings used on the pages -->

<p align="right"><a href="README.md"><img src="lang-zh.svg" alt="中文 · Switch to English" height="34"></a></p>

<sub>[🏠 首页](../../README.zh.md) › [🧭 文档](../README.zh.md) › 🎨 插图</sub>

# 🎨 插图

这些页面上的示意图都由一个小程序 `draw.py` 画出来，中英文各一份。想改图就改程序再运行一次，不用手动修改图片。

| | 图 | 说明什么 |
| :-: | --- | --- |
| <img src="car-parts.zh.svg" alt="小车组成" width="200"> | `car-parts` | 车上有什么 |
| <img src="progress.zh.svg" alt="进度" width="200"> | `progress` | 项目做到哪了 |
| <img src="steering.zh.svg" alt="转弯" width="200"> | `steering` | 小车怎么转弯 |
| <img src="stick.zh.svg" alt="摇杆" width="200"> | `stick` | 手柄摇杆怎么控制小车 |
| <img src="sensors-view.zh.svg" alt="传感器视野" width="200"> | `sensors-view` | 两个激光传感器各看到什么 |
| <img src="blind-spot.zh.svg" alt="盲区" width="200"> | `blind-spot` | 车头传感器只能覆盖多小的范围，按真实比例画 |
| <img src="message.zh.svg" alt="传感器消息" width="200"> | `message` | 一条传感器消息里有什么 |

`folder-*.svg` 是首页的三个文件夹图，也由 `draw.py` 画出。`lang-*.svg` 是语言切换按钮，来自我的 AI-Pet-Car 项目。

## 🔄 更新进度图

1. 在 [`docs/roadmap.zh.md`](../roadmap.zh.md) 里勾选一项，英文版里也勾选同一项。
2. 在仓库最上层文件夹运行下面的命令，它会重新数一遍并重画所有图：

```bash
python docs/assets/draw.py
```

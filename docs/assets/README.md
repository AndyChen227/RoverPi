<!-- docs/assets/: the drawings used on the pages -->

<p align="right"><a href="README.zh.md"><img src="lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › 🎨 Illustrations</sub>

# 🎨 Illustrations

The drawings on these pages are made by one small program, `draw.py`, once in English and once in Chinese. Change the program and run it again instead of editing the pictures by hand.

| | Drawing | What it explains |
| :-: | --- | --- |
| <img src="car-parts.en.svg" alt="Car parts" width="200"> | `car-parts` | What is on the car |
| <img src="progress.en.svg" alt="Progress" width="200"> | `progress` | How far the project is |
| <img src="steering.en.svg" alt="Steering" width="200"> | `steering` | How the car turns |
| <img src="stick.en.svg" alt="Stick" width="200"> | `stick` | What the controller's stick does |
| <img src="sensors-view.en.svg" alt="Sensor view" width="200"> | `sensors-view` | What each laser sensor sees |
| <img src="blind-spot.en.svg" alt="Blind spot" width="200"> | `blind-spot` | How little the front sensor covers, to scale |
| <img src="message.en.svg" alt="Sensor message" width="200"> | `message` | What one sensor message contains |

`folder-*.svg` are the three folder pictures on the home page, also made by `draw.py`. `lang-*.svg` are the language buttons, taken from my AI-Pet-Car project.

## 🔄 Updating the progress picture

1. Tick a box in [`docs/roadmap.md`](../roadmap.md), and the same one in its Chinese version.
2. Run this from the top folder. It counts the boxes and redraws everything:

```bash
python docs/assets/draw.py
```

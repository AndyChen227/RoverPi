<p align="right"><a href="status.zh.md"><img src="assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › [🧭 Docs](README.md) › 🚦 Current status</sub>

# 🚦 Current status

<sub>Last updated: September 12, 2026</sub>

**The rule here:** something counts as working only after it was tested on the real car.

| ✅ Working | ⚠️ Partly known | ⏳ Not built yet |
| :-: | :-: | :-: |
| **9** | **3** | **6** |
| 🟩🟩🟩🟩🟩🟩🟩🟩🟩 | 🟨🟨🟨 | ⬜⬜⬜⬜⬜⬜ |

## ✅ Tested and working

| | What | How it was tested |
| :-: | --- | --- |
| 🚗 | Forward, backward, stop | Each side alone, then all four wheels, then with the controller |
| 🔄 | Spinning left and right in place | With the controller, on a wood floor |
| 🛣️ | Driving on the ground | About 10 minutes without a break, wood floor, 30% speed (Aug 16) |
| 🛑 | Safety stop when the controller disconnects | Controller switched off while driving on the floor: all wheels stopped immediately |
| ⏸️ | Pause before reversing | 0.05 seconds without power before every change of direction |
| 📏 | Front laser sensor: distance | 300 mm read as 298 mm, 160 mm read as 163 mm (Sep 4) |
| 🔦 | Front laser sensor: beam width | At most 2 mm wide at 300 mm |
| 🔌 | 360° scanner: connection | Found by the Raspberry Pi, reports good health (Sep 10–11) |
| 🧭 | 360° scanner: direction | 0° points to the front of the car, angles increase clockwise |

## ⚠️ Partly known

| | What | What is missing |
| :-: | --- | --- |
| 📏 | 360° scanner: distance | Within about 15 mm at two distances; more distances are needed |
| ➡️ | Driving in a straight line | No drift was noticed, but a person was steering the whole time. It has to be measured without steering |
| 🧭 | The "forward" of the scanner | It points to the front end of the car, but this was not yet compared with the direction the car drives |

## ⏳ Not built yet

- Finding the controller automatically (its address is typed in by hand today)
- Starting and running without a computer connected over the network
- Stopping before obstacles
- Reading the wheel encoders, keeping speed steady, knowing the car's position
- My own program for the 360° scanner
- Self-driving

## 🔦 One limit that shapes the design

<img src="assets/blind-spot.en.svg" alt="Drawn to scale: a 3 mm beam in the middle of the 230 mm the car needs; the wall is found, a chair leg 2 cm to the side is missed" width="100%">

At a stopping distance of 500 mm, the front sensor's beam is about 3 mm wide, while the car is 230 mm wide. **It checks only about 1.4% of the space the car needs.** It will find a wall or a closed door. A chair leg 2 cm to the side, a cable on the floor or the edge of a half-open door stays invisible.

So a stop based on this sensor alone may only be called "stops for walls straight ahead", never "avoids obstacles". Believing it sees more than it does would be the real danger.

The sensor also reports a "confidence" value, but it stayed at 100 even when the distance was wrong by more than 200 mm. It cannot be used as a warning sign. Details: [test day, September 4](journal/2026-09-04-lidar-characterization.md).

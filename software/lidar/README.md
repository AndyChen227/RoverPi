<!-- software/lidar/: front laser sensor -->

<p align="right"><a href="README.zh.md"><img src="../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [💻 Software](../README.md) › 📡 Laser sensor</sub>

# 📡 Laser sensor programs

These programs read the **STP-23L**, the small laser sensor at the front of the car. It works like a laser tape measure: it reports the distance to one point straight ahead. The programs only read data and never move the wheels, so run them with the motor power off.

| | File | What it does | When to use it |
| :-: | --- | --- | --- |
| 🧱 | `rover_lidar.py` | Shared building block: finds the sensor, cuts its data stream into messages and turns them into distances | Used by `lidar_characterize.py`; you do not run it |
| 👀 | `lidar_live.py` | Shows the distance on screen, updating continuously | A quick look: "is it working?" |
| 📋 | `lidar_characterize.py` | Records one labeled measurement and saves the result as a row in a table | A real test that has to be checked later |
| 💾 | `lidar_raw_dump.py` | Saves two seconds of raw data | First step of decoding; shows that data arrives |
| 🕰️ | `lidar_frame_probe.py` | Compares two candidate positions for the distance value | Second step of decoding. **Kept as history:** its offsets were later corrected, so do not reuse them |

All of them ran successfully: `lidar_characterize.py` on the car on September 4, the other three on the desk on August 21. The comments and on-screen text in these files are in Chinese.

## ▶️ Examples

From the top folder of the repository:

```bash
python3 software/lidar/lidar_live.py
python3 software/lidar/lidar_characterize.py --label A2-tape-600 --truth 600
```

The second line means "the tape measure says 600 mm; record what the sensor says". It adds a row to `data/lidar/characterization.csv`, created where you run it.

## 🔢 What the sensor sends

Ten times a second, the sensor sends one message with twelve distance measurements inside. `rover_lidar.py` finds where each message starts and reads the distances out of it.

<img src="../../docs/assets/message.en.svg" alt="One 195-byte message: a start, twelve measurements of 15 bytes, and an end; each measurement begins with the distance" width="100%">

## 📖 Read more

- [How the sensor's data is laid out](../../docs/sensors/stp23l-protocol.md)
- [The test plan](../../docs/sensors/stp23l-test-plan.md) and [the first results](../../docs/journal/2026-09-04-lidar-characterization.md)

None of this works with the other sensor, the 360° [RPLIDAR C1](../../docs/sensors/rplidar-c1.md), which speaks a different language.

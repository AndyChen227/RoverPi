<p align="right"><a href="2026-08-21-stp23l-protocol-decoding.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 21, 2026</sub>

# Aug 21, 2026 · Decoding the STP-23L serial protocol

> 📡 **In short:** Worked out the front sensor's data format from raw bytes.

## What this session set out to do

Bring up the LDROBOT STP-23L single-point laser rangefinder far enough to
produce trustworthy millimetre readings on the bench. No bracket had arrived
yet, so nothing was mounted on the rover and the motor supply stayed
disconnected for the whole session. This is deliberately the same rule the
project has used since the first motor test: verify one subsystem at a time,
with the other subsystems switched off.

## Electrical bring-up

The module was connected through the supplied USB-serial adapter rather than
the Raspberry Pi GPIO header. Two reasons, in order of importance:

1. A USB plug cannot be inserted incorrectly. The GPIO header can, and the
   cost of a mistake there is a damaged Pi.
2. The GPIO route also needs the serial console disabled, so a first attempt
   there would have had four possible causes of failure instead of one.

The datasheet resolved a concern recorded earlier in the roadmap: the module's
**supply** is 5 V, but its **TX line is 3.3 V logic** (3.5 V maximum), so the
data line is safe for the Pi's GPIO. The 5 V tolerance concern still applies to
the wheel encoders in Phase 2 and must not be confused with this.

| Item | Value |
| --- | --- |
| USB device | `1a86:55d4` QinHeng Electronics USB Single Serial |
| Kernel driver | `cdc_acm` (no vendor driver needed) |
| Device node | `/dev/ttyACM0`, group `dialout` |
| Serial settings | 230400 baud, 8N1, no flow control |
| Direction | Transmit only; the module's RX is factory-use and accepts no commands |

Because the module streams unprompted, the first test could be as simple as
opening the port and counting bytes.

## Finding the frame structure

`tests/lidar_raw_dump.py` captured two seconds of raw bytes and printed hex.
Three numbers agreed and gave the whole structure away:

- `AA AA AA AA` appeared at offset 0 and again at offset 195 → **frame length 195 bytes**
- 1945 bytes/second ÷ 195 = **9.97 frames per second**
- The datasheet states a 120 Hz sampling rate, and 120 ÷ 10 = **12 points per frame**

180 bytes of the 195 are therefore measurement data, at **15 bytes per point**.

## Which field is the distance

`tests/lidar_frame_probe.py` was pointed at a target at three measured
distances. Two `uint16` candidates were tracked:

| Tape measure | Candidate A | Candidate B |
| --- | --- | --- |
| 300 mm | 434.5 | **372.1** |
| 600 mm | 436.0 | **602.4** |
| 1000 mm | 439.8 | **995.7** |

Candidate B follows the tape measure. Candidate A is pinned near 435 regardless
of distance and is the `reftof` internal reference channel — a fixed-length
optical path inside the module used for temperature self-calibration.

Correcting the grid alignment (points begin at frame offset **10**, not 8)
produced a fully self-consistent layout:

```
frame[0:4]     AA AA AA AA        sync
frame[4:6]     00 02              packet type
frame[6:8]     00 00
frame[8:10]    B8 00 = 184        payload length
frame[10:190]  12 points x 15 B   measurement data
frame[190:194] uint32             timestamp
frame[194]     uint8              checksum
```

184 = 180 data bytes + 4 timestamp bytes, which is exactly the span between the
length field and the checksum. That the number falls out of the arithmetic is
the strongest evidence the layout is right.

Per point, `struct` format `<HHIBIH`:

| Offset | Size | Field | At 300 mm |
| --- | --- | --- | --- |
| 0 | 2 | distance, mm | 369 |
| 2 | 2 | noise | 37 |
| 4 | 4 | peak | 1193392 |
| 8 | 1 | confidence | 100 |
| 9 | 4 | intg | 17842 |
| 13 | 2 | reftof | 434 |

## Accuracy so far

600 mm read 602 (+0.3%) and 1000 mm read 996 (−0.4%). The 300 mm point read
372, which is 72 mm high. A wrong reference point would bias all three
equally, and it does not, so this is most likely a bad manual measurement
rather than short-range non-linearity. **It must be re-measured with a proper
tape once the bracket is fitted.**

Spread across the 12 points of a frame was 2–4 mm at all three distances.

## The twelve points are time samples, not directions

12 points per frame at 10 frames/second is the datasheet's 120 Hz sampling
rate. The points are twelve consecutive measurements of the same direction,
100 ms apart in total — not twelve angles. Taking their median is therefore a
100 ms temporal filter, and that, rather than the minimum, is the correct
default for the fusion step in the driver layer.

## Boundary testing: started, not finished

A first pass with `tests/lidar_live.py` produced four results, and on review
**three of them never reached a boundary at all**:

| Test | Observed | Assessment |
| --- | --- | --- |
| Aimed at "nothing" | 2000+, zeros 0/12, confidence 100 | Measured a real object ~2 m away; no-echo never achieved |
| Finger on the window | 1 mm, zeros 0/12, confidence 100 | Genuine sub-minimum behaviour; distinct from the above |
| Black bag at 1.2 m | Stable, confidence 100 | Limit not reached |
| Tilted target | Distance increased smoothly | Correct geometry, not a failure mode |

Only the near-contact test produced anything unusual, and it produced a value
(1 mm) clearly distinguishable from a long reading. **No invalid measurement
has yet been observed**, which is why the next session repeats this properly.

## Open questions carried forward

- **Is `confidence` usable?** It has read 100 in every condition tested so far,
  but every condition tested so far was a *successful* measurement. Concluding
  it is a dead field would be mistaking "no change observed" for "cannot
  change". Unresolved until a genuine failure is produced.
- **Does `intg` saturate?** It rose 17842 → 27926 → 40960 with distance, and at
  1000 mm all twelve points read exactly 40960 = 0xA000. Twelve independent
  adaptive measurements cannot land on the same round number by chance, so this
  looks like a ceiling. If it is, `intg` at maximum is an *early* warning that
  the reading is becoming unreliable — earlier than distance collapsing to zero.
- **What is the checksum algorithm?** Not yet identified. Frames are currently
  accepted on sync pattern and length alone.
- **What does a true no-echo return?** The single most important unknown. If
  no-echo and near-contact return the same value, the driver cannot distinguish
  "about to collide" from "clear road", and the two demand opposite responses.

## Design decision recorded now

Whatever the answer to the last question, the driver layer will treat any
unreadable, stale, or ambiguous measurement as **obstacle present, forward
motion refused**. Failing the other way would mean a dead sensor leaves the
rover unprotected while behaving indistinguishably from a healthy one. This is
the same reasoning as the disconnect watchdog added on August 16.

## Lesson

The first raw dump showed candidate A at 434 while the target happened to be
roughly 43 cm away. That coincidence made a constant internal reference look
exactly like a working distance field. Had it been accepted, the rover would
have believed an obstacle sat 43 cm ahead at all times, in every direction —
a fault that is very hard to diagnose once the sensor is bolted to a moving
vehicle. Three measurements at three distances took about ten minutes and
removed the possibility entirely.

See [`docs/journal/pitfalls/lidar-reftof-mistaken-for-distance.md`](pitfalls/lidar-reftof-mistaken-for-distance.md).

---

<p align="center"><sub><a href="2026-08-18-sensor-planning.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-22-lidar-installation.md">Next →</a></sub></p>

<p align="right"><a href="lidar-reftof-mistaken-for-distance.zh.md"><img src="../../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../../README.md) › [🧭 Docs](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › A constant field that looked exactly like a distance</sub>

# A constant field that looked exactly like a distance

> 📏 **It looked like:** A number looked exactly like the distance to the wall.<br>
> 💡 **It was:** It was a constant inside the sensor.

| Date | Part | Cost |
| --- | --- | --- |
| August 21, 2026 | STP-23L laser rangefinder, protocol decoding | caught in ten minutes; would have been very expensive later |

## What happened

The first raw capture from the STP-23L was taken with the module pointed at a
wall roughly 40–45 cm away. Slicing the frame on a 15-byte grid and reading the
first `uint16` of each point produced this:

```
point 0 : 184
point 1 : 434
point 2 : 435
point 3 : 433
...
point 11: 433
```

Eleven of twelve points agreed within 3 mm, and the value matched the estimated
distance to the wall. The grid alignment looked confirmed and the field looked
identified. The reading was announced as the distance.

## Why it was wrong

The field was `reftof` — an internal reference channel. A fraction of the laser
never leaves the module and travels a fixed-length path to the receiver, so the
value is constant by design and used for temperature self-calibration.

It reads about 434. The wall happened to be about 43 cm away.

Two further details made the mistake look well supported:

- **The stability was convincing.** A 3 mm spread across twelve points is
  exactly what a good measurement of a stationary flat target looks like. It is
  also what a hardware constant looks like. The evidence did not discriminate.
- **The grid was misaligned by two bytes**, which put `reftof` at the start of
  each slice instead of the end. The misalignment and the coincidence
  reinforced each other: the wrong offset produced a plausible number, and the
  plausible number confirmed the wrong offset.

The real distance field sits two bytes further along. Points actually begin at
frame offset 10, not 8, and the two bytes at offset 8 are the payload length
field — which had been read as a twelfth measurement of 184.

## How it was caught

Three measurements at three distances, taking about ten minutes:

| Tape measure | Candidate A | Candidate B |
| --- | --- | --- |
| 300 mm | 434.5 | 372.1 |
| 600 mm | 436.0 | 602.4 |
| 1000 mm | 439.8 | 995.7 |

One row proves nothing. Three rows settle it immediately: candidate A does not
move, candidate B tracks the tape.

## What it would have cost

A rover whose obstacle stop reads a constant 434 believes an obstacle sits
43 cm ahead permanently, in every direction, indoors and outdoors. It would
either refuse to move at all, or — if the threshold were set below 434 —
appear to work perfectly while providing no protection whatsoever.

The second case is far worse. It fails silently, it fails on a moving vehicle,
and every attempted diagnosis would start by suspecting the mounting, the
threshold, or the control loop, because the sensor readings look healthy.

## Lessons

1. **A single measurement cannot identify a field. It can only fail to
   contradict one.** Identification requires varying the input and confirming
   the output follows.

2. **Stability is not correctness.** A constant and a good measurement of a
   stationary target are indistinguishable while the target does not move. The
   test must move the target.

3. **A plausible value confirming a guessed offset is circular.** The
   misalignment survived because it produced a number that looked right. Two
   errors that support each other are harder to see than one error alone.

4. **Sensor fields are cheap to verify before mounting and expensive after.**
   Ten minutes on a desk, or hours chasing a phantom fault on a rover that
   looks fine.

<p align="right"><a href="2026-09-04-lidar-characterization.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Sep 4, 2026</sub>

# Sep 4, 2026 · What the mounted lidar can and cannot see

> 📡 **In short:** Tested the front sensor on the car: accurate, but its beam is needle-thin.

## What was run

Twelve labeled captures with `lidar_characterize.py`, motor power off, the
module in its installed forward-facing position. Every run appended a row to
`data/lidar/characterization.csv`; raw bytes are under `data/raw/` (gitignored).
One additional occlusion scan used `lidar_live.py`.

The tool itself behaved: 9.96–10.17 Hz against a 10 Hz nominal rate, **zero
dropped bytes and zero false syncs in every single run**. Port discovery by
USB VID/PID found the adapter without a hardcoded device node. This also
confirms, incidentally, that the cable route survived the August 22
installation intact.

`reftof` stayed within 436–439 across all twelve runs, consistent with the
434–440 seen on the bench. No drift alarm.

## Result 1 — Short-range accuracy is good, and the August 21 anomaly is closed

| Target | Tape | Reading | Error |
|---|---:|---:|---:|
| Black router, perpendicular | 160 mm | 163 mm | **+3 mm** |
| White A4, perpendicular | 300 mm | 298 mm | **−2 mm** |

The bench session on August 21 read 372 mm at a claimed 300 mm and left a +72 mm
non-linearity hypothesis open. Two clean perpendicular measurements now put the
short-range error at a few millimetres. **The bench reference distance was
wrong; the module is not non-linear at short range.** Group A of the trial plan
exists specifically to settle this, and it is settled.

## Result 2 — `confidence` has no diagnostic value

Across all twelve captures — including readings wrong by more than 200 mm —
the confidence field read **100 in every one of the 7,000-plus points sampled**.
It never varied. `zero_pct` was likewise 0.0% in every run.

An obstacle stop that gates on `confidence` or on the presence of zeros would
never have fired, in any condition produced today. Both fields are removed from
consideration as validity signals.

## Result 3 — `intg` tracks echo strength, not distance

The bench trend (17842 → 27926 → 40960 across 300/600/1000 mm) suggested
integration count rises with distance. Today's first capture broke that: a
**black router at 160 mm saturated `intg` at 40960 (100% of points)** while
returning a 2 mm spread and +3 mm accuracy.

The bench trend was an artifact of holding reflectivity constant. What `intg`
actually tracks is how weak the echo is, which is reflectivity **and** distance
together. Comparing the two saturating cases — black at 160 mm, white at
1000 mm — puts the router's 905 nm reflectivity at roughly 1/40 of white paper,
about 2%. Carbon black absorbs in the near infrared as well as the visible, so
black plastic is genuinely dark to this sensor in a way its visible colour only
partly predicts.

Two consequences:

- **Saturation alone is not a validity signal.** A perfectly good reading
  saturated it. A rule of the form "refuse forward motion when `intg` is
  maxed" would stop the rover for any dark object anywhere ahead.
- Predicted dark-target range, scaling as the square root of reflectivity:
  roughly 1.2 m against the 7.5 m specification. **Not yet measured** — B3 is
  still open.

## Result 4 — A tilt-error conclusion was reached and then retracted

Rotating a white A4 card at 300 mm produced a clean monotonic curve:

| Angle | Reading | Error | Frame spread |
|---:|---:|---:|---:|
| 0° | 298 mm | −2 mm | 11 mm |
| 30° | 403 mm | +103 mm | 10 mm |
| 45° | 428 mm | +128 mm | 16 mm |
| 60° | 466 mm | +166 mm | 27 mm |
| 75° | 532 mm | +232 mm | **194 mm** |

This was initially read as a systematic sensor bias in which tilt inflates the
reported distance — always in the dangerous direction, and invisible to every
status field. A follow-up holding the angle at roughly 45° and varying distance
against a large target refuted it:

| Tape | Reading | Error |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

The error changed sign at a constant angle. No sensor bias does that. The cause
is geometric: on a tilted target the phrase "the distance to the target" is not
defined until you know which point the beam strikes, and at 45° a lateral
aiming offset maps 1:1 into range error. Fitting the first table to
`error = offset × tan(angle)` implies aiming offsets of 178, 128, 96 and 62 mm —
all within hand-positioning error, and the monotonic shape falls out of `tan`
rather than out of the sensor.

**The tilt-bias conclusion is withdrawn.** Any real tilt effect is smaller than
the ±50 mm uncertainty of the setup. Written up separately in
[`docs/journal/pitfalls/tilt-error-was-aim-point-error.md`](pitfalls/tilt-error-was-aim-point-error.md).

What survives from the angle series: at 75° the **frame-to-frame** spread was
194 mm, with medians swinging between 365 and 557 mm. That is not a positioning
artifact — it is genuine instability at grazing incidence, and it is the one
degradation signal today that a driver layer could actually act on.

## Result 5 — The beam is a needle, and that is the finding that matters

An occlusion scan settled the beam width. A book was slid laterally across the
beam 300 mm from the emitting face, with a wall at 930 mm as the background.
The reading transitioned from 930 mm to 300 mm between the 51 and 53 mm marks:

> **Beam width ≤ 2 mm at 300 mm. Divergence ≤ 0.4°.**

The bound is set by the 2 mm push increment, so the true width may be smaller.

This rules out the competing explanation for the angle series — a 2 mm beam
cannot spill past an A4 sheet whose projected width at 75° is still 54 mm. The
beam was on the card throughout.

It also settles something larger. The chassis is 230 mm wide. At 500 mm ahead,
a plausible obstacle-stop distance, the beam is about 3 mm across:

> **The sensor inspects roughly 1.4% of the width the rover has to clear.**

It will find a wall or a closed door every time. A chair leg two centimetres off
the axis, a cable on the floor, the edge of a half-open door, or a foot will not
appear at all. This is not a defect; it is what a fixed single-point rangefinder
is. But it means the Phase 1 obstacle stop must be documented as *stops for
walls directly ahead*, never as *obstacle detection*. The dangerous failure is
not the 1.4% coverage — it is believing the coverage is higher.

The roadmap defers the servo-sweep decision until "the fixed sensor has
demonstrated where it falls short." It has now done so, with a number.

## What is still open

- Beam alignment: repeat the occlusion scan at 600 mm and compare centres
  against the chassis centreline. A beam aimed 2° off inspects a point 35 mm to
  the side at 1 m, which is worse than having no sensor.
- Offset A and height B (plan items P2, P3) — still unmeasured, and every
  threshold depends on A.
- B1 mirror no-echo, B3 dark-target range limit, B5 below-minimum: not run.
- Braking distance at 30% PWM: not run, and the threshold cannot be chosen
  without it.
- Checksum algorithm: still unknown; today's captures give plenty of material.

## Method note

Two capture files were taken with a target whose reference distance was
estimated rather than measured, and both produced misleading first
interpretations. Every subsequent run used a tape from the emitting face.
On tilted targets a tape is not sufficient — the aim point has to be known too,
which is why the occlusion scan came before any further angle work.

---

<p align="center"><sub><a href="2026-08-22-lidar-installation.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-09-10-rplidar-c1-bringup.md">Next →</a></sub></p>

<p align="right"><a href="stp23l-test-plan.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › STP-23L Characterization Plan</sub>

# STP-23L Characterization Plan

> 🧪 **In short:** a laser sensor can be wrong without saying so. This page lists the tests that show when that happens, before the car is allowed to rely on it.
>
> <img src="../assets/blind-spot.en.svg" alt="Drawn to scale: a 3 mm beam in the middle of the 230 mm the car needs; the wall is found, a chair leg 2 cm to the side is missed" width="100%">

**Status**: written 2026-09-03. **Partially run on 2026-09-04** — results
in [`docs/journal/2026-09-04-lidar-characterization.md`](../journal/2026-09-04-lidar-characterization.md).
This document remains the method; the journal is the record.

| Trial | Status |
| --- | --- |
| A1 300 mm perpendicular | ✅ 298 mm, −2 mm. Closes the August 21 +72 mm anomaly |
| A2–A5 600 mm and beyond | ⏳ not run |
| B1 mirror no-echo | ⏳ not run |
| B2 open-sightline no-echo | ⏳ not run |
| B3 dark-target range limit | ⏳ 160 mm works; limit not found. Predicted ≈1.2 m |
| B4 grazing incidence | ⚠️ run, then **retracted** — see [`docs/journal/pitfalls/tilt-error-was-aim-point-error.md`](../journal/pitfalls/tilt-error-was-aim-point-error.md). Must be repeated with a known aim point |
| B5 below minimum range | ⏳ not run |
| P2 offset A | ⏳ not measured |
| P3 height B | ⏳ not measured |
| Beam width | ✅ ≤ 2 mm at 300 mm, divergence ≤ 0.4° |
| Beam alignment | ⏳ second scan at 600 mm still needed |

> [!IMPORTANT]
> **Any trial with a tilted target must be preceded by an occlusion scan that
> locates the beam.** On a tilted surface the tape measures an assumed aim point
> while the sensor reports the actual one, and at 45° the two differ 1:1 in
> millimetres. This invalidated the first B4 attempt entirely.

---

## 1. Why this session exists

[`stp23l-protocol.md`](stp23l-protocol.md) §5 lists five open questions. Every one
of them blocks the obstacle stop, because an obstacle stop is a rule of the form
"if the reading means X, refuse forward motion" — and nobody yet knows what the
readings mean when the sensor fails.

| Open question | Which trials answer it |
| --- | --- |
| What does a true no-echo return? | B1 B2 B3 |
| Does `confidence` ever leave 100? | B1 B2 B3 B4 |
| Does `intg` saturation predict bad data? | A4 A5 B3 B4 |
| Checksum algorithm? | Offline analysis of any `data/raw/*.bin` |
| Real range on dark/oblique surfaces? | B3 B4 |

The August 21 boundary attempt failed to reach a boundary in three of four
tests. **The success criterion for this session is therefore inverted: it has
not gone well until at least one measurement genuinely fails.** A session where
everything reads 100 confidence has established nothing new.

---

## 2. Before anything else

> [!CAUTION]
> **Motor power stays off for this entire session.** Main switch off, or the
> LiPo unplugged. Nothing here needs the wheels to turn, and a rover that cannot
> move is a rover that cannot run over the tape measure.

| # | Task | Record where |
| --- | --- | --- |
| P1 | Secure the CH9102F adapter and dress the cable clear of wheels, with strain relief at both ends | photo + `hardware/README.md` |
| P2 | Measure **offset A**: sensor emitting face → the most forward point of the chassis, horizontally | `hardware/README.md` |
| P3 | Measure **height B**: emitting face centre → ground | `hardware/README.md` |

Offset A is what converts a reading into bumper distance:
`bumper_clearance = reading − A`. Without it every threshold discussed later is
measured from the wrong place. Height B decides what the beam hits: too low and
it reads the floor, too high and it misses a low obstacle.

---

## 3. Running a trial

From the repository root, motor power off:

```bash
python3 software/lidar/lidar_characterize.py --label <label> [--truth <mm>] [--seconds 8]
```

Each run appends one row to `data/lidar/characterization.csv` and saves the raw
bytes under `data/raw/` (gitignored). Hold the target still for the whole
capture. `--truth` is only for trials where a tape measure gives a reference.

Check the port first if it has never been plugged in on this boot:

```bash
python3 software/lidar/lidar_characterize.py --list-ports
```

---

## 4. Group A — accuracy from the mounted position

Target: a matte white card, **perpendicular to the optical axis**, measured with
a proper tape from the **emitting face**, not from the chassis edge.

| # | Distance | Command |
| --- | --- | --- |
| A1 | 300 mm | `--label A1-tape-300 --truth 300` |
| A2 | 600 mm | `--label A2-tape-600 --truth 600` |
| A3 | 1000 mm | `--label A3-tape-1000 --truth 1000` |
| A4 | 2000 mm | `--label A4-tape-2000 --truth 2000` |
| A5 | 4000 mm | `--label A5-tape-4000 --truth 4000` |

A1 is the whole reason this group exists: the bench run read 372 mm at a claimed
300 mm, +72 mm, while 600 and 1000 were within 0.4%. Either the bench tape
measurement was wrong, or the module is non-linear at short range. Short range
is exactly where an obstacle stop operates, so this cannot stay unresolved.

A4 and A5 also test the `intg` ceiling hypothesis: if `intg_sat_pct` reaches
100% while the distance is still accurate, saturation alone is **not** a
validity signal and cannot be used as one.

---

## 5. Group B — trials designed to fail

This is the important group. Each trial states what it is trying to falsify.

### B1 — True no-echo, specular escape

Place a **mirror at roughly 45°** in front of the sensor at about 300 mm. A
mirror reflects the beam away instead of scattering it back, so almost no light
returns. This is the easiest way to produce a genuine no-echo indoors, and it
does not depend on finding an empty 7.5 m sightline.

```bash
python3 software/lidar/lidar_characterize.py --label B1-mirror-45deg --seconds 15
```

Sweep the mirror slowly through 30°–60° during the capture. Watch whether
`distance` goes to 0, holds the last good value, or reports something plausible
but wrong — the last of these is the dangerous one.

### B2 — True no-echo, open sightline

Aim out of an open window or off a balcony with **nothing within 7.5 m** in the
beam path. Verify the path is clear by eye first; the August 21 attempt failed
because an object sat 2 m away and produced a perfectly healthy reading.

```bash
python3 software/lidar/lidar_characterize.py --label B2-open-sky-day --seconds 15
python3 software/lidar/lidar_characterize.py --label B2-open-sky-night --seconds 15
```

Run it twice, daylight and dark. Sunlight is a 905 nm noise source in its own
right, so the two conditions can fail differently. Note `noise` in both.

### B3 — Dark target, range limit

Black velvet or black foam, perpendicular, at increasing distance until the
reading fails. Find the distance where it stops working, do not assume it.

```bash
for d in 500 1000 2000 3000 4000 5000; do
  python3 software/lidar/lidar_characterize.py --label "B3-black-${d}" --truth "$d" --seconds 6
done
```

Stop when `zero_pct` becomes non-zero, then step back 500 mm and confirm the
last working distance. That distance, not the 7500 mm specification, is the real
detection envelope for dark obstacles.

### B4 — Grazing incidence

White card at 1000 mm, rotated from perpendicular toward parallel in steps.
A wall approached at an angle is the everyday version of this, and it is how a
corridor wall will present itself to the rover.

```bash
for a in 0 30 45 60 75 85; do
  python3 software/lidar/lidar_characterize.py --label "B4-angle-${a}deg" --seconds 6
done
```

Record the angle at which it fails. Then answer the question that matters: does
it fail *loudly* (zeros, confidence drop) or *quietly* (a longer distance that
looks like clear road)? A quiet failure at a wall is the exact scenario that
drives a rover into it.

### B5 — Below minimum range

Card at about 10 mm, well inside the 30 mm specification limit.

```bash
python3 software/lidar/lidar_characterize.py --label B5-below-min-10mm --seconds 6
```

The bench run produced 1 mm here. Confirm it from the mounted position and check
whether it is distinguishable from a no-echo result. If B1/B2 also return small
numbers, the driver cannot tell "about to collide" from "nothing there" — and
those demand opposite responses.

---

## 6. Group C — beam geometry

### C1 — Spot width at 1 m

Target board at 1000 mm. Slide a card in from the side, edge vertical, in small
steps. Record the position where the reading first changes, and the position
where it fully becomes the card's distance. The gap between them is the spot
width at 1 m.

This matters because a wide spot means the beam can catch the floor, a table
leg, or a doorframe before the obstacle that is actually ahead — the obstacle
stop would then fire for something the rover would have driven past.

### C2 — Beam centre height at 2 m

Same card technique, but slide the card **vertically** at 2000 mm to find the
beam centre height. Compare against height B measured in P3.

The laser is 905 nm and invisible, so this is the way to find it. If the two
heights differ, the sensor is tilted, and over a 3 m detection distance a small
tilt puts the beam into the floor or over the top of a low obstacle. Record the
result even if it is "no measurable tilt" — that is also a finding.

### C3 — Self-obstruction check

Aim the whole rover at open space and confirm nothing on the vehicle itself
enters the beam: a cable tie, the lidar's own bracket, a corner of the deck.

```bash
python3 software/lidar/lidar_characterize.py --label C3-self-obstruction --seconds 10
```

A constant short reading that does not change when the rover is turned to face
something else is the signature. This is the same failure the `reftof` mistake
would have produced, arriving by a different route.

---

## 7. Exit criteria

- [ ] Offset A and height B are measured and recorded in `hardware/README.md`.
- [ ] Every trial above has a row in `data/lidar/characterization.csv`.
- [ ] **At least one trial produced a genuinely failed measurement.**
- [ ] Each of the five open questions in `lidar-protocol.md` §5 is either
      answered with data, or explicitly restated as still unknown.
- [ ] A journal entry records what was tried, what failed, and what is still open.

Nothing in this document sets an obstacle-stop threshold. That number comes from
braking distance measured with the motors running, which is a separate session
with the wheels on the ground and its own safety rules.

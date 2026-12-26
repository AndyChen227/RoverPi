<p align="right"><a href="tilt-error-was-aim-point-error.zh.md"><img src="../../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../../README.md) › [🧭 Docs](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › A monotonic curve that came from the tape, not the sensor</sub>

# A monotonic curve that came from the tape, not the sensor

> 📏 **It looked like:** The sensor seemed to read too far on tilted surfaces.<br>
> 💡 **It was:** I had measured to the wrong spot.

| Date | Part | Cost |
| --- | --- | --- |
| September 4, 2026 | STP-23L laser rangefinder, post-installation characterization | caught within the same session, by the follow-up test that was designed to refine the conclusion rather than to check it |

## What happened

A white A4 card was placed 300 mm from the emitting face and rotated away from
perpendicular in five steps. The reported distance rose monotonically:

| Angle | Reading | Error |
|---:|---:|---:|
| 0° | 298 mm | −2 mm |
| 30° | 403 mm | +103 mm |
| 45° | 428 mm | +128 mm |
| 60° | 466 mm | +166 mm |
| 75° | 532 mm | +232 mm |

The conclusion drawn was that tilt inflates the reported distance — a systematic
sensor bias, always in the dangerous direction, invisible to `confidence` and to
`zero_pct`. It was written up as the most important result of the session.

## Why it looked so convincing

Every property a real finding is supposed to have was present:

- **It was monotonic.** Five points, no reversals. Random error does not do this.
- **It was one-directional.** Every error was positive, which matched a physical
  story about pulse spreading on a tilted surface.
- **It was low-variance.** At 30° and 45° the frame-to-frame spread was 10 and
  16 mm, so the sensor was confidently and stably reporting a wrong number —
  exactly the profile of a dangerous systematic bias.
- **It confirmed an expectation.** Grazing incidence is a known weakness of
  single-point time-of-flight sensors, so the result arrived pre-believed.

## Why it was wrong

The next test held the angle at roughly 45° against a large target and varied
distance instead:

| Tape | Reading | Error |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

The error changed sign at a constant angle. No sensor bias behaves that way, so
the error had to be coming from the setup.

It was. **On a tilted target, "the distance to the target" has no single value.**
Every point on the surface is at a different range, so the number is only
defined once you know which point the beam strikes. The tape was measured to an
assumed aim point; the sensor reported the actual one.

The sensitivity is brutal. For a target tilted by angle *α*, a lateral offset
*b* between the assumed and actual aim point produces:

```
range error = b × tan(α)
```

At 45° that is 1:1 — aim 46 mm off, read 46 mm long. At 75°, `tan` is 3.73, so
62 mm of aiming error becomes 232 mm of range error.

Fitting the original table to that formula gives implied aiming offsets of 178,
128, 96 and 62 mm. All four are ordinary hand-positioning errors for a card
being repositioned by hand between runs. **The monotonic shape came out of
`tan(α)`, not out of the sensor.** The curve was real; the interpretation was
not.

The beam width measurement taken afterwards closed off the remaining doubt from
the other direction. The beam is ≤ 2 mm wide at 300 mm, so there is no large
spot averaging over the surface to soften an aiming error — wherever the needle
lands *is* the reading. A narrow beam makes this failure mode worse, not better.

## What to do differently

- **On any tilted target, measure where the beam lands before trusting a tape
  measure.** The occlusion scan takes ten minutes and should precede every angle
  trial, not follow it.
- **A monotonic curve is not evidence of a mechanism.** `tan`, `1/d²` and
  exponential decay all produce smooth confident curves from setup geometry
  alone.
- **Design the follow-up to break the conclusion, not to refine it.** The test
  that caught this was run to answer "is the error additive or proportional" —
  a question that presumes the effect is real. It found the sign change by
  accident. A test aimed at falsification would have found it deliberately.
- Note what did survive: at 75° the frame-to-frame spread was 194 mm, with
  medians swinging between 365 and 557 mm. Positioning error cannot produce
  that, because the card was not moving. Grazing-incidence instability is real
  even though the bias was not.

## Related

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  — the August 21 version of the same mistake: a stable, plausible number that
  matched expectations and was not what it appeared to be. Both times the
  warning sign was the same, and both times it was read as reassurance:
  **the data looked too clean for a measurement that difficult.**

<p align="right"><a href="c1-baseline-drifted-between-captures.zh.md"><img src="../../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../../README.md) › [🧭 Docs](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › A baseline from a different desk, and a "fixed object" that came and went</sub>

# A baseline from a different desk, and a "fixed object" that came and went

> 📡 **It looked like:** The scanner saw a fixed object next to the car.<br>
> 💡 **It was:** Things had moved between two recordings.

| Date | Part | Cost |
| --- | --- | --- |
| September 11, 2026 | RPLIDAR C1, angle-convention test | one comparison downgraded and one interpretation withdrawn, both within the same session |

## What happened

To find where 0° points, captures were filtered to returns between 100 and 400 mm
and counted per 10° sector, then compared with and without a book near the rover.
Two separate mistakes were made along the way.

**1. The baseline was not a control.** The first "baseline" (nothing placed near
the rover) was taken about half an hour before the capture with a book 20 cm in
front. The book showed up clearly around 0°. But the baseline also had returns at
270°, 280°, 290° and 320° that the book capture did not have. Placing a book can only
**add** returns; returns that disappear mean something else in the scene changed.
Things near the rover had been moved in between without being recorded, so the
comparison could only say "probably", not "verified".

A back-to-back control fixed it: remove only the book, touch nothing else, capture
for 5 seconds. The whole 330°–30° block vanished, which established the result.

**2. Two agreeing captures were read as a fixed object.** Returns at 220–230° were
present in the book capture (8,020 and 2,017) and still present in the control
(109 and 20). Seen in two captures in a row, they were described as a fixed object
near the rover. In the very next capture (book on the left), 220° was empty, and the
86-point residue at 0° was gone too. Something that comes and goes is not fixed.

## The rules

- A control capture is only a control if it is taken **immediately** before or
  after the test capture, with **exactly one** change between them.
- Before trusting a difference, look for returns that **disappeared**. They are the
  signature of an uncontrolled change.
- "Present in two consecutive captures" is not "fixed". Call something fixed only
  after it survives a capture in which it had a reason to change, or after it has
  been physically identified.

## Still unexplained

The intermittent 220–230° returns and the small 0° residue were never identified.
Neither affects the angle-convention result, which rests on the back-to-back control.

<p align="right"><a href="2026-09-10-rplidar-c1-bringup.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Sep 10–11, 2026</sub>

# Sep 10–11, 2026 · RPLIDAR C1 bring-up: mount, link, direction, first ranges

> 📡 **In short:** Mounted the 360° laser scanner, got its first data and found out which way it faces.

## What was done

A SLAMTEC RPLIDAR C1 — a 360° scanning lidar, serial (UART) version with its USB
adapter board — was mounted on the rover and brought up with motor power off.
The session ran in two parts: the evening of September 10 into the early hours of
September 11 (mounting, USB link, SDK build, first scan), and the evening of
September 11 (angle convention and ranging). No repository code was written; all
data came from the official SDK demo `ultra_simple` and shell one-liners.

Reference facts and the ordered plan that follows from this session live in
[`docs/sensors/rplidar-c1.md`](../sensors/rplidar-c1.md).

## The purchase, recorded honestly

The roadmap deferred any sweep decision until the fixed-beam obstacle stop worked
on the ground. The C1 was bought before that condition was met. As on August 18,
this is recorded rather than quietly reconciled. The reasons for choosing the C1
were not written down in this session.

## Result 1 — The mount clears the rover

The C1 sits on a black plate raised on brass standoffs at the front end of the
upper deck, screwed down, with its cable leaving toward the chassis. During the
session, a check at scan-window height found the Pi case, the power bank, and the
dupont wiring all below the scan plane; the side and front photographs taken on
September 11 show the same. Later, a capture with nothing placed near
the rover showed no persistent returns between 100 and 400 mm, which is consistent
with no self-occlusion in that band. Returns closer than 100 mm were not examined.

Not checked: whether the overhanging plate is rigid and level.
Photographs: [`docs/photos/README.md`](../photos/README.md).

## Result 2 — Link, permissions, and health

- Unplug/replug comparison of `lsusb` isolated one new device: `10c4:ea60 Silicon
  Labs CP210x UART Bridge`. `/dev/serial/by-id/` names it as a CP2102N and links
  it to `/dev/ttyUSB0`.
- `/dev/ttyUSB0` is `root:dialout`, and user `andy` is in `dialout`: no `sudo`.
- `Slamtec/rplidar_sdk` was cloned to `~/rplidar_sdk` (outside this repository)
  and built with `make -j4` on the Pi 5. The compiler printed warnings from the SDK
  sources (`-Wunused-function`, `-Wstringop-truncation`) and no errors.
- `ultra_simple --channel --serial /dev/ttyUSB0 460800` reported SDK 2.1.0,
  firmware 1.02, hardware revision 18, and **health status 0**.
- Angles advanced about 0.7° per sample, and the `S` start-of-revolution marker
  appeared where 359° wrapped to 0°. Two separate runs read 660 and 661–662 mm at
  the start of a revolution facing the same scene.

## Result 3 — 0° points at the chassis front, and angles increase clockwise

**Method.** Record only points between 100 and 400 mm, bin them into 10° sectors,
and compare a capture with a book placed near the rover against one without it.

**Book 20 cm in front** (a 3-minute capture, 917,992 lines). A fully occupied 10°
sector holds about 10/360 ≈ 2.78% of all lines:

| Sector | Count | Share of a full sector |
|---:|---:|---:|
| 330° | 17,851 | ≈ 70% |
| 340° | 25,502 | ≈ 100% |
| 350° | 23,687 | ≈ 93% |
| 0° | 25,382 | ≈ 100% |
| 10° | 25,426 | ≈ 100% |
| 20° | 25,475 | ≈ 100% |
| 30° | 4,496 | ≈ 18% |

The returns span roughly 333° to 32°, centred near 0°.

**Control: book removed, nothing else changed** (5 s capture): only 0° (86) and
220–230° (109, 20) remained. The entire 330°–30° block disappeared. Because only the
book changed, the block was the book. **0° points toward the chassis front** — the
end where the C1 plate overhangs, which is the same end as the STP-23L mount
documented as forward-facing on August 22.

**Book on the left** (seen from the Pi end looking toward the C1; 5 s capture):
230° (252), 240° (309), 250° (312), 260° (307), 270° (84). The book appears near 270°,
not 90°, so **angles increase clockwise viewed from above**. The centre near 250°
means left and slightly rearward, which matches the photograph of where the book stood.

## Result 4 — Ranging agrees within about ±15 mm at two distances

| Tape | Sector | Populated 10 mm bins (count) | Error |
|---:|---|---|---:|
| 325 mm | 340°–20° | 330 (507), 340 (210), 350 (136), 360 (33); also 890–920 | +5 to +14 mm |
| 665 mm | 355°–5° | 650 (97), 660 (182), 670 (6) | −15 to +4 mm |

Tape distance was cylinder radius plus the gap from the cylinder wall to the book
face. In the 325 mm capture, the 890–920 mm returns came through the wide
40° sector past the book's edges, from something about 90 cm away; they are not
book points. The concentration in the nearest bin, thinning with distance, is what
a flat perpendicular target produces.

A capture with the book on the left gave a nearest bin of 310 mm against a tape
reading of about 31 cm, but the book had been blown over before the tape
measurement, so that pair is **excluded** as a reference.

Two distances and 10 mm bins cannot separate a fixed offset from a scale error.
What they do show is no sign of error growing with distance.

## A comparison downgraded, and a conclusion withdrawn, within the session

**The first baseline was not a control.** It was taken about half an hour before the
book capture and had returns at 270–290° and 320° that the book capture lacked. A
book can only add returns, never remove them, so the scene had changed in ways that
were not recorded. That comparison was downgraded to "probable" and replaced by the
back-to-back control described above.

**Two agreeing captures were read as a fixed object.** The 220–230° returns were
present in both the book capture and the control, and were described as a fixed
object near the rover. In the very next capture (book on the left), 220° was empty and
the 0° residue was gone. Returns that appear in some captures and not others are not
a fixed object. **The fixed-object reading is withdrawn;** those returns remain
unexplained. Both mistakes are written up in
[`docs/journal/pitfalls/c1-baseline-drifted-between-captures.md`](pitfalls/c1-baseline-drifted-between-captures.md).

## Method notes

- The VS Code terminal keeps only recent output. At ~5000 lines per second the
  device header scrolled away within a second; redirecting to a file recovered it.
- `timeout -s INT 5` ends a capture with the same signal as Ctrl+C, so the demo
  stops the motor and exits cleanly. It also prevents runaway recordings; one
  capture meant to last seconds ran for about three minutes.
- The first line of each revolution starts with `S`, shifting awk fields by one,
  so the one-liners silently drop that line. Negligible for sector counts; a real
  parser must handle it.
- Captures of different lengths are compared by share of lines, not raw counts.

## What is still open

- Rigidity and level of the raised plate; the loose screw on the lower deck;
  cable retention.
- C1 offsets to the chassis front and centreline; scan-plane height above the floor.
- Whether 0° matches the direction the rover actually drives forward.
- A proper ranging check: more distances, repeats, medians.
- Power margin on the Pi USB port while the power bank supplies the Pi.
- A reader that does not depend on the SDK, and the role of the C1 (and the STP-23L)
  in the Phase 1 obstacle stop.

The ordered version of this list, with done-conditions, is §6 of
[`docs/sensors/rplidar-c1.md`](../sensors/rplidar-c1.md).

---

<p align="center"><sub><a href="2026-09-04-lidar-characterization.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a></sub></p>

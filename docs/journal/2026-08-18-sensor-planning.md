<p align="right"><a href="2026-08-18-sensor-planning.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 18, 2026</sub>

# Aug 18, 2026 · Planning the lidar: what a single beam can and cannot do

> 💡 **In short:** Planned what a single laser beam can and cannot do for the car.

No hardware was installed and no code was written in this session. A single-point
lidar was acquired, and this entry records the planning decisions made around it
and the reasoning behind each one — including one decision that contradicts a rule
this project set for itself.

## The hardware

LDROBOT STP-23L single-point time-of-flight ranging module, sold through WHEELTEC —
the same vendor as the motor driver already on the rover. Range 0.07–7.5 m,
120 Hz, sub-centimeter stated accuracy, 60 kLux ambient light rejection. It ships
with a CH9102F TTL-to-USB adapter, so it can be read over USB serial without
touching the Pi's GPIO at all.

That last point decided the first integration step. Wiring it to the Pi's UART
pins would require confirming its output logic level first, because Raspberry Pi 5
GPIO is not 5 V tolerant. The USB path sidesteps the question entirely. GPIO wiring
can be considered later, once there is a reason to want it.

## Two goals, very different difficulty

The stated goals were obstacle avoidance and a plot of the driven path. They turn
out to sit on completely different dependency chains.

**Obstacle avoidance** is achievable with one beam, but only in a specific and
limited form. A single-point sensor returns one number for one narrow cone
directly ahead. It does not scan. It therefore cannot answer the question that
avoidance actually requires — *which way is clear* — because it has no information
about left or right. It is blind to a chair leg 30 cm off-axis, blind to anything
below the mounting height, and returns unreliable data from surfaces at a steep
angle where the beam reflects away rather than back.

What one beam can do well is answer *is something directly ahead, and how far*.
That is enough for stop, and for a crude back-up-and-turn escape. It is not enough
for steering around an obstacle.

**A trajectory plot** cannot be built from the lidar at all. Drawing a path requires
knowing position, and the rover currently has no position sense of any kind. The
only source of position available is the quadrature encoders already built into all
four motors and still unwired. So:

> The trajectory plot is a product of Phase 2 (encoders) and Phase 3 (odometry).
> The lidar contributes nothing to it.

These are two independent chains. The lidar answers *what is in front of me*; the
encoders answer *where am I*. Neither substitutes for the other.

## Why the obstacle stop belongs in Phase 1, not Phase 4

The roadmap files sensors under Phase 4. The first lidar feature is nonetheless
being placed in Phase 1, on this reasoning:

An obstacle stop is the same *kind* of thing as the disconnect watchdog. Both
monitor a condition and cut motor output when it is met. Neither adds any autonomy —
the operator still drives. Phase 1 is titled "basic movement and safety," and its
exit criterion is that the rover "stops on command and on input failure." Refusing
to drive into a wall is squarely inside that.

The autonomous behaviors — backing off, turning, re-measuring, choosing a direction —
are genuinely new capability and stay in Phase 4.

## Why a veto layer before an autonomous mode

The first lidar feature will not be an autonomous driving mode. It will be a layer
that sits between the gamepad and the motors and vetoes a forward command when the
measured distance is below a threshold. The operator keeps driving.

Three reasons:

1. **Testing stays safe.** The controller is in hand the whole time. If the layer
   misbehaves, the existing disconnect fail-safe is still there underneath it.
2. **It composes with what is already verified** rather than replacing it. The
   disconnect watchdog handles "the operator is gone." The obstacle stop handles
   "the operator is about to hit something." They stack.
3. **It produces a number that cannot be guessed:** the braking distance of this
   rover at 30% PWM on a wood floor. That number sets the threshold. Choosing a
   threshold before measuring it would be inventing a specification.

## Two failure modes to design against from the start

**A bad reading must not read as "clear."** A beam hitting a wall at a steep angle
reflects away and may return nothing, or a garbage value. If the code treats a
failed measurement as a large distance, the rover drives into the wall *because* it
could not see it. The sensor's frame carries a `confidence` field alongside the
distance, plus `noise` and `peak`. The rule is that any frame failing the
confidence check must be treated as *unknown*, and unknown must behave like *close*,
not like *far*.

**Silence is a failure too.** If the sensor stops sending frames — cable knocked
loose, USB disconnect — the last distance value must not persist. This is exactly
the failure the disconnect watchdog was written for on the gamepad side, and the
same pattern applies: a staleness timeout, and stop on expiry.

## The rule this purchase broke

The roadmap's Phase 4 reads: *"Select distance sensors and an IMU based on measured
needs."* The sensor was bought before any such need was measured — no test has yet
shown that the rover cannot be driven safely without one.

This is recorded rather than quietly reconciled. In practice the purchase is
defensible: a distance sensor was going to be needed eventually, and having the
hardware in hand is what made this planning session concrete. But the roadmap said
"measured needs" for a reason, and the honest description is that the rule was
skipped, not satisfied.

The related decision was *not* skipped: no servo has been bought. Mounting the
lidar on a servo to sweep would turn one beam into a crude one-dimensional scan and
convert "something is ahead" into "go this way" — a genuine step change. That
purchase is deliberately deferred until the fixed sensor has demonstrated where it
falls short, so the servo can be justified by a measurement rather than by
anticipation.

## Mounting

Front center of the upper deck, level and pointing forward. *(Note added 2026-09-11:
this was the plan. The sensor was actually installed at the front of the lower deck.)* Two consequences follow
from that position and both need numbers before any threshold is set:

- The sensor face sits behind the front of the chassis. The reading is the distance
  from the *sensor*, not from the *bumper*. That offset must be measured and
  subtracted.
- At roughly 10 cm off the ground, the beam passes over books, thresholds, and rug
  edges. This is a hard limitation of a fixed single beam, to be documented rather
  than papered over in software.

The mount must also be rigid. A sensor that shifts by two degrees between test runs
invalidates every calibration measurement taken before it moved.

## Planned sequence

Each stage is independently verifiable, in keeping with the project's rule of
changing one subsystem at a time.

| Stage | Work | Depends on |
|---|---|---|
| A | Bench-characterize the sensor over USB. No motors. | — |
| B | Obstacle stop that vetoes the gamepad. Measure braking distance. | A |
| C | Reactive escape: stop, back off, turn, re-measure. | B |
| D | Wire and read the encoders (Phase 2). | Encoder output voltage check |
| E | Odometry, trajectory logging, and plotting. | D |
| F | Optional: servo sweep, if B and C show the fixed beam is the limit. | B |

Stage A resolves the open unknowns: the actual baud rate (sources disagree — 230400
and 921600 both appear for this family), the frame layout, what a low-confidence
reading looks like in practice, the real beam spot size at a working distance, and
the behavior against dark and angled surfaces.

---

<p align="center"><sub><a href="2026-08-18-repository-audit.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-21-stp23l-protocol-decoding.md">Next →</a></sub></p>

<p align="right"><a href="2026-08-16-safety-and-shared-modules.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 16, 2026</sub>

# Aug 16, 2026 · Safety fixes and the first ground drive

> 🛑 **In short:** Fixed safety gaps in the code, then drove on the floor for the first time.

No hardware changed in this session. This was a code review of everything
written between August 6 and August 10, the fixes that review produced, and
then a physical verification session on the rover the same day. Tests 1–6 ran
with all four wheels lifted; the full gamepad driving test ran **on the
ground** for about ten continuous minutes. Results are in
[Verification session](#verification-session--same-day).

> [!NOTE]
> This paragraph originally said nothing had been physically re-tested. It was
> written before the verification session and was never updated afterwards, so
> for two days the log opened by contradicting its own results. Corrected on
> August 18 — see [`2026-08-18-repository-audit.md`](2026-08-18-repository-audit.md).

## What the review found

**1. The rehearsal test did not predict the rover's behavior.**

`test_gamepad_input.py` prints movement words without touching a motor pin. It
is the safe way to learn the stick before driving. But it used a 35-count dead
zone and chose the axis the stick was pushed furthest along, while
`test_gamepad_all_motors.py` used a 20-count dead zone and gave the
*horizontal* axis absolute priority.

Two consequences followed. A slightly angled forward push printed `FORWARD`
during rehearsal but would have made the rover spin in place. And the narrower
dead zone was on the script that actually moved four wheels, which is exactly
the wrong way round: if 35 counts was the value needed to keep a released stick
quiet, then 20 counts meant a released stick could still command movement.

**2. Direction reversals flipped a pin under load.**

`forward()` followed immediately by `backward()` changed the direction inputs
while the motors were still turning. At 30% PWM the driver survives this, but
it puts an avoidable current spike through the MOSFETs and the LiPo.

**3. A dropped controller left the rover driving.**

`gamepad.read_loop()` blocks. When a Bluetooth link drops, no exception is
raised and no further events arrive — the loop simply waits forever while the
last PWM value and the last direction pins stay applied. The rover would have
kept moving at 30% until someone reached the physical switch.

**4. Six pin objects were defined seven times.**

Every test file repeated `PWM1 = PWMOutputDevice(12)` and its own copy of
`stop()`, `forward()`, and `backward()`. Changing one wire meant editing seven
files, on the part of the project where a mistake moves a physical machine.

**5. Every controller event rewrote pins that were already correct.**

The stick emits many events per second; each one rewrote four direction pins
and two PWM values to the states they already held.

## What was changed

Two shared modules were added under `tests/`:

| Module | Contents |
|---|---|
| `rover_pins.py` | The verified BCM pin map, the verified polarity tuples, the 30% test speed, and every movement command |
| `rover_input.py` | The DualSense path, the observed `0..255` calibration, the single dead zone, and the reading loop |

They are plain modules, not a `src/` package. Runtime code moves to `src/` only
after turning, controller discovery, and fail-safe behavior are stable.

The seven test scripts now import from those modules and contain only their own
decision logic. The dead zone is 35 everywhere. `classify()` uses the
rehearsal script's dominant-axis rule everywhere: whichever axis the stick is
pushed furthest along decides the command, so neither axis can silently refuse
to do the obvious thing. `rover_pins` holds both PWM channels at zero for
50 ms before any direction reversal, and skips writing a command that is
already applied.

The disconnect watchdog replaces `read_loop()` with a `select()` poll:

- events available → read and act, exactly as before;
- timeout, controller device node still present → hold the current command, because a DualSense held perfectly still sends nothing;
- timeout, device node gone → raise, stop both channels, exit.

That last distinction is deliberate. A stale-input timeout — stopping simply
because the controller has been quiet — was **not** implemented, because a
stick held at full deflection may emit no events at all, and a watchdog that
interrupts normal driving teaches the operator to distrust it.

## What was not changed

No verified pin state, no polarity, no movement sequence, and no test speed.
The August 10 direction truth table in [`hardware/wiring.md`](../../hardware/wiring.md) still
describes the code exactly.

## Supporting files added

`LICENSE` (MIT, with an explicit note that it covers software and documentation
only and makes no claim about physical safety), `requirements.txt`,
`.gitignore`, and a filled-in `hardware/bom.md`, which the README had linked to
while it was empty.

## Recorded late: spin turns are verified

Spin left and spin right were physically verified in a driving session after
August 10, but the repository was never updated and still described them as
code-only. That is now corrected across the README, `docs/wiring.md`,
`docs/hardware.md`, `docs/setup.md`, `docs/roadmap.md`, `tests/README.md`, and
`notes/debugging/dualsense-input.md`. The August 10 devlog is deliberately left
untouched, because it is an accurate record of what was true on that date.

The exact date of the turning session was not logged and is recorded here as
"after August 10, 2026". Losing a date is the small cost of verifying on the
rover and updating the repository later; verifying and recording in the same
session avoids it.

One distinction is worth keeping. What the turning session verified is the
*pin combination* — those four direction inputs really do spin the rover the
stated way. Which stick region requests a turn is a separate question, and it
changed today: absolute horizontal priority was replaced by the dominant-axis
rule. The movement is verified; the new way of asking for it is not.

## Verification session — same day

Everything above was then run on the rover. Tests 1–6 ran with all four wheels
lifted. The final test, `test_gamepad_all_motors.py`, was run **on the ground**:
an indoor wood floor, 30% PWM, about ten continuous minutes of driving.

| Check | Result |
|---|---|
| Shared modules import and claim the correct pins | ✅ `GPIO12 23 24 13 5 6`, dead zone 35, thresholds 93/163 |
| `test_gamepad_input.py` — four directions | ✅ |
| Angled forward push resolves to forward, not a spin | ✅ `FORWARD x=172 y=83` |
| Released stick returns to stop and stays quiet | ✅ |
| Disconnect watchdog, no motors | ✅ `CONTROLLER LOST (Errno 19)` and clean exit |
| `test_motor_channel1.py` — corrected forward polarity | ✅ left side ran rover-forward |
| Channel 2 forward and backward | ✅ |
| `test_all_motors.py` — four wheels | ✅ after a hardware fault, see below |
| `test_gamepad_all_motors.py` — full driving, **on the ground** | ✅ forward, backward, stop, both spin turns |
| Ground drive endurance | ✅ about 10 continuous minutes on wood floor at 30% PWM |
| Spin turns under floor friction | ✅ rotates in place cleanly, no binding |
| Straight-line behavior | ✅ no drift noticed — but see the boundary note below |
| **Disconnect watchdog while driving, on the ground** | ✅ all four wheels stopped immediately |

The disconnect watchdog is the result that matters most, and it was triggered on
the ground rather than in the air — with the rover carrying its own weight and
real momentum, not four wheels free-spinning. Under the previous `read_loop()`
the same action left the last PWM command applied and the rover would have kept
driving until someone reached the power switch.

**Boundary on the straight-line result.** No drift was noticed, but the operator
was steering the whole time, so a human was closing the loop. This is not
evidence of open-loop straight-line tracking. Establishing that needs a
fixed-distance run with the forward command held and no steering correction, with
the lateral deviation measured rather than eyeballed.

## The four-wheel test that was not a code bug

`test_all_motors.py` printed its whole sequence correctly while no wheel moved,
immediately after both single-channel tests had passed. The failing test was
the only one using the newly written `_apply()` path, which made new code look
guilty. Re-running the original pre-refactor pin pattern as a one-line command
failed the same way, which cleared the software; the inline fuse was loose in
its holder, conducting well enough for two motors and dropping out under the
inrush of four. Full write-up in
[`docs/journal/pitfalls/loose-fuse-holder.md`](pitfalls/loose-fuse-holder.md).

## Considered and rejected

Hysteresis on the dominant-axis rule. Held at an exact 45 degrees, `|dx|` and
`|dy|` sit within one count and noise flips the command between forward and
turning. On the rover this does not happen in normal driving — the diagonal is
hard to hold by accident and any push past it resolves cleanly — so the extra
state was not added. Revisit only if a real drive stutters on diagonals.

## Next physical session

1. Discover the controller by identity instead of the fixed `event11` path.
2. Run without an active SSH session, then at planned startup.
3. Measure open-loop straight-line tracking over a fixed distance with no
   steering correction.

---

<p align="center"><sub><a href="2026-08-10-four-wheel-driving.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-18-repository-audit.md">Next →</a></sub></p>

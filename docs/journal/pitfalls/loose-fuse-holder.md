<p align="right"><a href="loose-fuse-holder.zh.md"><img src="../../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../../README.md) › [🧭 Docs](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › A loose fuse looked exactly like a software bug</sub>

# A loose fuse looked exactly like a software bug

> 🧯 **It looked like:** New code did not move the wheels.<br>
> 💡 **It was:** A fuse was loose.

## Symptom

During a verification session, three motor tests were run in a row:

| Test | Result |
|---|---|
| `test_motor_channel2.py` — right side, two motors | ✅ moved |
| `test_motor_channel2_backward.py` — right side, two motors | ✅ moved |
| `test_all_motors.py` — all four motors | ❌ printed `FORWARD`, `STOP`, `BACKWARD` correctly, but no wheel turned |

The program produced no error and no traceback. Every print statement appeared
on schedule. Only the wheels were missing.

## Why it looked like software

The session was verifying freshly refactored code, and the two tests that
worked used a different code path from the one that failed: the single-channel
tests call `left_only()` / `right_only()`, while the four-wheel test calls
`forward()` and `backward()`, which go through `_apply()`. That function had
never run on hardware before. A brand-new code path failing while the older
ones worked is a very convincing false lead.

## How it was isolated

The deciding move was to bypass the new module entirely and drive the pins with
the original, already-verified pattern in a single inline command:

```bash
python3 -c "
from gpiozero import PWMOutputDevice, DigitalOutputDevice
from time import sleep
PWM1=PWMOutputDevice(12); INA1=DigitalOutputDevice(23); INB1=DigitalOutputDevice(24)
PWM2=PWMOutputDevice(13); INA2=DigitalOutputDevice(5);  INB2=DigitalOutputDevice(6)
sleep(3)
INA1.off(); INB1.on(); INA2.on(); INB2.off()
PWM1.value=0.30; PWM2.value=0.30
sleep(1)
PWM1.value=0; PWM2.value=0
"
```

This also failed. Since that code was known-good, the fault had to be
electrical, not logical.

## Root cause

The inline fuse was loose in its holder. The contact was good enough to pass
the current two motors needed and intermittent enough to drop out under the
higher inrush of four. Reseating it fixed everything; all three tests then
passed.

## Lessons

**A hardware fault can select for load.** "Two motors work, four do not" reads
like a current-capacity problem, and it is — but the cause can be a bad contact
rather than a flat battery. Check connections before concluding the LiPo is
depleted.

**When new code fails, first re-run known-good code on the same hardware.** One
inline command separated "my new module is broken" from "the rover is not
powered". Without that step the next hour would have gone into reading a
function that was never at fault.

**Silence is a clue.** The motors made no sound at all. A driver that receives
its signals but cannot deliver current usually produces some noise; total
silence points upstream, toward power.

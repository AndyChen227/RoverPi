<p align="right"><a href="2026-08-10-four-wheel-driving.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 10, 2026</sub>

# Aug 10, 2026 · Four wheels, driven by the controller

> 🎮 **In short:** All four wheels moved, driven by the PS5 controller.

## Milestone

RoverPi progressed from a single verified motor-driver channel to verified four-wheel forward, backward, and stop control from both timed Python tests and a PS5 DualSense controller.

## Work completed in order

1. Reconnected the DualSense and diagnosed why the previously used `event11` path disappeared.
2. Confirmed that Linux `/dev/input/eventX` numbers are assigned dynamically after reconnects and reboots.
3. Reconciled two different left-stick scales:
   - `jstest` Y: forward `-32767`, center `0`, backward `+32767`.
   - Python `evdev ABS_Y`: forward approximately `0`, center `128`, backward approximately `255`.
4. Used the DualSense to command the left-side Channel 1 motors forward, stop, and backward.
5. Confirmed the actual chassis-relative Channel 1 polarity; rover-forward is `INA1 off / INB1 on`.
6. Added and tested Channel 2 on BCM GPIO13/5/6.
7. Verified right-side forward, stop, and backward; rover-forward is `INA2 on / INB2 off`.
8. Ran all four wheels through forward → stop → backward → stop at 30% PWM.
9. Used DualSense `ABS_Y` to control all four wheels forward, backward, and stop.
10. Implemented `ABS_X` differential spin-turn functions for left and right.

## Verified GPIO and polarity

| Side | PWM | A | B | Forward | Backward |
|---|---:|---:|---:|---|---|
| Left / Channel 1 | BCM12 | BCM23 | BCM24 | A off, B on | A on, B off |
| Right / Channel 2 | BCM13 | BCM5 | BCM6 | A on, B off | A off, B on |

## Physically verified today

- Channel 1: forward, backward, and stop.
- Channel 2: forward, backward, and stop.
- Four-wheel timed sequence: forward, stop, backward, stop.
- DualSense-controlled four-wheel forward, backward, and stop.
- Low-speed operation at 30% PWM with short test intervals.

## Implemented but not physically verified

- Spin left: left side backward, right side forward.
- Spin right: left side forward, right side backward.
- Horizontal stick commands have priority in the current discrete test controller.

Turning must not be described as complete until it passes a wheels-lifted physical test and a controlled ground test.

## Debugging lessons

**Dynamic event paths:** `event11` identified the main controller during one session only. Future scripts need device discovery rather than a permanent event number.

**Different API scales:** `jstest` and Python `evdev` exposed different numeric ranges and signs. Movement thresholds must match the API that the code actually reads.

## Next steps

1. Physically verify left and right turns with all wheels lifted.
2. Add reliable DualSense discovery by device identity.
3. Add a controller-disconnect/input-timeout stop.
4. Validate standalone operation without an active SSH session.
5. Extract stable motor-control logic into `src/` only after these safety behaviors are dependable.

---

<p align="center"><sub><a href="2026-08-09-gamepad-input.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-16-safety-and-shared-modules.md">Next →</a></sub></p>

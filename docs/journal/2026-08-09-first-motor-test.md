<p align="right"><a href="2026-08-09-first-motor-test.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 9, 2026</sub>

# Aug 9, 2026 · First motor test and controller pairing

> ⚡ **In short:** First motor movement: the left wheels turned for one second.

## Verified today

- Confirmed that motor-driver Channel 1 controls the two left-side motors.
- Tested Channel 1 with `gpiozero` using BCM GPIO12 (`PWM1`), GPIO23 (`INA1`), and GPIO24 (`INB1`).
- After a 3-second warning delay, both left-side motors moved successfully at 30% PWM for about 1 second and then stopped.
- The observed direction appeared forward, but this remains provisional until full-rover orientation and polarity are validated.
- Paired, connected, and trusted a PS5 DualSense Wireless Controller over Bluetooth.
- During this session Linux exposed the main controller as `js0` and `/dev/input/event11`, motion sensors as `js1` and `/dev/input/event12`, and the touchpad as `/dev/input/event13`.
- Initially recorded the `jstest` Y-axis signs incorrectly. Re-validation on August 10 established the correct mapping: forward push `-32767`, center `0`, backward pull `+32767`. Python `evdev` uses a different observed scale; see the August 10 log.
- Installed/used the `python3-evdev` and joystick packages to validate the controller from Linux and Python.

## Important limits

- `/dev/input/event*` numbers can change after reconnecting or rebooting; discover the current device instead of treating `event11` as permanent.
- Right-side motor control has not been verified.
- Full-rover forward, backward, turning, and gamepad-controlled driving have not been implemented or verified.

## Next steps

- Verify Channel 2 and the right-side motors with the same controlled test pattern.
- Confirm actual rover-relative motor directions with the chassis safely supported.
- Replace the fixed gamepad event path with robust device discovery.
- Map controller input to motor commands only after both motor channels and stop behavior are verified.

---

<p align="center"><sub><a href="2026-08-07-upper-deck-and-pi.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-09-gamepad-input.md">Next →</a></sub></p>

<p align="right"><a href="2026-08-09-gamepad-input.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 9, 2026 · Reading the controller stick</sub>

# Aug 9, 2026 · Reading the controller stick

> 🎮 **In short:** Read the controller's stick correctly in all directions.

PS5 DualSense directional input parsing was successfully validated through
`evdev` for all five states: `FORWARD`, `BACKWARD`, `LEFT`, `RIGHT`, and `STOP`.

The test tracks `ABS_X` and `ABS_Y`, using `CENTER = 128` and `DEAD_ZONE = 35`.
The verified left-stick values were approximately:

- X: left `0`, center `128`, right `255`
- Y: up `0`, center `128`, down `255`

During this session, the main controller was available at
`/dev/input/event11`. Linux event numbers can change after a reconnect or
reboot, so this path must not be treated as permanent.

This validates directional input parsing only. The gamepad does not control
the rover motors yet.

---

<p align="center"><sub><a href="2026-08-09-first-motor-test.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-10-four-wheel-driving.md">Next →</a></sub></p>

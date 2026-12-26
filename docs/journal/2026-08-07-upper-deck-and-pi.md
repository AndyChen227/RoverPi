<p align="right"><a href="2026-08-07-upper-deck-and-pi.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 7–8, 2026 · Upper deck and Raspberry Pi</sub>

# Aug 7–8, 2026 · Upper deck and Raspberry Pi

> 🔧 **In short:** Added the upper deck and mounted the Raspberry Pi.

This entry combines the RoverPi build work completed on August 7 and August 8, 2026.

## Completed

- Upgraded the rover from a single-level chassis to a two-level chassis.
- Mounted the Raspberry Pi 5 on the upper deck.
- Mounted a dedicated USB power bank for the Raspberry Pi on the upper deck.
- Connected the Raspberry Pi to the motor driver with the control ribbon/jumper wiring.
- Kept the Raspberry Pi power source separate from the 3S LiPo motor-power path.

## Current state

The mechanical upgrade and the listed physical installations and connections are complete. The rover is **not yet documented as successfully powered on or moving**. The exact GPIO map, driver logic-interface requirements, control signals, motor directions, stop behavior, and full movement still need controlled verification.

## Photos

### Upper-deck top view

![Upper deck with the Raspberry Pi 5 and its dedicated USB power bank](../photos/2026-08-07-upper-deck/upper-deck-top-view.jpg)

### Two-level chassis side view

![Side view showing the RoverPi two-level chassis](../photos/2026-08-07-upper-deck/two-level-chassis-side-view.jpg)

### Raspberry Pi and control wiring

![Raspberry Pi 5 and the installed control wiring](../photos/2026-08-07-upper-deck/raspberry-pi-and-control-wiring.jpg)

## Next steps

- Record and double-check the exact GPIO-to-driver pin map.
- Verify the driver logic voltage and signal-ground/reference requirements.
- Secure the upper-deck hardware and provide strain relief for the control wiring.
- Inspect all power polarity and terminal connections.
- With the wheels lifted, verify stop behavior and test one motor channel at a time.
- Record power-on and movement results only after successful testing.

> [!CAUTION]
> Keep the 11.1 V LiPo motor supply isolated from the Raspberry Pi positive supply. Disconnect power before changing wiring.

---

<p align="center"><sub><a href="2026-08-06-chassis-and-power.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-09-first-motor-test.md">Next →</a></sub></p>

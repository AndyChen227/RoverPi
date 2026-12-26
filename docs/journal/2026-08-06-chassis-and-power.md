<p align="right"><a href="2026-08-06-chassis-and-power.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 6, 2026 · Chassis, power and motor driver</sub>

# Aug 6, 2026 · Chassis, power and motor driver

> 🔧 **In short:** Mounted the motors, wheels, battery, fuse and motor driver.

Today the RoverPi mechanical and high-current electrical assembly made an important step forward.

## Completed

- Installed all four encoder DC gear motors and wheels on the aluminum chassis.
- Mounted the 3S LiPo battery on the chassis.
- Mounted the dual-channel motor driver.
- Added an inline fuse to the main battery power path for short-circuit and overcurrent protection.
- Connected the red and white motor leads to the motor-driver output terminals.
- Routed the motor and encoder cables in preparation for later control wiring and testing.

## Current state

The major mechanical components and high-current motor wiring are now physically installed. The rover has **not yet been recorded as powered on or moving successfully**. Raspberry Pi power regulation, control-signal wiring, connection checks, and controlled motor tests remain to be completed.

## Photos

### Battery, fuse, and motor-driver installation

![Top view of the RoverPi battery, fuse, and motor driver](../photos/2026-08-06-chassis-and-power/rover-electronics-top-view.jpg)

### Aluminum chassis, four motors, and wheels

![RoverPi aluminum chassis with four motors and wheels](../photos/2026-08-06-chassis-and-power/rover-chassis-and-motors.jpg)

## Next steps

- Secure and tidy the wiring before applying power.
- Verify polarity, fuse rating, terminal tightness, and common-ground requirements.
- Add a suitable regulated 5 V power path for the Raspberry Pi 5.
- Connect the Raspberry Pi control signals to the motor driver.
- Raise the wheels off the ground and test one motor channel at a time.
- Confirm stop behavior before attempting the first movement test.

> [!CAUTION]
> The 11.1 V LiPo battery must never be connected directly to the Raspberry Pi 5. Disconnect the battery while changing wiring, and perform the first powered motor tests with the wheels lifted clear of the ground.

---

<p align="center"><sub><a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-07-upper-deck-and-pi.md">Next →</a></sub></p>

<p align="right"><a href="2026-08-22-lidar-installation.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 22, 2026</sub>

# Aug 22, 2026 · Installing the STP-23L on the rover

> 📡 **In short:** Mounted the front laser sensor on the car.

> [!NOTE]
> **Correction added 2026-09-11.** This log says the sensor was installed at the front
> of the **upper** deck. It was installed at the front of the **lower** deck, below the
> upper deck — which is what the front photograph shows. Only its CH9102F adapter is on
> the upper deck. The original text below is left unchanged as the record of that day.

## What changed

The LDROBOT STP-23L single-point lidar is now physically installed at the front
of RoverPi's upper deck in a fixed, forward-facing position. Its sensor harness
runs to the CH9102F USB serial adapter on the upper deck, and the adapter uses the
same USB connection path that produced trustworthy bench readings on August 21.

Three photographs record the upper-deck interface, the front-facing mount, and the
side cable route in [`docs/photos/README.md`](../photos/README.md).

## What this milestone proves

- The sensor has moved from acquired bench hardware to a component carried by the rover.
- Its fixed field of view is aligned with the rover's forward direction.
- The current USB interface and cable route can be inspected and documented on the assembled vehicle.

## What it does not prove

Mounting is not sensing validation. No claim is made here about accuracy after
installation, invalid-return behavior, braking distance, or obstacle-stop safety.
The adapter and loose cable route also need permanent retention and strain relief
before the rover moves. The next sensor session must therefore:

1. secure the adapter and cables clear of wheels and moving parts;
2. measure the sensor-face-to-bumper offset and beam height;
3. repeat tape-measure checks from the mounted position;
4. deliberately test no-echo, low-return, dark, and angled targets;
5. measure stopping distance at 30% PWM before choosing an obstacle threshold.

This keeps the repository's verification rule intact: a photograph establishes
where the hardware is, while a controlled test establishes what it can safely do.

---

<p align="center"><sub><a href="2026-08-21-stp23l-protocol-decoding.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-09-04-lidar-characterization.md">Next →</a></sub></p>

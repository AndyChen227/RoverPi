<!-- hardware/: how the car is built and powered -->

<p align="right"><a href="README.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › 🔌 Hardware</sub>

# 🔌 Hardware

How the car is built and powered.

<img src="../docs/assets/car-parts.en.svg" alt="Side view of the car: Raspberry Pi and power bank on the upper deck, laser scanner on a raised plate, battery, motor driver and front laser sensor on the lower deck, four wheels below" width="100%">

| | Page | What it answers |
| :-: | --- | --- |
| 🧵 | [Wiring](wiring.md) | Which wire goes where, and how to plug everything back in |
| 🧾 | [Parts list](parts.md) | What is on the car, and what each part is for |

## 🧱 Two decks

<img src="../docs/photos/2026-09-10-rplidar-c1-mount/c1-front-view.jpg" alt="Front view: 360-degree scanner on a raised plate on top, single-point laser sensor on the lower deck" width="45%" align="right">

| | Where | What sits there |
| :-: | --- | --- |
| 📡 | **Raised plate, front** | RPLIDAR C1, the 360° laser scanner |
| 🧠 | **Upper deck** | Raspberry Pi 5 (the brain), its USB power bank, and small USB adapters for the two laser sensors |
| 🔋 | **Lower deck** | Motor battery, fuse, main switch, motor driver. At the front, facing forward: the STP-23L laser sensor |
| 🛞 | **Below** | Four motors with 65 mm wheels |

The chassis is aluminum, 305 × 230 mm. Ten thin wires connect the Raspberry Pi to the motor driver.

<br clear="right">

## 🔋 Two separate power supplies

```mermaid
flowchart LR
    LIPO["🔋 Motor battery<br/>11.1 V"] --> FUSE["Fuse"] --> SW["Main switch"] --> DRV["⚡ Motor driver"] --> M["Four motors"]
    BANK["🔋 USB power bank"] --> PI["🧠 Raspberry Pi 5"] --> C1["📡 360° scanner"]
    PI -->|control signals| DRV
```

The motors draw large bursts of current, and the Raspberry Pi needs a clean, steady 5 V. Each therefore has its own battery.

> [!CAUTION]
> Never connect the 11.1 V motor battery to the Raspberry Pi, and never join the two positive sides.

## ✅ Safety checklist

1. Inspect the battery, fuse, switch, plus and minus, cable insulation and loose cables.
2. Lift all wheels before any new or changed motor test. Only drive on the floor what already worked in the air.
3. Check the [wiring](wiring.md) and the [controller address](../docs/setup.md#controller-address).
4. Keep the three-second warning before movement, and 30% speed.
5. Keep the main switch within reach. Stop at once if a wire gets warm or a wheel turns the wrong way.

## 📐 Still to measure or fix

- Distance from each laser sensor to the front edge of the car, and its height above the floor.
- Whether the raised scanner plate is level and stiff.
- Whether the power bank has enough reserve for the Raspberry Pi and the scanner together.
- Sensor cables and USB adapters need to be fastened before driving with them. A loose screw was seen near the motor driver and must be removed before the motors are powered.

The steps are in the [RPLIDAR C1 plan](../docs/sensors/rplidar-c1.md#step-1).

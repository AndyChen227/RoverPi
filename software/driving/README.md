<!-- software/driving/: motors and PS5 controller -->

<p align="right"><a href="README.zh.md"><img src="../../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [💻 Software](../README.md) › 🎮 Driving</sub>

# 🎮 Driving programs

These programs turn the motors and read the PS5 controller. Read [the safety steps](../README.md#safety) before running any that move the wheels.

## 🧱 Two shared building blocks

You do not run these. The other programs use them.

```mermaid
flowchart LR
    P["🎮 Controller"] --> I["<b>rover_input.py</b><br/>stick → one word"] --> T["<b>test_gamepad_…</b><br/>passes the word on"] --> R["<b>rover_pins.py</b><br/>word → motor signals"] --> M["🛞 Wheels"]
```

| | File | What it does |
| :-: | --- | --- |
| 📍 | `rover_pins.py` | Knows which Raspberry Pi pin controls which motor, and offers simple commands: forward, backward, turn left, turn right, stop. Before reversing, it cuts power for 0.05 seconds to protect the electronics |
| 🕹️ | `rover_input.py` | Reads the left stick and turns its position into one word, such as "forward". It ignores tiny stick movements and notices when the controller disconnects |

## ▶️ Seven checks, from safest to full driving

| # | File | What happens | Tested on the car |
| :-: | --- | --- | --- |
| 1 | `test_gamepad_input.py` | Prints the stick direction. **No wheel moves** | ✅ Aug 16 |
| 2 | `test_motor_channel1.py` | Left wheels go forward for 1 second | ✅ Aug 16 |
| 3 | `test_gamepad_motor_left.py` | The stick controls the left wheels only | ✅ Aug 10; not repeated since the stick's ignore zone was widened on Aug 16 |
| 4 | `test_motor_channel2.py` | Right wheels go forward for 1 second | ✅ Aug 16 |
| 5 | `test_motor_channel2_backward.py` | Right wheels go backward for 1 second | ✅ Aug 16 |
| 6 | `test_all_motors.py` | All wheels: forward, stop, backward, stop | ✅ Aug 16 |
| 7 | `test_gamepad_all_motors.py` | **Full driving with the controller** | ✅ Aug 16, on a wood floor for about 10 minutes |

Checks 1–6 were run with the wheels lifted.

## 🕹️ How the stick becomes a movement

<img src="../../docs/assets/stick.en.svg" alt="Map of the left stick: up is forward, down is backward, left and right spin the car, the small middle zone means stop" width="80%">

<img src="../../docs/assets/steering.en.svg" alt="Forward: both sides forward. Backward: both sides backward. Spin left: left side backward, right side forward. Spin right: the opposite. Stop: both sides off" width="100%">

The stick reports two numbers from 0 to 255, and 128 is the middle.

1. Less than 35 away from the middle in both directions: **stop**. This is the "dead zone", so a released stick never moves the car.
2. Otherwise the direction you push furthest wins. Mostly forward means forward, mostly sideways means spin.

If the controller disappears, the program stops both sides. A stick held perfectly still sends nothing, so silence alone does not stop the car.

## 🔧 Common changes

| | I want to change | Where |
| :-: | --- | --- |
| 🎮 | The controller's address (it can change after reconnecting) | `GAMEPAD` in `rover_input.py`; [how to find it](../../docs/setup.md#controller-address) |
| 🏎️ | The speed | `SPEED` in `rover_pins.py`. 30% is the only speed tested so far |
| 📍 | The pins after rewiring | Top of `rover_pins.py`, and the [wiring page](../../hardware/wiring.md) |

Why the August 16 safety changes were made: [journal entry](../../docs/journal/2026-08-16-safety-and-shared-modules.md).

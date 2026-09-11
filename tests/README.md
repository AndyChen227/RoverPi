# RoverPi Hardware Tests

These files are focused hardware-validation scripts, not an automated unit-test
suite. Run them manually on the Raspberry Pi, one at a time.

## Safety before every run

1. Read [`docs/wiring.md`](../docs/wiring.md) and confirm the BCM map.
2. Inspect the LiPo, fuse, switch, wiring polarity, insulation, and strain relief.
3. Lift all four wheels clear of people, cables, and the floor.
4. Keep the physical power switch reachable.
5. Use the documented 30% PWM; do not increase speed during validation.
6. For gamepad tests, discover the current main-controller `eventX` and update
   `GAMEPAD` in [`rover_input.py`](rover_input.py) first.
7. Treat Ctrl+C and the `finally` cleanup as software protection, not a
   replacement for physical power removal.

## Shared modules

The pin numbers, polarities, and controller thresholds used to be copied into
every test file. They now live in two modules that the tests import, so a
wiring change or a threshold change is made once.

| File | Contents |
|---|---|
| `rover_pins.py` | Verified BCM pin map, verified direction polarities, 30% test speed, and the movement commands |
| `rover_input.py` | DualSense device path, the observed `0..255` calibration, the shared dead zone, and the reading loop |
| `rover_lidar.py` | STP-23L port discovery, frame layout, frame reader, point parsing, and per-frame statistics |

All three are plain modules in `tests/`, not a `src/` package. Runtime code moves
into `src/` only after turning, controller discovery, and fail-safe behavior
are stable enough to deserve a reusable control layer.

`rover_lidar.py` is specific to the STP-23L: CH9102F adapter (`1A86:55D4`),
`/dev/ttyACM0`, 230400 baud, 195-byte frames. **None of it applies to the RPLIDAR C1**
(CP2102N `10c4:ea60`, `/dev/ttyUSB0`, 460800 baud, a different protocol). No C1 script
exists in this directory yet; the C1 was brought up with the official SDK demo, as
recorded in [`docs/rplidar-c1.md`](../docs/rplidar-c1.md).

`rover_lidar.py` 只适用于 STP-23L。**它的任何内容都不适用于 RPLIDAR C1**（CP2102N、`/dev/ttyUSB0`、
460800 波特率、不同的协议）。本目录目前还没有 C1 脚本；C1 调试使用的是官方 SDK 演示程序，见
[`docs/rplidar-c1.md`](../docs/rplidar-c1.md)。

`rover_lidar.py` deliberately contains **no** obstacle-judgment logic. That layer
needs three numbers that do not exist yet — what a true no-echo returns, whether
`confidence` ever leaves 100, and the braking distance at 30% PWM — and a
threshold invented before those measurements would be a guess wearing a function
name.

## Recommended order and status

| Order | File | Purpose | Physical status |
|---:|---|---|---|
| 1 | `test_gamepad_input.py` | Print directions without moving motors | Verified 2026-08-16, including the disconnect watchdog |
| 2 | `test_motor_channel1.py` | Left side forward for one second | Verified 2026-08-16; the corrected forward polarity was confirmed |
| 3 | `test_gamepad_motor_left.py` | DualSense controls left forward/backward/stop | Verified 2026-08-10; dead zone changed 2026-08-16 |
| 4 | `test_motor_channel2.py` | Right side forward for one second | Verified 2026-08-16 |
| 5 | `test_motor_channel2_backward.py` | Right side backward for one second | Verified 2026-08-16 |
| 6 | `test_all_motors.py` | Four-wheel forward/stop/backward/stop | Verified 2026-08-16 |
| 7 | `test_gamepad_all_motors.py` | Full left-stick driving test | Verified 2026-08-16 **on the ground**: forward, backward, stop, both spin turns, and stop-on-disconnect, over about 10 continuous minutes on wood floor |

Only entry 3 has not been re-run since the August 16 changes; every other line
was confirmed on the rover that day.

Entries 1–6 were run with all four wheels lifted. Entry 7 was run on the ground:
an indoor wood floor at 30% PWM for about ten continuous minutes, including the
mid-drive disconnect test. Ground driving is therefore a completed milestone, not
a pending one.

Run a test from the repository root, for example:

```bash
python3 tests/test_all_motors.py
```

## Lidar scripts / 激光模组脚本

None of these touch GPIO or move a motor. They read the serial port only, so
they are safe to run with the motor supply disconnected — which is how they
should be run.

这几个脚本都不碰 GPIO、不驱动电机，只读串口，因此应当在断开电机电源的状态下运行。

| File | Purpose | Physical status |
|---|---|---|
| `lidar_raw_dump.py` | Prove bytes arrive; save 2 s of raw data | Run 2026-08-21 on the bench |
| `lidar_frame_probe.py` | Frame-length and candidate-field exploration | Run 2026-08-21 on the bench. **Kept as a historical record**: it still slices points at offset 8, the alignment that was later corrected to 10. Do not reuse its offsets |
| `lidar_live.py` | Continuous on-screen distance readout | Run 2026-08-21 on the bench |
| `lidar_characterize.py` | Record one labeled trial and append the evidence to `data/lidar/characterization.csv` | Run 2026-09-04 from the mounted position: twelve trials at 9.96–10.17 Hz with zero dropped bytes and zero false syncs. Port discovery by USB VID/PID confirmed working |

`lidar_characterize.py` exists because `lidar_live.py` produces impressions
rather than records. The August 21 boundary attempt concluded four things from
a screen readout, and on review three of them had never reached a boundary at
all. A trial that writes a row to a CSV can be re-read; a number that scrolled
past cannot.

Run the trials in [`docs/lidar-characterization.md`](../docs/lidar-characterization.md),
from the repository root:

```bash
python3 tests/lidar_characterize.py --label A2-tape-600 --truth 600
```

## Changes made on 2026-08-16 (physically re-run and verified)

These changes were made for safety and consistency, then confirmed on the rover
the same day. The movement sequences, verified pin states, and the 30% test
speed are unchanged.

1. **One dead zone instead of two.** The read-only rehearsal test used 35
   counts while the test that actually drove four wheels used 20. The narrower
   value was on the more dangerous script. Both now use 35.
2. **One rule for choosing the axis instead of two.** The rehearsal test used
   the dominant axis — whichever direction the stick is pushed furthest along
   wins. The driving test gave the horizontal axis absolute priority, so a
   slightly angled forward push printed `FORWARD` in rehearsal but would have
   spun the rover in place. The rehearsal script's dominant-axis rule is the
   better of the two and is now used everywhere.
3. **Protected direction reversal.** Reversing used to flip a direction pin
   while the motors were still turning. Both PWM channels are now held at zero
   for 50 ms before any direction change.
4. **Disconnect watchdog.** `read_loop()` blocked forever, so a dropped
   Bluetooth link left the last PWM command applied and the rover kept driving.
   The loop now polls with a timeout, checks that the controller device node
   still exists, and stops both channels when the controller is gone.
5. **No redundant GPIO writes.** An unchanged command no longer rewrites pins
   on every controller event.

Item 4 protects against a real disconnect. It deliberately does **not** stop
the rover merely because the controller has been quiet, because a DualSense
sends no events while the stick is held perfectly still. A stale-input timeout
would need its own physical test to confirm it does not interrupt normal
driving.

### Considered and rejected: dominant-axis hysteresis

With the stick held at exactly 45 degrees, `|dx|` and `|dy|` are within one
count of each other and a single count of noise flips the command between
forward and turning. Adding hysteresis — requiring the dominant axis to lead by
a margin before the command switches — would remove the flip.

It was tested on the rover instead and the flip does not occur in normal
driving: the stick has to be held on an exact diagonal, which its physical gate
makes hard to do by accident, and any push past that boundary resolves cleanly.
The extra state was not worth adding for a position nobody holds. Revisit this
only if a real drive produces stuttering on diagonals.

## Important boundaries

- Every Python file keeps detailed teaching comments alongside the verified pin
  states, 30% PWM, timing, thresholds, and movement priority.
- The turn functions in `rover_pins.py` are fully verified: the pin combinations
  were confirmed in a driving session after August 10, and the dominant-axis
  stick region that requests them was confirmed on the ground on August 16.
- No drift was noticed during the ground drive, but the operator was steering
  throughout, so open-loop straight-line tracking is still unmeasured.
- The fixed `/dev/input/event11` value documents the verified session but must
  be changed when Linux assigns a different number. Automatic controller
  discovery is still not implemented.
- These tests do not yet implement production startup behavior or standalone
  operation without an SSH session.

这些脚本用于手动硬件验证，不是自动单元测试。首次运行或改动后必须架空轮子并确认当前
手柄 `eventX`。前进、后退、停止和原地左右转都已实测通过。

第 1 到第 6 项为四轮架空运行；第 7 项 `test_gamepad_all_motors.py` 已在**地面**上运行
——室内木地板、30% PWM、连续约 10 分钟，其中包含行驶中断线停车测试。地面行驶已是完成
项，不再是待办项。直线未见跑偏，但全程有人打方向，开环直线性仍未测量。

2026-08-16 的改动统一了死区（35）与选轴规则（主导轴优先，取自预演脚本）、为换向
加入 50 毫秒断电保护、并加入手柄断线自动停车。这些改动当天已在实车上全部重新运行
确认，包括行驶中关闭手柄电源后四轮立即停止。

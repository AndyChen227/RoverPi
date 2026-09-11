# RoverPi Roadmap / 项目路线图

Status key: `[x]` physically verified or completed; `[~]` implemented but not physically verified; `[ ]` pending.

## Dependency chains / 依赖关系

Two capabilities are frequently confused, so they are stated here explicitly:

- **"What is in front of me"** comes from the lidar. It needs no encoders.
- **"Where am I"** comes from the wheel encoders. The lidar contributes nothing to it.

A plot of the driven path therefore depends on Phase 2 and Phase 3, not on any
distance sensor. Neither chain substitutes for the other.

这两种能力经常被混淆,在此明确写出:**"我前面有什么"**来自激光,不需要编码器;
**"我在哪"**来自轮式编码器,激光对它没有任何贡献。因此轨迹图依赖第 2、3 阶段,
而不依赖任何测距传感器。两条链路不能互相替代。

## The hardware track / 硬件线

The phases below describe what the **rover** does. A separate repository,
[RoverSpine](https://github.com/AndyChen227/RoverSpine), describes the
**electronics it runs on** — a twelve-month track designing custom boards from
zero PCB experience. The two advance independently and are never blocked on each
other: every RoverSpine board keeps the part it replaces, so this roadmap can
always fall back to the off-the-shelf hardware it was verified on.

Where they touch: RoverSpine Stage 1 serves the "no SSH" milestone below,
Stage 2 brings in the encoder wiring for Phase 2, Stage 3 adds a watchdog that
survives a hung Pi plus quadrature decoding that Python may not keep up with,
and Stage 5 adds the per-wheel current sensing that Phase 3 wants.

下面的阶段描述的是**车**能做什么。另一个仓库
[RoverSpine](https://github.com/AndyChen227/RoverSpine) 描述的是**车跑在什么电子
系统上**——一条从零 PCB 基础开始、为期十二个月的自制电路板路线。两条线各自推进，
互不阻塞：RoverSpine 每一个阶段都保留被它替换掉的部件，所以本路线图随时可以退回到
当初验证时用的成品硬件。

交汇点：Stage 1 服务于下面的"无 SSH 独立运行"；Stage 2 引入第 2 阶段的编码器接线；
Stage 3 增加一个 Pi 死机后仍然有效的看门狗，以及 Python 可能跟不上的正交解码；
Stage 5 增加第 3 阶段需要的单轮电流采样。

## Phase 0 — Mechanical assembly / 机械组装

- [x] Assemble the four-wheel chassis.
- [x] Install four motors, wheels, and upper deck.
- [x] Mount the Raspberry Pi, motor driver, battery, and protected power path.

## Phase 1 — Basic movement and safety / 基础移动与安全

- [x] Verify Channel 1 forward, backward, and stop.
- [x] Verify Channel 2 forward, backward, and stop.
- [x] Verify four-wheel forward, backward, and stop at 30% PWM.
- [x] Read DualSense input through Linux and Python `evdev`.
- [x] Verify DualSense-controlled forward, backward, and stop.
- [x] Implement differential spin-left and spin-right functions.
- [x] Physically verify left and right turns.
- [x] Share one dead zone and one axis rule between the rehearsal and driving tests.
- [x] Hold both PWM channels at zero before every direction reversal.
- [x] Stop safely on controller disconnect.
- [x] Physically verify the disconnect watchdog by powering the controller off mid-drive.
- [x] Re-run every verified sequence against the refactored scripts, including turning under the dominant-axis rule.
- [x] Drive on the ground under controller command, beyond wheels-lifted testing. *(2026-08-16: about 10 continuous minutes on an indoor wood floor at 30% PWM, including a mid-drive disconnect test.)*
- [ ] Measure open-loop straight-line tracking over a fixed distance with no steering correction.
- [ ] Replace the fixed `/dev/input/eventX` path with controller discovery.
- [ ] Decide whether a stale-input timeout is safe, given that a held stick emits no events.
- [ ] Run independently after SSH disconnect and at planned startup.
- [ ] Define and verify safe startup, shutdown, and emergency-stop procedures.

### RPLIDAR C1 bring-up / RPLIDAR C1 调试

A 360° scanning lidar was added on 2026-09-10. Its step-by-step plan, with a
done-condition for every step, lives in [`rplidar-c1.md` §6](rplidar-c1.md#step-1);
this list mirrors it. / 2026-09-10 加装 360° 扫描激光雷达。带完成条件的分步计划见
[`rplidar-c1.md` 第 6 节](rplidar-c1.md#step-1)，这里只做对应。

- [x] Mount the C1 at the front of the upper deck with the scan plane above every upper-deck component. *(2026-09-10; [photos](../photos/2026-09-11-rplidar-c1-mount/).)*
- [x] Verify the USB link, permissions, and health through the official SDK. *(2026-09-10/11: CP2102N `10c4:ea60`, `/dev/ttyUSB0`, 460800 baud, firmware 1.02, hardware rev 18, health 0.)*
- [x] Measure the angle convention. *(2026-09-11: 0° toward the chassis front, angles increase clockwise. See the [devlog](devlog/2026-09-10-11-rplidar-c1-bringup.md).)*
- [~] Check ranging against a tape. *(2026-09-11: within ≈ ±15 mm at 325 and 665 mm; too few points to separate offset from scale.)*
- [ ] Step 1 — Check plate rigidity and level; remove the loose lower-deck screw; secure the C1 cable and adapter.
- [ ] Step 2 — Measure the C1 offsets to the chassis front and centreline, and the scan-plane height.
- [ ] Step 3 — Confirm that 0° is the direction the rover drives when commanded forward.
- [ ] Step 4 — Ranging at three or more distances, three captures each, reported as medians.
- [ ] Step 5 — Check `vcgencmd get_throttled` during a long scan on power-bank supply.
- [ ] Step 6 — Find the C1 adapter by USB VID/PID instead of a fixed `/dev/ttyUSB0`.
- [ ] Step 7 — Write a reader from the Slamtec protocol document, without the SDK, and match it against `ultra_simple`.
- [ ] Step 8 — Report the front-sector minimum per revolution and detect stale data, still with no motor output.

### Obstacle stop / 障碍停车

The STP-23L single-point lidar enters here rather than in Phase 4 because an
obstacle stop is the same kind of behavior as the disconnect watchdog: it monitors
a condition and cuts motor output when it is met. It adds no autonomy — the
operator still drives. The autonomous behaviors stay in Phase 4.

单点激光在这里出现而不是在第 4 阶段,因为障碍停车和断线看门狗属于同一类行为:监测一个
条件,满足时切断电机输出,不增加任何自主性,驾驶的仍然是人。自主行为留在第 4 阶段。

- [x] Read the STP-23L over USB serial and determine the baud rate empirically. *(2026-08-21: 230400 baud; 195-byte frames decoded into 12 time samples.)*
- [~] Characterize it from the mounted position with no motors running. *(2026-09-04: twelve captures. Short-range accuracy confirmed and the questionable 300 mm result resolved as a bad reference measurement; `confidence` and `zero_pct` proven useless as validity flags; beam width measured at ≤2 mm. True no-echo, the dark-target range limit, and the checksum remain open. See the [devlog](devlog/2026-09-04-lidar-characterization.md).)*
- [ ] Measure the beam alignment: repeat the occlusion scan at a second distance and compare centres against the chassis centreline. A beam aimed 2° off inspects a point 35 mm to the side at 1 m.
- [x] Install the STP-23L in a fixed, forward-facing position at the front of the lower deck. *(Earlier versions said upper deck; corrected 2026-09-11.)* *(2026-08-22; [photographs](../photos/2026-08-22-lidar-installation/). The USB adapter and loose cable route still need final retention before motion testing.)*
- [ ] Measure the offset between the sensor face and the front of the chassis, so a reading can be converted to bumper distance.
- [ ] Measure braking distance at 30% PWM on a wood floor, and set the stop threshold from that measurement rather than from a guess.
- [ ] Add an obstacle stop that vetoes a forward command while the operator retains control.
- [ ] ~~Verify that a low-confidence reading and an absent reading both behave as *close*, never as *clear*.~~ **Superseded 2026-09-04:** `confidence` never leaves 100 and `zero_pct` never leaves 0, so neither can trigger anything. The fail-safe has to key off something the sensor actually varies — inter-frame spread is the only candidate observed so far. / **2026-09-04 作废**：置信度恒为 100、零值恒为 0，无法触发任何逻辑。失效保护必须建立在传感器真正会变化的量上，目前唯一的候选是帧间抖动。
- [ ] Define the fail-safe trigger from measured quantities, and verify that a stale reading, a wildly jittering reading, and a plausible-but-wrong reading all behave as *close*, never as *clear*.
- [ ] Verify the obstacle stop on the ground.
- [ ] Decide which sensor feeds the obstacle stop now that an RPLIDAR C1 is on the rover, and what happens to the STP-23L. *(Open since 2026-09-11. The C1 covers a full plane rather than a 2 mm needle, but its offsets, sector choice, and stale-data behavior are not yet characterized. See [`rplidar-c1.md` §5](rplidar-c1.md#open-decisions).)* / 车上已有 RPLIDAR C1，决定障碍停车用哪个传感器、STP-23L 如何处理。*（2026-09-11 起待定。C1 覆盖整个平面而不是 2 mm 的针，但其偏移、扇区选择与数据中断行为尚未标定。）*
- [ ] **Document the coverage honestly in the README before the behavior ships.** The beam inspects ≈1.4% of the chassis width at 500 mm. The behavior is *stops for walls directly ahead*, not *obstacle detection*, and the dangerous failure is believing otherwise. / **在功能发布前，把覆盖范围如实写进 README。** 光束在 500 mm 处只覆盖车宽的约 1.4%。这个功能是"对正前方墙面停车"，不是"障碍探测"，危险的失效是以为它是后者。

**Milestone exit:** the rover reliably drives forward, backward, left, and right; stops on command, on input failure, and before an obstacle directly ahead; and runs without an active SSH session. Driving in all four directions is done, on the ground and not only with the wheels lifted; the remaining work is controller independence, startup behavior, and the obstacle stop.

## Phase 2 — Encoder feedback / 编码器反馈

This phase gates the trajectory plot. Nothing downstream of it can report position.

本阶段是轨迹图的前置条件,在它之前没有任何东西能报告位置。

- [ ] Verify encoder power and voltage compatibility. **Do this before wiring anything:** Raspberry Pi 5 GPIO is not 5 V tolerant, and an encoder powered at 5 V may output 5 V logic. *(This measurement, and the encoder PPR below, are also the design inputs that gate [RoverSpine](https://github.com/AndyChen227/RoverSpine) Stage 2. They are facts about this rover's motors, so they are measured and recorded here. / 这项测量和下面的 PPR 同时也是 RoverSpine 第 2 阶段的设计输入。它们是这台车上电机的事实，因此在本仓库测量和记录。)*
- [ ] Determine the encoder PPR by turning a wheel through a known number of revolutions and counting pulses.
- [ ] Read quadrature A/B signals from each wheel.
- [ ] Determine direction, RPM, and traveled distance.
- [ ] Compare all four wheels under the same command.

## Phase 3 — Closed-loop control / 闭环控制

- [ ] Implement per-side or per-wheel speed measurement.
- [ ] Add PID speed control.
- [ ] Improve straight-line tracking and repeatable turns.
- [ ] Begin wheel odometry.
- [ ] Log odometry to a file during a drive.
- [ ] Plot the driven trajectory offline. *(Depends on Phase 2. A trajectory plot needs position, and position comes from the encoders.)*
- [ ] Drive a closed square and use the closing error of the plot as the odometry accuracy figure.

## Phase 4 — Sensors / 传感器

- [x] Acquire a single-point lidar: LDROBOT STP-23L, with a CH9102F USB adapter. *(Purchased 2026-08-18, bench-decoded 2026-08-21, and mounted facing forward 2026-08-22. See the [planning](devlog/2026-08-18-sensor-planning.md), [protocol](devlog/2026-08-21-stp23l-protocol-decoding.md), and [installation](devlog/2026-08-22-lidar-installation.md) logs.)*
- [ ] Select any further distance sensors and an IMU based on measured needs.
- [ ] Integrate and validate one sensor at a time.
- [ ] Reactive escape: after an obstacle stop, back off, turn a fixed amount, and re-measure.
- [x] Acquire a 360° scanning lidar: SLAMTEC RPLIDAR C1, serial version with a CP2102N USB adapter. *(Mounted 2026-09-10, brought up 2026-09-10/11. Bought before the fixed-beam obstacle stop had worked on the ground — the condition the servo item below had set for any sweep decision. Recorded rather than reconciled.)*
- [ ] Decide whether to mount the lidar on a servo. A fixed single beam cannot distinguish left from right; a sweep is what turns "something is ahead" into "go this way." *(The deferral condition — "until the fixed sensor has demonstrated where it falls short" — was met on 2026-09-04: the beam is ≤2 mm wide at 300 mm and inspects ≈1.4% of the chassis width at a plausible stopping distance. It finds walls and closed doors; chair legs, floor cables and door edges are invisible to it. The decision is now informed, but stays deferred until the fixed-beam obstacle stop works on the ground, because a sweep reuses the same braking logic and adds scan-rate-versus-speed problems on top of it.)* *(2026-09-11: an RPLIDAR C1 now provides a full-plane scan; whether this item is dropped has not been decided.)*
- [ ] Decide whether an IMU is needed, based on the heading error measured in the Phase 3 square test.

## Phase 5 — Computer vision / 计算机视觉

- [ ] Integrate a Raspberry Pi camera.
- [ ] Add OpenCV perception experiments after the base is dependable.

## Phase 6 — ROS 2

- [ ] Separate motors, encoders, sensors, and vision into maintainable nodes.
- [ ] Publish commands, wheel state, and sensor data.

## Phase 7 — Autonomous navigation / 自主导航

- [ ] Localization and sensor fusion.
- [ ] Mapping/SLAM.
- [ ] Path planning and obstacle avoidance.
- [ ] Controlled autonomous navigation experiments.

当前重点仍是第一阶段。四个方向的驾驶、断线安全停车和地面行驶都已实测通过，剩下的是手柄自动发现、无 SSH 独立运行、开环直线性的实际测量，以及新加入的障碍停车。编码器与自动驾驶不会在底盘可靠之前提前开始。

2026-08-18 购入单点激光测距模块；8 月 21 日完成 USB 串口协议台面解码；8 月 22 日完成车头固定朝前安装。
安装只证明硬件位置，不代表安装后测距或障碍停车已经验证。它的第一个功能（障碍停车）归入第 1 阶段，
因为那是安全行为而非自主能力；真正的自主避障留在第 4 阶段。轨迹图依赖编码器，不依赖激光。

2026-09-10 加装思岚 RPLIDAR C1 360° 扫描激光雷达，9 月 10–11 日在电机断电状态下完成连接、角度约定与测距抽查。
它的购买早于固定单束障碍停车在地面跑通，这一点如实记录。它在障碍停车中的角色、STP-23L 的去留、舵机扫描项是否取消，
都还没有决定。下一次调试从 [`rplidar-c1.md`](rplidar-c1.md#step-1) 的第 1 步开始。

2026-08-16 的安全改动当天已在实车上全部验证，因此计入已完成项。当天的完整手柄驾驶测试是在地面上完成的（室内木地板，30% PWM，连续约 10 分钟），因此"地面行驶"也计入已完成项。

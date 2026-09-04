# September 4, 2026 — First characterization from the mounted position

# 2026 年 9 月 4 日——安装位置上的第一次表征测试

---

## English

### What was run

Twelve labeled captures with `lidar_characterize.py`, motor power off, the
module in its installed forward-facing position. Every run appended a row to
`data/lidar/characterization.csv`; raw bytes are under `data/raw/` (gitignored).
One additional occlusion scan used `lidar_live.py`.

The tool itself behaved: 9.96–10.17 Hz against a 10 Hz nominal rate, **zero
dropped bytes and zero false syncs in every single run**. Port discovery by
USB VID/PID found the adapter without a hardcoded device node. This also
confirms, incidentally, that the cable route survived the August 22
installation intact.

`reftof` stayed within 436–439 across all twelve runs, consistent with the
434–440 seen on the bench. No drift alarm.

### Result 1 — Short-range accuracy is good, and the August 21 anomaly is closed

| Target | Tape | Reading | Error |
|---|---:|---:|---:|
| Black router, perpendicular | 160 mm | 163 mm | **+3 mm** |
| White A4, perpendicular | 300 mm | 298 mm | **−2 mm** |

The bench session on August 21 read 372 mm at a claimed 300 mm and left a +72 mm
non-linearity hypothesis open. Two clean perpendicular measurements now put the
short-range error at a few millimetres. **The bench reference distance was
wrong; the module is not non-linear at short range.** Group A of the trial plan
exists specifically to settle this, and it is settled.

### Result 2 — `confidence` has no diagnostic value

Across all twelve captures — including readings wrong by more than 200 mm —
the confidence field read **100 in every one of the 7,000-plus points sampled**.
It never varied. `zero_pct` was likewise 0.0% in every run.

An obstacle stop that gates on `confidence` or on the presence of zeros would
never have fired, in any condition produced today. Both fields are removed from
consideration as validity signals.

### Result 3 — `intg` tracks echo strength, not distance

The bench trend (17842 → 27926 → 40960 across 300/600/1000 mm) suggested
integration count rises with distance. Today's first capture broke that: a
**black router at 160 mm saturated `intg` at 40960 (100% of points)** while
returning a 2 mm spread and +3 mm accuracy.

The bench trend was an artifact of holding reflectivity constant. What `intg`
actually tracks is how weak the echo is, which is reflectivity **and** distance
together. Comparing the two saturating cases — black at 160 mm, white at
1000 mm — puts the router's 905 nm reflectivity at roughly 1/40 of white paper,
about 2%. Carbon black absorbs in the near infrared as well as the visible, so
black plastic is genuinely dark to this sensor in a way its visible colour only
partly predicts.

Two consequences:

- **Saturation alone is not a validity signal.** A perfectly good reading
  saturated it. A rule of the form "refuse forward motion when `intg` is
  maxed" would stop the rover for any dark object anywhere ahead.
- Predicted dark-target range, scaling as the square root of reflectivity:
  roughly 1.2 m against the 7.5 m specification. **Not yet measured** — B3 is
  still open.

### Result 4 — A tilt-error conclusion was reached and then retracted

Rotating a white A4 card at 300 mm produced a clean monotonic curve:

| Angle | Reading | Error | Frame spread |
|---:|---:|---:|---:|
| 0° | 298 mm | −2 mm | 11 mm |
| 30° | 403 mm | +103 mm | 10 mm |
| 45° | 428 mm | +128 mm | 16 mm |
| 60° | 466 mm | +166 mm | 27 mm |
| 75° | 532 mm | +232 mm | **194 mm** |

This was initially read as a systematic sensor bias in which tilt inflates the
reported distance — always in the dangerous direction, and invisible to every
status field. A follow-up holding the angle at roughly 45° and varying distance
against a large target refuted it:

| Tape | Reading | Error |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

The error changed sign at a constant angle. No sensor bias does that. The cause
is geometric: on a tilted target the phrase "the distance to the target" is not
defined until you know which point the beam strikes, and at 45° a lateral
aiming offset maps 1:1 into range error. Fitting the first table to
`error = offset × tan(angle)` implies aiming offsets of 178, 128, 96 and 62 mm —
all within hand-positioning error, and the monotonic shape falls out of `tan`
rather than out of the sensor.

**The tilt-bias conclusion is withdrawn.** Any real tilt effect is smaller than
the ±50 mm uncertainty of the setup. Written up separately in
[`notes/debugging/tilt-error-was-aim-point-error.md`](../../notes/debugging/tilt-error-was-aim-point-error.md).

What survives from the angle series: at 75° the **frame-to-frame** spread was
194 mm, with medians swinging between 365 and 557 mm. That is not a positioning
artifact — it is genuine instability at grazing incidence, and it is the one
degradation signal today that a driver layer could actually act on.

### Result 5 — The beam is a needle, and that is the finding that matters

An occlusion scan settled the beam width. A book was slid laterally across the
beam 300 mm from the emitting face, with a wall at 930 mm as the background.
The reading transitioned from 930 mm to 300 mm between the 51 and 53 mm marks:

> **Beam width ≤ 2 mm at 300 mm. Divergence ≤ 0.4°.**

The bound is set by the 2 mm push increment, so the true width may be smaller.

This rules out the competing explanation for the angle series — a 2 mm beam
cannot spill past an A4 sheet whose projected width at 75° is still 54 mm. The
beam was on the card throughout.

It also settles something larger. The chassis is 230 mm wide. At 500 mm ahead,
a plausible obstacle-stop distance, the beam is about 3 mm across:

> **The sensor inspects roughly 1.4% of the width the rover has to clear.**

It will find a wall or a closed door every time. A chair leg two centimetres off
the axis, a cable on the floor, the edge of a half-open door, or a foot will not
appear at all. This is not a defect; it is what a fixed single-point rangefinder
is. But it means the Phase 1 obstacle stop must be documented as *stops for
walls directly ahead*, never as *obstacle detection*. The dangerous failure is
not the 1.4% coverage — it is believing the coverage is higher.

The roadmap defers the servo-sweep decision until "the fixed sensor has
demonstrated where it falls short." It has now done so, with a number.

### What is still open

- Beam alignment: repeat the occlusion scan at 600 mm and compare centres
  against the chassis centreline. A beam aimed 2° off inspects a point 35 mm to
  the side at 1 m, which is worse than having no sensor.
- Offset A and height B (plan items P2, P3) — still unmeasured, and every
  threshold depends on A.
- B1 mirror no-echo, B3 dark-target range limit, B5 below-minimum: not run.
- Braking distance at 30% PWM: not run, and the threshold cannot be chosen
  without it.
- Checksum algorithm: still unknown; today's captures give plenty of material.

### Method note

Two capture files were taken with a target whose reference distance was
estimated rather than measured, and both produced misleading first
interpretations. Every subsequent run used a tape from the emitting face.
On tilted targets a tape is not sufficient — the aim point has to be known too,
which is why the occlusion scan came before any further angle work.

---

## 中文

### 这次跑了什么

用 `lidar_characterize.py` 做了 12 次带标注的采集，全程断开电机电源，模组保持
8 月 22 日安装后的朝前固定位置。每次采集向 `data/lidar/characterization.csv`
追加一行，原始字节存在 `data/raw/`（不入库）。另外用 `lidar_live.py` 做了一次
遮挡扫描。

工具本身表现正常：帧率 9.96–10.17 Hz（标称 10 Hz），**12 次采集丢弃字节全部为 0，
假帧头全部为 0**。按 USB VID/PID 自动发现端口，不需要写死设备节点。这顺带也
确认了 8 月 22 日安装后线缆走向完好。

`reftof` 在 12 次中保持在 436–439，与台面上的 434–440 一致，无温漂告警。

### 结论 1——近距精度良好，8 月 21 日的疑点结案

| 目标 | 卷尺 | 读数 | 误差 |
|---|---:|---:|---:|
| 黑色路由器，垂直 | 160 mm | 163 mm | **+3 mm** |
| 白色 A4，垂直 | 300 mm | 298 mm | **−2 mm** |

8 月 21 日台面测试在标称 300 mm 处读到 372 mm，留下了"近距非线性"的假说。现在
两次干净的垂直对照把近距误差压到毫米级。**当时的参考距离量错了，模组在近距
没有非线性。** 试验计划里的 A 组就是为这件事设的，现在可以结案。

### 结论 2——置信度字段没有诊断价值

12 次采集、7000 多个采样点，**置信度全部是 100**，包括那些错了 200 毫米以上的
读数。它一次都没有变过。`zero_pct` 同样在每一次都是 0.0%。

也就是说，一个以"置信度下降"或"出现零值"为触发条件的障碍停车，在今天制造出的
任何一种工况下都**不会触发**。这两个字段从有效性判据里剔除。

### 结论 3——积分次数反映的是回波强弱，不是距离

台面上那组 17842 → 27926 → 40960（对应 300/600/1000 mm）看起来像"距离越远
积分越高"。今天第一次采集就打破了它：**黑色路由器在 160 mm 处积分顶格 40960
（100% 的点）**，而读数极差只有 2 mm、误差 +3 mm。

台面上的趋势是"反射率固定不变"造成的假象。积分次数真正反映的是回波有多弱，
而回波弱既可能来自距离远，也可能来自目标黑。对比两个顶格工况——黑色 160 mm
与白色 1000 mm——可以反推出路由器外壳在 905 nm 的反射率约为白纸的 1/40，也就是
2% 左右。黑色塑料里的炭黑在近红外一样吸光，所以它对这个传感器是真的黑，而这一点
从可见光颜色只能部分推断出来。

两个后果：

- **顶格本身不能当作有效性判据。** 一个完全正确的读数就把它顶满了。写成
  "积分顶格就禁止前进"的规则，会让小车在前方出现任何深色物体时寸步难行。
- 按反射率开方外推，深色目标的量程大约是 1.2 m，而不是手册的 7.5 m。
  **尚未实测**，B3 仍然挂着。

### 结论 4——一个斜面误差结论被得出，然后被推翻

把白色 A4 卡纸放在 300 mm 处逐步旋转，得到一条很干净的单调曲线：

| 角度 | 读数 | 误差 | 帧间抖动 |
|---:|---:|---:|---:|
| 0° | 298 mm | −2 mm | 11 mm |
| 30° | 403 mm | +103 mm | 10 mm |
| 45° | 428 mm | +128 mm | 16 mm |
| 60° | 466 mm | +166 mm | 27 mm |
| 75° | 532 mm | +232 mm | **194 mm** |

当时的解读是：倾斜会系统性地把读数抬高，而且永远朝危险方向偏，所有状态字段
都察觉不到。随后把角度固定在约 45°、改用大面积目标、只改距离的对照试验推翻了它：

| 卷尺 | 读数 | 误差 |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

角度不变，误差却变了号。没有任何传感器偏差会这样。原因是几何：目标一旦倾斜，
"到目标的距离"这句话在不知道光束打中哪一点之前就没有定义，而在 45° 时，
瞄准点的横向偏移和距离误差是 1:1 的。用 `误差 = 横向偏移 × tan(角度)` 去拟合
上面那张表，反推出的偏移是 178、128、96、62 mm——全部落在手工摆放的误差范围内，
而那条单调曲线来自 `tan`，不是来自传感器。

**斜面偏差的结论撤回。** 真实的斜面效应（如果存在）小于这套装置 ±50 mm 的
不确定度。单独记在
[`notes/debugging/tilt-error-was-aim-point-error.md`](../../notes/debugging/tilt-error-was-aim-point-error.md)。

角度那组里唯一活下来的结论：75° 时**帧间**抖动达到 194 mm，帧中位数在 365 与
557 之间摆动。这不是摆放误差能造成的，是掠射角下真实的测量不稳定——也是今天
唯一一个驱动层真正能用来判断"读数变差了"的信号。

### 结论 5——光束是一根针，这才是今天最重要的发现

用遮挡扫描定出了光束宽度：把一本书在距出光面 300 mm 处横向推过光路，背景是
930 mm 外的墙。读数在直尺 51 mm 与 53 mm 之间从 930 跳到 300：

> **光束宽度 ≤ 2 mm（在 300 mm 处），发散角 ≤ 0.4°。**

这是上界，因为推进步长就是 2 mm，真实宽度可能更细。

这排除了角度那组的另一种解释——2 mm 的光束不可能从 A4 纸边溜过去，那张纸在 75°
时的投影宽度仍有 54 mm。光束全程都在纸上。

它同时定下了一件更大的事。底盘宽 230 mm；在 500 mm 处（一个合理的障碍停车
距离），光束大约 3 mm 宽：

> **传感器检查的宽度，约占小车必须通过的宽度的 1.4%。**

墙和关着的门每次都能发现。偏离光轴两厘米的椅子腿、地上的电线、半开门的边缘、
人的脚，则完全不会出现。这不是缺陷，这就是固定单点测距的本来面目。但它意味着
第 1 阶段的障碍停车必须写成"**对正前方的墙面停车**"，绝不能写成"障碍探测"。
危险的不是 1.4% 这个覆盖率，而是**以为覆盖率比这高**。

路线图把"是否上舵机扫描"的决定推迟到"固定传感器展示出它的不足之后"。现在它
展示出来了，而且有了数字。

### 仍然挂着的事

- 光束指向：在 600 mm 处重做一次遮挡扫描，把中心与车身中线对比。光束若偏 2°，
  在 1 m 处就检查到旁边 35 mm 的地方——那比没有传感器更危险。
- 偏移 A 与高度 B（计划中的 P2、P3）尚未测量，而所有阈值都依赖 A。
- B1 镜面无回波、B3 深色量程上限、B5 低于下限：均未执行。
- 30% PWM 下的制动距离：未测，没有它就无法选阈值。
- 校验算法仍然未知；今天的采集提供了充足的材料。

### 方法上的教训

有两次采集的参考距离是估的而不是量的，两次都导致了错误的第一解读。此后每次
都用卷尺从出光面量起。而在倾斜目标上，光靠卷尺不够——还必须知道光束打在哪，
这也是为什么遮挡扫描必须排在后续所有角度试验之前。

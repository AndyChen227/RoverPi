# A monotonic curve that came from the tape, not the sensor

# 一条来自卷尺而不是传感器的单调曲线

**Date / 日期**: September 4, 2026
**Subsystem / 子系统**: STP-23L laser rangefinder, post-installation characterization
**Cost / 代价**: caught within the same session, by the follow-up test that was
designed to refine the conclusion rather than to check it

---

## 🇬🇧 English

### What happened

A white A4 card was placed 300 mm from the emitting face and rotated away from
perpendicular in five steps. The reported distance rose monotonically:

| Angle | Reading | Error |
|---:|---:|---:|
| 0° | 298 mm | −2 mm |
| 30° | 403 mm | +103 mm |
| 45° | 428 mm | +128 mm |
| 60° | 466 mm | +166 mm |
| 75° | 532 mm | +232 mm |

The conclusion drawn was that tilt inflates the reported distance — a systematic
sensor bias, always in the dangerous direction, invisible to `confidence` and to
`zero_pct`. It was written up as the most important result of the session.

### Why it looked so convincing

Every property a real finding is supposed to have was present:

- **It was monotonic.** Five points, no reversals. Random error does not do this.
- **It was one-directional.** Every error was positive, which matched a physical
  story about pulse spreading on a tilted surface.
- **It was low-variance.** At 30° and 45° the frame-to-frame spread was 10 and
  16 mm, so the sensor was confidently and stably reporting a wrong number —
  exactly the profile of a dangerous systematic bias.
- **It confirmed an expectation.** Grazing incidence is a known weakness of
  single-point time-of-flight sensors, so the result arrived pre-believed.

### Why it was wrong

The next test held the angle at roughly 45° against a large target and varied
distance instead:

| Tape | Reading | Error |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

The error changed sign at a constant angle. No sensor bias behaves that way, so
the error had to be coming from the setup.

It was. **On a tilted target, "the distance to the target" has no single value.**
Every point on the surface is at a different range, so the number is only
defined once you know which point the beam strikes. The tape was measured to an
assumed aim point; the sensor reported the actual one.

The sensitivity is brutal. For a target tilted by angle *α*, a lateral offset
*b* between the assumed and actual aim point produces:

```
range error = b × tan(α)
```

At 45° that is 1:1 — aim 46 mm off, read 46 mm long. At 75°, `tan` is 3.73, so
62 mm of aiming error becomes 232 mm of range error.

Fitting the original table to that formula gives implied aiming offsets of 178,
128, 96 and 62 mm. All four are ordinary hand-positioning errors for a card
being repositioned by hand between runs. **The monotonic shape came out of
`tan(α)`, not out of the sensor.** The curve was real; the interpretation was
not.

The beam width measurement taken afterwards closed off the remaining doubt from
the other direction. The beam is ≤ 2 mm wide at 300 mm, so there is no large
spot averaging over the surface to soften an aiming error — wherever the needle
lands *is* the reading. A narrow beam makes this failure mode worse, not better.

### What to do differently

- **On any tilted target, measure where the beam lands before trusting a tape
  measure.** The occlusion scan takes ten minutes and should precede every angle
  trial, not follow it.
- **A monotonic curve is not evidence of a mechanism.** `tan`, `1/d²` and
  exponential decay all produce smooth confident curves from setup geometry
  alone.
- **Design the follow-up to break the conclusion, not to refine it.** The test
  that caught this was run to answer "is the error additive or proportional" —
  a question that presumes the effect is real. It found the sign change by
  accident. A test aimed at falsification would have found it deliberately.
- Note what did survive: at 75° the frame-to-frame spread was 194 mm, with
  medians swinging between 365 and 557 mm. Positioning error cannot produce
  that, because the card was not moving. Grazing-incidence instability is real
  even though the bias was not.

### Related

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  — the August 21 version of the same mistake: a stable, plausible number that
  matched expectations and was not what it appeared to be. Both times the
  warning sign was the same, and both times it was read as reassurance:
  **the data looked too clean for a measurement that difficult.**

---

## 🇨🇳 中文

### 发生了什么

把白色 A4 卡纸放在距出光面 300 mm 处，从垂直开始分五档旋转，读数单调上升：

| 角度 | 读数 | 误差 |
|---:|---:|---:|
| 0° | 298 mm | −2 mm |
| 30° | 403 mm | +103 mm |
| 45° | 428 mm | +128 mm |
| 60° | 466 mm | +166 mm |
| 75° | 532 mm | +232 mm |

当时的结论是：倾斜会系统性地抬高读数——一个传感器固有偏差，永远朝危险方向偏，
而且 `confidence` 和 `zero_pct` 完全察觉不到。这个结论被当作当次测试最重要的
成果写了下来。

### 它为什么看起来那么可信

一个真发现该有的特征，它全都有：

- **单调。** 五个点没有一次回头。随机误差不会这样。
- **单向。** 五次误差全为正，正好对得上"斜面把回波脉冲在时间上抹开"的物理故事。
- **低方差。** 30° 和 45° 的帧间抖动只有 10 mm 和 16 mm——传感器**稳定而自信地**
  报出一个错误的数，这正是危险系统偏差应有的样子。
- **符合预期。** 掠射角本来就是单点 ToF 传感器的已知弱点，所以这个结果是
  "早就相信了才看到的"。

### 它为什么是错的

下一个试验把角度固定在约 45°、换成大面积目标、只改距离：

| 卷尺 | 读数 | 误差 |
|---:|---:|---:|
| 200 mm | 245 mm | +45 mm |
| 300 mm | 347 mm | +47 mm |
| 500 mm | 454 mm | **−46 mm** |

角度不变，误差变了号。没有任何传感器偏差会这样，所以误差只能来自装置本身。

确实如此。**目标一旦倾斜，"到目标的距离"就没有唯一值。** 表面上每一点的距离
都不同，只有知道光束打中哪一点，这个数才有定义。卷尺量的是"以为会打中的点"，
传感器报的是"实际打中的点"。

灵敏度高得离谱。目标倾斜 *α* 时，假想瞄准点与实际瞄准点之间的横向偏移 *b*
造成的误差是：

```
距离误差 = b × tan(α)
```

45° 时是 1:1——瞄偏 46 mm，就读长 46 mm。75° 时 `tan` 等于 3.73，62 mm 的瞄准
误差会变成 232 mm 的距离误差。

用这个公式去拟合最初那张表，反推出的瞄准偏移是 178、128、96、62 mm。四个数
全都是"每换一次角度用手重新摆一次卡纸"的正常误差量级。**那条单调曲线来自
`tan(α)`，不是来自传感器。** 曲线是真的，解读是假的。

随后测出的光束宽度从另一个方向堵死了剩余的疑问：光束在 300 mm 处 ≤ 2 mm 宽，
不存在一个大光斑在表面上做平均、把瞄准误差抹平——**针尖落在哪里，读数就是
哪里**。光束越细，这个失效模式越严重，不是越轻。

### 下次该怎么做

- **在任何倾斜目标上，先测出光束落点，再相信卷尺。** 遮挡扫描只要十分钟，
  应该排在所有角度试验**之前**，而不是之后。
- **单调曲线不构成机制的证据。** `tan`、`1/d²`、指数衰减，都能仅凭装置几何
  就产生一条平滑而自信的曲线。
- **后续试验要设计成"打破结论"，而不是"细化结论"。** 抓到这次错误的那个试验，
  本来是为了回答"误差是加法还是乘法"——这个问题本身就预设了效应是真的。它是
  **碰巧**撞见了变号。如果一开始就以证伪为目标，就会是**故意**发现它。
- 记下确实活下来的部分：75° 时帧间抖动达到 194 mm，帧中位数在 365 与 557 之间
  摆动。摆放误差造不出这个，因为采集期间卡纸没有动。掠射角下的测量不稳定是
  真实存在的，尽管那个偏差不是。

### 相关

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  ——8 月 21 日那次同类错误：一个稳定、合理、符合预期的数字，结果并不是它看
  起来的那个东西。两次的警告信号是同一个，而且两次都被当成了安心的理由：
  **对于一次这么困难的测量来说，数据干净得不正常。**

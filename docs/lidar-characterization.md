# STP-23L Characterization Plan / 安装后表征测试计划

**Status / 状态**: written 2026-09-03. **Partially run on 2026-09-04** — results
in [`devlog/2026-09-04-lidar-characterization.md`](devlog/2026-09-04-lidar-characterization.md).
This document remains the method; the devlog is the record.

本文写于 2026-09-03，**2026-09-04 部分执行**，结果见
[`devlog/2026-09-04-lidar-characterization.md`](devlog/2026-09-04-lidar-characterization.md)。
本文保留方法，devlog 才是记录。

| Trial / 试验 | Status / 状态 |
| --- | --- |
| A1 300 mm perpendicular / 300 mm 垂直对照 | ✅ 298 mm, −2 mm. Closes the August 21 +72 mm anomaly / 8 月 21 日的 +72 mm 疑点结案 |
| A2–A5 600 mm and beyond / 600 mm 以上 | ⏳ not run / 未执行 |
| B1 mirror no-echo / 镜面无回波 | ⏳ not run / 未执行 |
| B2 open-sightline no-echo / 空旷视线无回波 | ⏳ not run / 未执行 |
| B3 dark-target range limit / 深色目标量程上限 | ⏳ 160 mm works; limit not found. Predicted ≈1.2 m / 160 mm 可用，上限未找到，预测约 1.2 m |
| B4 grazing incidence / 掠射角 | ⚠️ run, then **retracted** — see [`notes/debugging/tilt-error-was-aim-point-error.md`](../notes/debugging/tilt-error-was-aim-point-error.md). Must be repeated with a known aim point / 已执行但**结论撤回**，必须在已知光束落点后重做 |
| B5 below minimum range / 低于量程下限 | ⏳ not run / 未执行 |
| P2 offset A / 偏移 A | ⏳ not measured / 未测量 |
| P3 height B / 高度 B | ⏳ not measured / 未测量 |
| Beam width / 光束宽度 | ✅ ≤ 2 mm at 300 mm, divergence ≤ 0.4° / 300 mm 处 ≤ 2 mm，发散角 ≤ 0.4° |
| Beam alignment / 光束指向 | ⏳ second scan at 600 mm still needed / 需在 600 mm 处再扫一次 |

> [!IMPORTANT]
> **Any trial with a tilted target must be preceded by an occlusion scan that
> locates the beam.** On a tilted surface the tape measures an assumed aim point
> while the sensor reports the actual one, and at 45° the two differ 1:1 in
> millimetres. This invalidated the first B4 attempt entirely.
>
> **任何倾斜目标的试验，都必须先用遮挡扫描定出光束落点。** 斜面上卷尺量的是
> "以为的瞄准点"，传感器报的是"实际打中的点"，45° 时两者的毫米差是 1:1 的。
> 第一次 B4 就是因此整组作废。

---

## 1. Why this session exists / 这次测试要解决什么

[`lidar-protocol.md`](lidar-protocol.md) §5 lists five open questions. Every one
of them blocks the obstacle stop, because an obstacle stop is a rule of the form
"if the reading means X, refuse forward motion" — and nobody yet knows what the
readings mean when the sensor fails.

第 5 节列了五个未决问题，每一个都卡着障碍停车。障碍停车是一条"读数满足 X 就
禁止前进"的规则，而现在还没有人知道传感器失效时读数长什么样。

| Open question / 未决问题 | Which trials answer it / 由哪些试验回答 |
| --- | --- |
| What does a true no-echo return? / 真正无回波返回什么？ | B1 B2 B3 |
| Does `confidence` ever leave 100? / 置信度会不会离开 100？ | B1 B2 B3 B4 |
| Does `intg` saturation predict bad data? / 积分顶格能否预警？ | A4 A5 B3 B4 |
| Checksum algorithm? / 校验算法？ | 离线分析任意一次 `data/raw/*.bin` |
| Real range on dark/oblique surfaces? / 深色与斜面的真实量程？ | B3 B4 |

The August 21 boundary attempt failed to reach a boundary in three of four
tests. **The success criterion for this session is therefore inverted: it has
not gone well until at least one measurement genuinely fails.** A session where
everything reads 100 confidence has established nothing new.

8 月 21 日那轮四项里有三项根本没触到边界。**所以这次的成功判据是反的：在至少
制造出一次真正失败的测量之前，这次测试都不算做完。** 全程置信度 100 的一轮，
什么也没证明。

---

## 2. Before anything else / 动手之前

> [!CAUTION]
> **Motor power stays off for this entire session.** Main switch off, or the
> LiPo unplugged. Nothing here needs the wheels to turn, and a rover that cannot
> move is a rover that cannot run over the tape measure.
>
> **本次全程断开电机电源**（主开关断开，或直接拔掉 LiPo）。这里没有任何一项
> 需要轮子转动，而不会动的车不会压到卷尺。

| # | Task / 事项 | Record where / 记到哪 |
| --- | --- | --- |
| P1 | Secure the CH9102F adapter and dress the cable clear of wheels, with strain relief at both ends / 固定转接板，线缆理顺远离车轮，两端做拉力缓解 | photo + `docs/hardware.md` |
| P2 | Measure **offset A**: sensor emitting face → the most forward point of the chassis, horizontally / 测**偏移 A**：探头出光面到车头最前端的水平距离 | `docs/hardware.md` |
| P3 | Measure **height B**: emitting face centre → ground / 测**高度 B**：出光面中心离地高度 | `docs/hardware.md` |

Offset A is what converts a reading into bumper distance:
`bumper_clearance = reading − A`. Without it every threshold discussed later is
measured from the wrong place. Height B decides what the beam hits: too low and
it reads the floor, too high and it misses a low obstacle.

偏移 A 是把读数换算成"车头离障碍还有多远"的唯一依据：`保险杠余量 = 读数 − A`。
没有它，后面所有阈值都是从错误的位置量的。高度 B 决定光束打到什么：太低读地面，
太高就漏掉矮障碍。

---

## 3. Running a trial / 怎么跑一次试验

From the repository root, motor power off:

```bash
python3 tests/lidar_characterize.py --label <标注> [--truth <毫米>] [--seconds 8]
```

Each run appends one row to `data/lidar/characterization.csv` and saves the raw
bytes under `data/raw/` (gitignored). Hold the target still for the whole
capture. `--truth` is only for trials where a tape measure gives a reference.

每次运行向 `data/lidar/characterization.csv` 追加一行，并把原始字节存进
`data/raw/`（不入库）。采集期间目标必须保持不动。`--truth` 只有对照试验才需要。

Check the port first if it has never been plugged in on this boot:

```bash
python3 tests/lidar_characterize.py --list-ports
```

---

## 4. Group A — accuracy from the mounted position / 安装位置的精度对照

Target: a matte white card, **perpendicular to the optical axis**, measured with
a proper tape from the **emitting face**, not from the chassis edge.

目标物：哑光白卡纸，**垂直于光轴**，用卷尺从**探头出光面**量起，不是从车头量起。

| # | Distance | Command / 命令 |
| --- | --- | --- |
| A1 | 300 mm | `--label A1-tape-300 --truth 300` |
| A2 | 600 mm | `--label A2-tape-600 --truth 600` |
| A3 | 1000 mm | `--label A3-tape-1000 --truth 1000` |
| A4 | 2000 mm | `--label A4-tape-2000 --truth 2000` |
| A5 | 4000 mm | `--label A5-tape-4000 --truth 4000` |

A1 is the whole reason this group exists: the bench run read 372 mm at a claimed
300 mm, +72 mm, while 600 and 1000 were within 0.4%. Either the bench tape
measurement was wrong, or the module is non-linear at short range. Short range
is exactly where an obstacle stop operates, so this cannot stay unresolved.

A1 是这组存在的全部理由：台面测试在标称 300 mm 处读到 372 mm，高 72 mm，而
600 和 1000 的误差都在 0.4% 以内。要么那次卷尺量错了，要么模组在近距非线性。
而近距正是障碍停车工作的区间，这个问题不能挂着。

A4 and A5 also test the `intg` ceiling hypothesis: if `intg_sat_pct` reaches
100% while the distance is still accurate, saturation alone is **not** a
validity signal and cannot be used as one.

A4、A5 同时检验积分上限假说：如果 `intg_sat_pct` 已经 100% 而距离依然准确，
那么"顶格"本身**不是**有效性判据，不能拿来当判据用。

---

## 5. Group B — trials designed to fail / 以制造失败为目的的试验

This is the important group. Each trial states what it is trying to falsify.

这是关键的一组。每一项都写明它想证伪什么。

### B1 — True no-echo, specular escape / 真无回波：镜面偏折

Place a **mirror at roughly 45°** in front of the sensor at about 300 mm. A
mirror reflects the beam away instead of scattering it back, so almost no light
returns. This is the easiest way to produce a genuine no-echo indoors, and it
does not depend on finding an empty 7.5 m sightline.

在探头正前方约 300 mm 处放一面**大约 45° 的镜子**。镜面把光整个折走而不是漫
反射回来，接收端几乎收不到回波。这是室内制造真无回波最容易的办法，不需要先
找到一条 7.5 m 空旷视线。

```bash
python3 tests/lidar_characterize.py --label B1-mirror-45deg --seconds 15
```

Sweep the mirror slowly through 30°–60° during the capture. Watch whether
`distance` goes to 0, holds the last good value, or reports something plausible
but wrong — the last of these is the dangerous one.

采集过程中把镜子在 30°–60° 之间慢慢转动。重点看 `distance` 是归零、保持上一个
好值、还是给出一个看起来合理但错误的数——最后一种最危险。

### B2 — True no-echo, open sightline / 真无回波：空旷视线

Aim out of an open window or off a balcony with **nothing within 7.5 m** in the
beam path. Verify the path is clear by eye first; the August 21 attempt failed
because an object sat 2 m away and produced a perfectly healthy reading.

对着开窗或阳台外，光束路径 **7.5 m 内确认没有任何物体**。先用眼睛确认路径，
8 月 21 日那次就是因为 2 米外有东西，结果得到了一个完全健康的读数。

```bash
python3 tests/lidar_characterize.py --label B2-open-sky-day --seconds 15
python3 tests/lidar_characterize.py --label B2-open-sky-night --seconds 15
```

Run it twice, daylight and dark. Sunlight is a 905 nm noise source in its own
right, so the two conditions can fail differently. Note `noise` in both.

白天和夜间各跑一次。阳光本身就是 905 nm 波段的噪声源，两种条件的失效方式可能
不同。两次都记下 `noise` 值。

### B3 — Dark target, range limit / 深色目标的量程上限

Black velvet or black foam, perpendicular, at increasing distance until the
reading fails. Find the distance where it stops working, do not assume it.

黑绒布或黑色泡棉，垂直于光轴，逐步拉远直到读数失效。要找出它失效的距离，
不要假设。

```bash
for d in 500 1000 2000 3000 4000 5000; do
  python3 tests/lidar_characterize.py --label "B3-black-${d}" --truth "$d" --seconds 6
done
```

Stop when `zero_pct` becomes non-zero, then step back 500 mm and confirm the
last working distance. That distance, not the 7500 mm specification, is the real
detection envelope for dark obstacles.

一旦 `zero_pct` 不为零就停，退回 500 mm 确认最后一个可用距离。那个距离——而不是
手册的 7500 mm——才是深色障碍的真实探测范围。

### B4 — Grazing incidence / 掠射角

White card at 1000 mm, rotated from perpendicular toward parallel in steps.
A wall approached at an angle is the everyday version of this, and it is how a
corridor wall will present itself to the rover.

白卡纸放在 1000 mm 处，从垂直逐步转向平行。斜着靠近一面墙就是这个场景的日常
版本，走廊墙面对小车来说正是这样呈现的。

```bash
for a in 0 30 45 60 75 85; do
  python3 tests/lidar_characterize.py --label "B4-angle-${a}deg" --seconds 6
done
```

Record the angle at which it fails. Then answer the question that matters: does
it fail *loudly* (zeros, confidence drop) or *quietly* (a longer distance that
looks like clear road)? A quiet failure at a wall is the exact scenario that
drives a rover into it.

记下失效角度，然后回答真正重要的问题：它是**明显**失效（归零、置信度下降），
还是**安静**失效（给出一个更远的、看起来像"路是通的"的距离）？在墙面上的安静
失效，正是会把小车开进墙里的那种。

### B5 — Below minimum range / 低于量程下限

Card at about 10 mm, well inside the 30 mm specification limit.

卡片贴到约 10 mm，明显进入 30 mm 规格下限以内。

```bash
python3 tests/lidar_characterize.py --label B5-below-min-10mm --seconds 6
```

The bench run produced 1 mm here. Confirm it from the mounted position and check
whether it is distinguishable from a no-echo result. If B1/B2 also return small
numbers, the driver cannot tell "about to collide" from "nothing there" — and
those demand opposite responses.

台面测试这里读到 1 mm。在安装位置确认一次，并检查它与无回波结果是否可区分。
如果 B1/B2 也返回小数值，驱动层就无法区分"马上要撞"和"前面没东西"，而这两者
要求相反的反应。

---

## 6. Group C — beam geometry / 光束几何

### C1 — Spot width at 1 m / 1 米处的光斑宽度

Target board at 1000 mm. Slide a card in from the side, edge vertical, in small
steps. Record the position where the reading first changes, and the position
where it fully becomes the card's distance. The gap between them is the spot
width at 1 m.

靶板放 1000 mm。用一张卡片从侧面小步伸入光路，边缘保持竖直。记录读数开始变化的
位置，和读数完全变成卡片距离的位置，两者之差就是 1 m 处的光斑宽度。

This matters because a wide spot means the beam can catch the floor, a table
leg, or a doorframe before the obstacle that is actually ahead — the obstacle
stop would then fire for something the rover would have driven past.

这很重要：光斑越宽，光束越容易先打到地面、桌腿或门框，而不是正前方真正的障碍。
那样障碍停车就会为一个本来可以正常驶过的东西而触发。

### C2 — Beam centre height at 2 m / 2 米处的光束中心高度

Same card technique, but slide the card **vertically** at 2000 mm to find the
beam centre height. Compare against height B measured in P3.

同样的方法，但在 2000 mm 处**竖直方向**移动卡片，找到光束中心高度，与 P3 量到的
高度 B 对比。

The laser is 905 nm and invisible, so this is the way to find it. If the two
heights differ, the sensor is tilted, and over a 3 m detection distance a small
tilt puts the beam into the floor or over the top of a low obstacle. Record the
result even if it is "no measurable tilt" — that is also a finding.

905 nm 激光不可见，只能这样找。如果两个高度不一致，说明传感器有俯仰倾角；在 3 m
探测距离上，很小的倾角就足以让光束扎进地面或从矮障碍上方掠过。即使结论是"没有
可测的倾角"也要记下来——那同样是一个结果。

### C3 — Self-obstruction check / 车身自遮挡检查

Aim the whole rover at open space and confirm nothing on the vehicle itself
enters the beam: a cable tie, the lidar's own bracket, a corner of the deck.

把整车对着空旷方向，确认车上没有任何东西进入光路：扎带、支架、平台边角。

```bash
python3 tests/lidar_characterize.py --label C3-self-obstruction --seconds 10
```

A constant short reading that does not change when the rover is turned to face
something else is the signature. This is the same failure the `reftof` mistake
would have produced, arriving by a different route.

特征是：一个恒定的短读数，把车转向别处它也不变。这和当初把 `reftof` 当距离会
造成的故障是同一种，只是来路不同。

---

## 7. Exit criteria / 完成判据

- [ ] Offset A and height B are measured and recorded in `docs/hardware.md`.
- [ ] Every trial above has a row in `data/lidar/characterization.csv`.
- [ ] **At least one trial produced a genuinely failed measurement.**
- [ ] Each of the five open questions in `lidar-protocol.md` §5 is either
      answered with data, or explicitly restated as still unknown.
- [ ] A devlog entry records what was tried, what failed, and what is still open.

- [ ] 偏移 A 与高度 B 已量出并写进 `docs/hardware.md`。
- [ ] 上面每一项试验在 CSV 里都有一行。
- [ ] **至少有一次试验产生了真正失败的测量。**
- [ ] `lidar-protocol.md` 第 5 节的五个问题，逐条要么用数据回答，要么明确写"仍未知"。
- [ ] devlog 记录做了什么、什么失败了、什么仍然开放。

Nothing in this document sets an obstacle-stop threshold. That number comes from
braking distance measured with the motors running, which is a separate session
with the wheels on the ground and its own safety rules.

本文不设定任何障碍停车阈值。那个数字来自电机运行下实测的制动距离，属于另一次
测试——轮子落地、单独的安全规程。

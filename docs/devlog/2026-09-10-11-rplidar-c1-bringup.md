# September 10–11, 2026 — RPLIDAR C1 bring-up: mount, link, direction, first ranges

# 2026 年 9 月 10–11 日——RPLIDAR C1 调试：安装、连接、方向与第一次测距

---

## English

### What was done

A SLAMTEC RPLIDAR C1 — a 360° scanning lidar, serial (UART) version with its USB
adapter board — was mounted on the rover and brought up with motor power off.
The session ran in two parts: the evening of September 10 into the early hours of
September 11 (mounting, USB link, SDK build, first scan), and the evening of
September 11 (angle convention and ranging). No repository code was written; all
data came from the official SDK demo `ultra_simple` and shell one-liners.

Reference facts and the ordered plan that follows from this session live in
[`docs/rplidar-c1.md`](../rplidar-c1.md).

### The purchase, recorded honestly

The roadmap deferred any sweep decision until the fixed-beam obstacle stop worked
on the ground. The C1 was bought before that condition was met. As on August 18,
this is recorded rather than quietly reconciled. The reasons for choosing the C1
were not written down in this session.

### Result 1 — The mount clears the rover

The C1 sits on a black plate raised on brass standoffs at the front end of the
upper deck, screwed down, with its cable leaving toward the chassis. During the
session, a check at scan-window height found the Pi case, the power bank, and the
dupont wiring all below the scan plane; the side and front photographs taken on
September 11 show the same. Later, a capture with nothing placed near
the rover showed no persistent returns between 100 and 400 mm, which is consistent
with no self-occlusion in that band. Returns closer than 100 mm were not examined.

Not checked: whether the overhanging plate is rigid and level.
Photographs: [`photos/2026-09-11-rplidar-c1-mount/`](../../photos/2026-09-11-rplidar-c1-mount/).

### Result 2 — Link, permissions, and health

- Unplug/replug comparison of `lsusb` isolated one new device: `10c4:ea60 Silicon
  Labs CP210x UART Bridge`. `/dev/serial/by-id/` names it as a CP2102N and links
  it to `/dev/ttyUSB0`.
- `/dev/ttyUSB0` is `root:dialout`, and user `andy` is in `dialout`: no `sudo`.
- `Slamtec/rplidar_sdk` was cloned to `~/rplidar_sdk` (outside this repository)
  and built with `make -j4` on the Pi 5. The compiler printed warnings from the SDK
  sources (`-Wunused-function`, `-Wstringop-truncation`) and no errors.
- `ultra_simple --channel --serial /dev/ttyUSB0 460800` reported SDK 2.1.0,
  firmware 1.02, hardware revision 18, and **health status 0**.
- Angles advanced about 0.7° per sample, and the `S` start-of-revolution marker
  appeared where 359° wrapped to 0°. Two separate runs read 660 and 661–662 mm at
  the start of a revolution facing the same scene.

### Result 3 — 0° points at the chassis front, and angles increase clockwise

**Method.** Record only points between 100 and 400 mm, bin them into 10° sectors,
and compare a capture with a book placed near the rover against one without it.

**Book 20 cm in front** (a 3-minute capture, 917,992 lines). A fully occupied 10°
sector holds about 10/360 ≈ 2.78% of all lines:

| Sector | Count | Share of a full sector |
|---:|---:|---:|
| 330° | 17,851 | ≈ 70% |
| 340° | 25,502 | ≈ 100% |
| 350° | 23,687 | ≈ 93% |
| 0° | 25,382 | ≈ 100% |
| 10° | 25,426 | ≈ 100% |
| 20° | 25,475 | ≈ 100% |
| 30° | 4,496 | ≈ 18% |

The returns span roughly 333° to 32°, centred near 0°.

**Control: book removed, nothing else changed** (5 s capture): only 0° (86) and
220–230° (109, 20) remained. The entire 330°–30° block disappeared. Because only the
book changed, the block was the book. **0° points toward the chassis front** — the
end where the C1 plate overhangs, which is the same end as the STP-23L mount
documented as forward-facing on August 22.

**Book on the left** (seen from the Pi end looking toward the C1; 5 s capture):
230° (252), 240° (309), 250° (312), 260° (307), 270° (84). The book appears near 270°,
not 90°, so **angles increase clockwise viewed from above**. The centre near 250°
means left and slightly rearward, which matches the photograph of where the book stood.

### Result 4 — Ranging agrees within about ±15 mm at two distances

| Tape | Sector | Populated 10 mm bins (count) | Error |
|---:|---|---|---:|
| 325 mm | 340°–20° | 330 (507), 340 (210), 350 (136), 360 (33); also 890–920 | +5 to +14 mm |
| 665 mm | 355°–5° | 650 (97), 660 (182), 670 (6) | −15 to +4 mm |

Tape distance was cylinder radius plus the gap from the cylinder wall to the book
face. In the 325 mm capture, the 890–920 mm returns came through the wide
40° sector past the book's edges, from something about 90 cm away; they are not
book points. The concentration in the nearest bin, thinning with distance, is what
a flat perpendicular target produces.

A capture with the book on the left gave a nearest bin of 310 mm against a tape
reading of about 31 cm, but the book had been blown over before the tape
measurement, so that pair is **excluded** as a reference.

Two distances and 10 mm bins cannot separate a fixed offset from a scale error.
What they do show is no sign of error growing with distance.

### A comparison downgraded, and a conclusion withdrawn, within the session

**The first baseline was not a control.** It was taken about half an hour before the
book capture and had returns at 270–290° and 320° that the book capture lacked. A
book can only add returns, never remove them, so the scene had changed in ways that
were not recorded. That comparison was downgraded to "probable" and replaced by the
back-to-back control described above.

**Two agreeing captures were read as a fixed object.** The 220–230° returns were
present in both the book capture and the control, and were described as a fixed
object near the rover. In the very next capture (book on the left), 220° was empty and
the 0° residue was gone. Returns that appear in some captures and not others are not
a fixed object. **The fixed-object reading is withdrawn;** those returns remain
unexplained. Both mistakes are written up in
[`notes/debugging/c1-baseline-drifted-between-captures.md`](../../notes/debugging/c1-baseline-drifted-between-captures.md).

### Method notes

- The VS Code terminal keeps only recent output. At ~5000 lines per second the
  device header scrolled away within a second; redirecting to a file recovered it.
- `timeout -s INT 5` ends a capture with the same signal as Ctrl+C, so the demo
  stops the motor and exits cleanly. It also prevents runaway recordings; one
  capture meant to last seconds ran for about three minutes.
- The first line of each revolution starts with `S`, shifting awk fields by one,
  so the one-liners silently drop that line. Negligible for sector counts; a real
  parser must handle it.
- Captures of different lengths are compared by share of lines, not raw counts.

### What is still open

- Rigidity and level of the raised plate; the loose screw on the lower deck;
  cable retention.
- C1 offsets to the chassis front and centreline; scan-plane height above the floor.
- Whether 0° matches the direction the rover actually drives forward.
- A proper ranging check: more distances, repeats, medians.
- Power margin on the Pi USB port while the power bank supplies the Pi.
- A reader that does not depend on the SDK, and the role of the C1 (and the STP-23L)
  in the Phase 1 obstacle stop.

The ordered version of this list, with done-conditions, is §6 of
[`docs/rplidar-c1.md`](../rplidar-c1.md).

---

## 中文

### 做了什么

把一台思岚 RPLIDAR C1（360° 扫描激光雷达，串口版，附 USB 转接板）装到车上，并在电机断电的
状态下完成了调试。分两段进行：9 月 10 日晚上到 11 日凌晨（安装、USB 连接、编译 SDK、第一次扫描），
以及 9 月 11 日晚上（角度约定与测距）。本次没有写仓库代码，所有数据都来自官方 SDK 自带的
`ultra_simple` 和几行 shell 命令。

确认过的事实和由本次得出的有序计划见 [`docs/rplidar-c1.md`](../rplidar-c1.md)。

### 关于这次购买，如实记录

路线图原本把"是否扫描"的决定推迟到固定单束的障碍停车在地面上跑通之后。C1 是在这个条件满足之前
买的。和 8 月 18 日一样，这里如实记下，而不是悄悄抹平。选择 C1 的理由本次没有记录。

### 结论 1——安装位置不会被车身挡住

C1 装在上层平台车头一端、由铜柱垫高的黑色板上，用螺丝固定，线朝车身方向引出。调试时在与扫描窗口同高的位置
检查过，Pi 外壳、充电宝和杜邦线都在扫描面以下；9 月 11 日拍摄的侧面和正面照片也显示同样的情况。之后一次附近不放任何东西的采集中，100–400 mm
范围内没有固定回波，这与该范围内没有自遮挡一致。100 mm 以内没有检查。

未检查：伸出去的垫高板是否稳固、是否水平。
照片见 [`photos/2026-09-11-rplidar-c1-mount/`](../../photos/2026-09-11-rplidar-c1-mount/)。

### 结论 2——连接、权限与健康状态

- 拔插前后对比 `lsusb`，多出一行：`10c4:ea60 Silicon Labs CP210x UART Bridge`。
  `/dev/serial/by-id/` 显示它是 CP2102N，并链接到 `/dev/ttyUSB0`。
- `/dev/ttyUSB0` 属于 `root:dialout`，用户 `andy` 在 `dialout` 组里，无需 `sudo`。
- 把 `Slamtec/rplidar_sdk` 克隆到 `~/rplidar_sdk`（仓库之外），在 Pi 5 上用 `make -j4` 编译。
  编译器输出了来自 SDK 源码的警告（`-Wunused-function`、`-Wstringop-truncation`），没有错误。
- `ultra_simple --channel --serial /dev/ttyUSB0 460800` 报告 SDK 2.1.0、固件 1.02、硬件版本 18，
  **健康状态 0**。
- 角度每个点前进约 0.7°，每圈开始的 `S` 标记出现在 359° 跳回 0° 的位置。两次独立运行时，
  面对同一场景的圈首读数分别为 660 与 661–662 mm。

### 结论 3——0° 朝车头，角度顺时针增加

**方法。** 只保留 100–400 mm 的点，按 10° 分扇区计数，对比车旁放书与不放书的两次采集。

**书在正前方 20 cm**（3 分钟采集，917,992 行）。一个被完全占满的 10° 扇区约占总行数的 10/360 ≈ 2.78%：

| 扇区 | 点数 | 占满程度 |
|---:|---:|---:|
| 330° | 17,851 | 约 70% |
| 340° | 25,502 | 约 100% |
| 350° | 23,687 | 约 93% |
| 0° | 25,382 | 约 100% |
| 10° | 25,426 | 约 100% |
| 20° | 25,475 | 约 100% |
| 30° | 4,496 | 约 18% |

回波大约覆盖 333° 到 32°，中心在 0° 附近。

**对照：只拿走书，其他不动**（5 秒采集）：只剩 0°（86）和 220–230°（109、20）。330°–30° 这一整段
全部消失。因为只有书变了，这一段就是书。**0° 朝车头**——也就是 C1 垫高板伸出去的那一端，与
8 月 22 日记录为朝前安装 STP-23L 的是同一端。

**书在左侧**（从 Pi 那端面朝 C1 看；5 秒采集）：230°（252）、240°（309）、250°（312）、260°（307）、
270°（84）。书出现在 270° 一侧而不是 90°，所以**从上往下看角度顺时针增加**。中心约 250°，即左侧略偏后，
与照片中书的实际位置一致。

### 结论 4——两个距离上测距误差约 ±15 mm 以内

| 卷尺 | 扇区 | 有数据的 10 mm 分组（点数） | 误差 |
|---:|---|---|---:|
| 325 mm | 340°–20° | 330（507）、340（210）、350（136）、360（33）；另有 890–920 | +5 至 +14 mm |
| 665 mm | 355°–5° | 650（97）、660（182）、670（6） | −15 至 +4 mm |

卷尺距离 = 圆柱半径 + 圆柱外壁到书面的距离。325 mm 那次，40° 宽的扇区超出了书的两侧边缘，
890–920 mm 的点是从书边穿过去、打到约 90 cm 外某个东西上的，不是书上的点。点数集中在最近一组、
越远越少，这是垂直平面目标应有的样子。

书在左侧那次，最近分组为 310 mm，卷尺约 31 cm，但量卷尺之前书已被风吹倒，所以这一组**不作为参考**。

两个距离加 10 mm 分组，无法区分固定偏差与比例误差。能看出的是：没有迹象表明误差随距离变大。

### 本次调试中被降级的对比，和被撤回的结论

**第一次"原样"不是对照组。** 它比放书那次早了大约半小时，而且在 270–290° 和 320° 有回波，放书那次却没有。
放一本书只会增加回波，不会让回波消失，说明两次之间场景发生了没有被记录的变化。这次对比被降级为"很可能"，
改用上面紧挨着的对照采集。

**连续两次出现，就被当成了固定物体。** 220–230° 的回波在放书那次和对照那次都出现，于是被描述为车旁有一个
固定物体。结果紧接着的下一次采集（书放左侧）里，220° 是空的，0° 的残留点也没了。时有时无的回波不是固定物体。
**"固定物体"的判断撤回；**这些回波的来源仍未查明。两个错误都记在
[`notes/debugging/c1-baseline-drifted-between-captures.md`](../../notes/debugging/c1-baseline-drifted-between-captures.md)。

### 方法上的记录

- VS Code 终端只保留最近的输出。每秒约 5000 行，设备信息一秒内就被挤出屏幕；改为重定向到文件后才拿到。
- `timeout -s INT 5` 用和 Ctrl+C 相同的信号结束采集，演示程序会先停转再正常退出。它也能防止录多：
  有一次本打算录几秒，结果录了约三分钟。
- 每圈第一行以 `S` 开头，awk 字段错位一格，上面的命令会悄悄丢掉这一行。对扇区计数影响可忽略，
  正式解析程序必须处理。
- 时长不同的采集，用占总行数的比例比较，不用原始点数。

### 仍然挂着的事

- 垫高板的刚度与水平；下层那颗散落的螺丝；线缆固定。
- C1 到车头、到车身中线的偏移；扫描面离地高度。
- 0° 是否就是小车实际前进的方向。
- 正式测距检查：更多距离、重复测量、用中位数。
- 充电宝给 Pi 供电时，Pi USB 口的供电余量。
- 不依赖 SDK 的读取程序，以及 C1（和 STP-23L）在第 1 阶段障碍停车中的角色。

这份清单带完成条件的有序版本，见 [`docs/rplidar-c1.md`](../rplidar-c1.md) 第 6 节。

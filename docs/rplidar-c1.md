# RPLIDAR C1 — Reference and Bring-up Plan / RPLIDAR C1——参考资料与调试计划

**Status / 状态**: written 2026-09-11, after the first bring-up session. This document
holds what is established about the C1 on this rover and the ordered plan for what
comes next. The session record is the
[devlog](devlog/2026-09-10-11-rplidar-c1-bringup.md).

本文写于 2026-09-11 第一次调试之后，记录这台车上的 C1 已经确认的事实，以及接下来按顺序
要做的事。本次过程记录见[开发日志](devlog/2026-09-10-11-rplidar-c1-bringup.md)。

> [!IMPORTANT]
> **Next session starts at [§6 Step 1](#step-1).** Every step is small, has a
> done-condition, and should be finished and recorded before the next one starts.
>
> **下次从 [§6 第 1 步](#step-1) 开始。** 每一步都很小、有明确的完成条件，做完并记录
> 之后再进入下一步。

| Item / 项目 | Status / 状态 |
|---|---|
| Mounted on raised plate at chassis front / 装在车头垫高板上 | ✅ Installed; rigidity and level **not yet checked** / 已安装，刚度与水平**未检查** |
| Scan plane clears the upper deck / 扫描面高于上层部件 | ✅ Side/front photos + no persistent returns at 100–400 mm / 侧面与正面照片 + 100–400 mm 无固定回波 |
| USB link, permissions, health / USB、权限、健康状态 | ✅ Verified / 已验证 |
| Official SDK built on the Pi / 官方 SDK 在 Pi 上编译 | ✅ Built, `ultra_simple` runs / 已编译并运行 |
| Angle convention / 角度约定 | ✅ Measured: 0° = chassis front, clockwise / 已测：0° 朝车头，顺时针 |
| 0° versus the driven forward direction / 0° 与实际前进方向 | ⏳ Not checked / 未确认 |
| Ranging / 测距 | ⚠️ Spot-checked at two distances, within ≈ ±15 mm / 两个距离抽查，约 ±15 mm 内 |
| Power margin on the Pi USB port / Pi USB 口供电余量 | ⏳ Not measured / 未测量 |
| Own reader (no SDK) / 自己写的读取程序 | ⏳ Not started / 未开始 |
| Role in the obstacle stop / 在障碍停车中的角色 | ❓ Undecided / 未决定 |

---

## 1. Identity and link / 设备身份与连接

All values below were read on the rover on 2026-09-10/11 unless marked as a
vendor figure. / 除标注为厂商数据的项目外，以下数值均于 2026-09-10/11 在实车上读出。

| Property / 属性 | Value / 数值 |
|---|---|
| Model / 型号 | SLAMTEC RPLIDAR C1, serial (UART) version, with USB adapter board / 串口版，附 USB 转接板 |
| Serial number / 序列号 | `A20AE18DC2E699D6C89792F458A9416E` |
| Firmware / 固件 | 1.02 |
| Hardware revision / 硬件版本 | 18 |
| Health status / 健康状态 | 0 (OK) |
| USB bridge / USB 转串口芯片 | Silicon Labs CP2102N, USB ID `10c4:ea60` |
| Device node / 设备节点 | `/dev/ttyUSB0` (dynamic / 动态分配) |
| Stable path / 稳定路径 | `/dev/serial/by-id/usb-Silicon_Labs_CP2102N_USB_to_UART_Bridge_Controller_98392a99457fef11bd11241cedd322a4-if00-port0` |
| Permissions / 权限 | node is `root:dialout`, mode `crw-rw----`; user `andy` is in `dialout`, so no `sudo` needed / 用户在 dialout 组，无需 sudo |
| Serial settings / 串口参数 | 460800 baud, 8N1 |
| SDK / SDK | `Slamtec/rplidar_sdk`, reports version 2.1.0, cloned to `~/rplidar_sdk` (outside this repository) / 放在仓库之外 |

The by-id name contains the **adapter board's** serial number, not the lidar's.
Replacing the adapter changes the by-id name; replacing the lidar does not.

by-id 名字里带的是**转接板**的序列号，不是雷达的。换转接板，by-id 会变；换雷达本体不会变。

> [!WARNING]
> **Do not reuse the STP-23L constants.** `tests/rover_lidar.py` targets the
> CH9102F adapter (QinHeng `1A86:55D4`, `/dev/ttyACM0`, 230400 baud) and a 195-byte
> frame format. None of that applies to the C1.
>
> **不要照搬 STP-23L 的常量。** `tests/rover_lidar.py` 针对的是 CH9102F 转接板
> （沁恒 `1A86:55D4`、`/dev/ttyACM0`、230400 波特率）和 195 字节帧格式，这些对 C1 全都不适用。

### Vendor figures (not measured here) / 厂商数据（本仓库未实测）

Range 0.05–12 m; 5 kHz sample rate; scan frequency 8–12 Hz, typically 10 Hz;
angular resolution 0.72° at 10 Hz; 5 V DC supply, about 230 mA typical at 10 Hz;
3.3 V TTL UART; closed-loop motor speed control inside the unit, so there is no
motor-control pin; XH2.54 5-pin connector. A retailer listing gives ±30 mm accuracy;
this has not been checked against the Slamtec datasheet.

量程 0.05–12 m；采样率 5 kHz；扫描频率 8–12 Hz，典型 10 Hz；10 Hz 时角分辨率 0.72°；5 V 供电，
10 Hz 时典型电流约 230 mA；3.3 V TTL 串口；电机转速由内部闭环控制，没有电机控制脚；XH2.54 5 针
接口。某零售页面标称精度 ±30 mm，尚未与思岚官方手册核对。

---

## 2. Geometry / 几何约定

### Angle convention (measured) / 角度约定（实测）

Viewed from above, with "front" meaning the end of the chassis where the C1 plate
overhangs — the same end as the STP-23L mount documented as forward-facing on
2026-08-22:

从上往下看，"车头"指 C1 垫高板伸出去的那一端，也就是 2026-08-22 记录为朝前安装 STP-23L 的
同一端：

```text
                 0°  (front / 车头)
                      ↑
   270° (left / 左) ←  C1  → 90° (right / 右)
                      ↓
               180°  (rear, Pi end / 车尾，Pi 那端)
```

- **0° points toward the chassis front.** A book 20 cm ahead produced returns
  from ≈333° to ≈32°, centred near 0°; removing only the book removed them.
- **Angles increase clockwise.** A book on the left produced returns at 230–270°,
  centred near 250° (left and slightly rearward, matching its photographed position).
- Many robotics conventions (including ROS `LaserScan`) use counter-clockwise-positive
  angles. Any conversion is deferred until there is code that needs it.

- **0° 朝车头。** 书放在正前方 20 cm 时，回波落在约 333° 到约 32°，中心在 0° 附近；只拿走书，这些回波就消失。
- **角度顺时针增加。** 书放在左侧时，回波落在 230–270°，中心约 250°（左侧略偏后，与照片中的位置一致）。
- 很多机器人软件（包括 ROS 的 `LaserScan`）习惯逆时针为正。等真正有代码需要时再做转换。

> [!NOTE]
> "Front" here is a chassis end, not yet a verified driving direction. That check
> is [§6 Step 3](#step-3).
>
> 这里的"车头"只是底盘的一端，还没有和实际前进方向核对，见 [§6 第 3 步](#step-3)。

### Not yet measured / 尚未测量

- Horizontal offset from the C1 rotation centre to the front edge of the chassis,
  and to the chassis centreline. / C1 旋转中心到车头边缘、到车身中线的水平偏移。
- Scan-plane height above the floor. The plane sits above the upper deck, so
  anything lower than it — floor cables, feet, low boxes — will not appear. /
  扫描面离地高度。扫描面高于上层平台，比它低的东西（地上的线、脚、矮箱子）都不会出现。
- Whether the raised plate is level and rigid. / 垫高板是否水平、是否稳固。

---

## 3. Ranging spot checks / 测距抽查

Perpendicular book target in front of the rover. Readings are the nearest
populated 10 mm bin in a narrow sector around 0°. Tape distance = cylinder radius
+ gap from cylinder wall to book face.

正前方垂直放书。读数取 0° 附近窄扇区里最近的有数据的 10 mm 分组。卷尺距离 = 圆柱半径 +
圆柱外壁到书面的距离。

| Tape / 卷尺 | Sector / 扇区 | Populated bins (count) / 有数据的分组（点数） | Error / 误差 |
|---:|---|---|---:|
| 325 mm | 340°–20° | 330 (507), 340 (210), 350 (136), 360 (33) | +5 to +14 mm |
| 665 mm | 355°–5° | 650 (97), 660 (182), 670 (6) | −15 to +4 mm |

A third capture with the book on the left (nearest bin 310 mm) is excluded as a
reference: the book was blown over before the tape measurement was taken.

第三次（书在左侧，最近分组 310 mm）不作为参考：量卷尺之前书已经被风吹倒。

**What this supports:** agreement within roughly ±15 mm at two distances, and no
sign that error grows with distance. **What it does not support:** separating a
fixed offset from a scale error — two points, 10 mm bins, and a tape method with a
few millimetres of uncertainty cannot do that. See [§6 Step 4](#step-4).

**能支持的结论：** 两个距离上误差都在约 ±15 mm 内，没有看到误差随距离变大。
**不能支持的结论：** 区分固定偏差和比例误差——只有两个点、10 mm 分组、卷尺本身也有几毫米
误差，做不到。见 [§6 第 4 步](#step-4)。

---

## 4. How to reproduce / 如何复现

Run on the Pi, in the VS Code **Remote-SSH** terminal (bottom-left shows
`SSH: raspberrypi.local`; open with **View → Terminal** or **Ctrl + `**).
Motor power can stay off — nothing here touches GPIO.

在 VS Code **Remote-SSH** 窗口的终端里运行（左下角显示 `SSH: raspberrypi.local`；用
**View → Terminal** 或 **Ctrl + `** 打开）。电机电源可以保持关闭，这里不碰 GPIO。

```bash
# 1. Is the adapter on the bus? (compare before/after plugging in)
lsusb                              # expect: 10c4:ea60 Silicon Labs CP210x UART Bridge
ls -l /dev/serial/by-id/           # expect: ...CP2102N... -> ../../ttyUSB0
ls -l /dev/ttyUSB0 && groups       # node group must appear in your groups

# 2. Build the SDK once, outside the repository
cd ~
git clone https://github.com/Slamtec/rplidar_sdk.git
cd rplidar_sdk && make -j4         # warnings are expected; check for "error"
ls output/Linux/Release            # expect: ultra_simple, simple_grabber, ...

# 3. Capture 5 seconds to a file (timeout sends Ctrl+C, so the motor stops cleanly)
cd ~/rplidar_sdk
timeout -s INT 5 ./output/Linux/Release/ultra_simple --channel --serial /dev/ttyUSB0 460800 > ~/c1_capture.txt
head -n 7 ~/c1_capture.txt         # S/N, firmware, hardware rev, health
wc -l ~/c1_capture.txt

# 4. Which 10-degree sectors have returns between 100 and 400 mm?
awk '$4+0 > 100 && $4+0 < 400 { print int($2/10)*10 }' ~/c1_capture.txt | sort -n | uniq -c
```

Notes from the first session / 第一次调试的注意事项：

- Do not let the output scroll in the VS Code terminal: it keeps only the most
  recent lines, and at ~5000 lines per second the header is gone within a second.
  Always redirect to a file. / 不要让输出在 VS Code 终端里刷屏：终端只保留最近的若干行，
  每秒约 5000 行，开头的信息一秒内就被挤掉。一律重定向到文件。
- The first line of every revolution starts with `S`, which shifts the awk fields
  by one, so that line is silently dropped by the commands above. Harmless for
  sector counts; a real parser must handle it. / 每圈第一行以 `S` 开头，awk 字段会整体错一格，
  上面的命令会悄悄漏掉这一行。统计扇区时无害，但正式解析程序必须处理。
- Change **one** thing between a control capture and a test capture, and take them
  back to back. See
  [`notes/debugging/c1-baseline-drifted-between-captures.md`](../notes/debugging/c1-baseline-drifted-between-captures.md). /
  对照组和实验组之间只改变**一样**东西，而且紧挨着录。
- Counts from captures of different lengths are not comparable. Normalise: a
  fully occupied 10° sector holds about 10/360 ≈ 2.8% of all lines. /
  时长不同的采集不能直接比点数。归一化：一个被完全占满的 10° 扇区约占总行数的 10/360 ≈ 2.8%。

---

<a id="open-decisions"></a>

## 5. Open decisions / 待决定的事

These are recorded, not decided. / 以下只做记录，尚未决定。

1. **What happens to the STP-23L.** During this session its CH9102F adapter stayed
   on the upper deck but was not connected by USB (it did not appear in `lsusb`).
   Keep it as a narrow forward check, or retire it? /
   **STP-23L 怎么处理。** 本次调试时它的 CH9102F 转接板还在上层，但没有插 USB（`lsusb` 里没有）。
   保留作为正前方的窄束检查，还是退役？
2. **Which sensor feeds the Phase 1 obstacle stop.** The C1 covers a full plane
   instead of a 2 mm needle, but its own characterization (offsets, sector choice,
   stale-data behavior) has not been done. /
   **第 1 阶段障碍停车用哪个传感器。** C1 覆盖的是一整个平面而不是 2 mm 的针，但它自己的标定
   （偏移、扇区选择、数据中断时的行为）还没做。
3. **The servo-sweep item** in the roadmap and BOM predates the C1. Whether it is
   dropped has not been decided. / 路线图和物料清单里的舵机扫描项早于 C1，是否取消还没决定。
4. **Language for the own reader.** Python first (pyserial is already a dependency),
   then C++ as a deliberate exercise — or C++ from the start. /
   **自己写读取程序用什么语言。** 先 Python（pyserial 已在依赖里）再用 C++ 重写练手，还是一开始就用 C++。

---

## 6. Plan / 计划

Each step: what to do, where, and when it counts as done. Record the result in the
devlog or this document before moving on.

每一步写清楚：做什么、在哪做、做到什么程度算完成。记录结果后再进入下一步。

<a id="step-1"></a>

### Step 1 — Mechanical checks (no power) / 第 1 步——机械检查（不通电）

- Press the outer edge of the raised plate: does it flex or wobble? / 按一下垫高板最外侧：会不会弯、会不会晃？
- Put a phone level app on top of the C1: how far off level? / 手机水平仪放在 C1 顶面：偏多少度？
- Confirm whether the clear protective cap on top of the C1 has been removed
  (the 2026-09-11 top-view photo shows the top without it). / 确认 C1 顶上的透明保护盖是否已取下（2026-09-11 的俯视照片里已经看不到它）。
- Remove the loose screw seen on the lower deck near the driver terminals. / 拿走下层驱动板接线端子附近那颗散落的螺丝。
- Secure the C1 cable and its adapter board clear of the wheels. / 把 C1 的线和转接板固定好，远离车轮。

**Done when:** the plate is rigid (add an outer standoff if not), level is recorded
in degrees, and nothing loose remains. / **完成条件：** 垫高板稳固（不稳就在外侧加铜柱），
水平偏差记下度数，没有松散物。

<a id="step-2"></a>

### Step 2 — Measure the geometry / 第 2 步——测量几何尺寸

With a tape, from the C1 rotation centre: distance to the chassis front edge,
distance to the chassis centreline, and scan-window height above the floor.

用卷尺，从 C1 旋转中心量：到车头边缘的距离、到车身中线的距离、扫描窗口离地高度。

**Done when:** three numbers in millimetres are written into `docs/hardware.md`. /
**完成条件：** 三个毫米数写进 `docs/hardware.md`。

<a id="step-3"></a>

### Step 3 — Confirm that 0° is the driven forward direction / 第 3 步——确认 0° 就是实际前进方向

Wheels lifted, motor power on, run `python3 tests/test_all_motors.py` from the
repository root and watch which way the wheels turn during the forward segment.

四轮架空、接通电机电源，在仓库根目录运行 `python3 tests/test_all_motors.py`，看前进那一段轮子往哪边转。

**Done when:** it is recorded whether "rover forward" moves toward the C1 end. /
**完成条件：** 记录"小车前进"是不是朝 C1 那一端。

<a id="step-4"></a>

### Step 4 — A proper ranging check / 第 4 步——正式测距检查

Same book-in-front method, but: at least three distances (for example 300, 500 and
1000 mm — use the floor if the desk is too short), three captures each, and report
the **median** of points within ±3° of 0° instead of 10 mm bins.

还是正前方放书，但：至少三个距离（例如 300、500、1000 mm，桌子不够长就放地上），每个距离录三次，
报告 0° ±3° 内所有点的**中位数**，不再用 10 mm 分组。

**Done when:** a table of tape vs median exists, and it is stated whether the error
looks like a fixed offset, a scale error, or neither. / **完成条件：** 有一张卷尺与中位数的
对照表，并写明误差更像固定偏差、比例误差，还是两者都不像。

<a id="step-5"></a>

### Step 5 — Power margin / 第 5 步——供电余量

The Pi runs from a USB power bank, and the C1 draws from a Pi USB port. Start a
2–3 minute capture, and in a **second** terminal (click **+** in the terminal panel)
run `vcgencmd get_throttled` a few times.

Pi 由充电宝供电，C1 又从 Pi 的 USB 口取电。开始一次 2–3 分钟的采集，同时在**第二个**终端（终端面板里点 **+**）
运行几次 `vcgencmd get_throttled`。

**Done when:** the value is recorded; `throttled=0x0` means no under-voltage was
flagged. / **完成条件：** 记下输出值；`throttled=0x0` 表示没有欠压标记。

<a id="step-6"></a>

### Step 6 — Find the port by identity / 第 6 步——按设备身份找端口

Write a short Python check that finds the C1 adapter by USB VID/PID (`10c4:ea60`)
instead of assuming `/dev/ttyUSB0` — the same idea as the STP-23L port discovery,
and the same problem as the DualSense `eventX` path.

写一个很短的 Python 检查，按 USB VID/PID（`10c4:ea60`）找到 C1 转接板，而不是假设 `/dev/ttyUSB0`——
和 STP-23L 的端口发现是同一个思路，也和 DualSense 的 `eventX` 是同一类问题。

**Done when:** it prints the right device after unplugging and replugging into a
different USB port. / **完成条件：** 换一个 USB 口拔插后，依然打印出正确的设备。

<a id="step-7"></a>

### Step 7 — First own reader / 第 7 步——第一个自己写的读取程序

Using the Slamtec serial protocol document (not the SDK source), request a standard
scan, parse the response descriptor and the per-sample records, and print one
revolution. Compare against `ultra_simple` on the same, unchanged scene.

参照思岚的串口协议文档（不看 SDK 源码），发送标准扫描请求，解析应答头和每个采样点，打印一圈数据。
在同一个不变的场景下与 `ultra_simple` 对比。

**Done when:** both tools agree on the book test from Step 4, and the script lives in
`tests/` with the repository's teaching-comment style. / **完成条件：** 两个工具在第 4 步的
书本测试上结果一致，脚本放进 `tests/`，保持仓库的教学式注释风格。

<a id="step-8"></a>

### Step 8 — Sector minimum, still no motors / 第 8 步——扇区最小距离，仍不接电机

From each revolution, report the minimum valid distance in a front sector, and
detect when revolutions stop arriving (a stale-data timeout). This is the input an
obstacle stop would use — but no motor is commanded yet.

每一圈报告前方扇区里的最小有效距离，并能发现数据停止到来（超时判断）。这就是障碍停车以后要用的输入，
但此时还不控制电机。

**Done when:** unplugging the USB cable mid-run is detected and reported within a
stated timeout. / **完成条件：** 运行中拔掉 USB 线，程序能在规定的超时时间内发现并报告。

### After Step 8 / 第 8 步之后

Return to the Phase 1 obstacle-stop items in [`roadmap.md`](roadmap.md) — braking
distance at 30% PWM first — with decision 2 in §5 made. Rewriting the Step 7 reader
in C++ can run in parallel as a learning exercise.

回到 [`roadmap.md`](roadmap.md) 第 1 阶段的障碍停车条目——先测 30% PWM 下的制动距离——并在此之前
做出 §5 的第 2 项决定。用 C++ 重写第 7 步的读取程序可以作为练习并行进行。

### Housekeeping / 杂项

- `~/c1_object.txt` on the Pi is ~918,000 lines (a 3-minute capture). Its summary is
  in the devlog; delete it once no longer needed. / Pi 上的 `~/c1_object.txt` 约 91.8 万行
  （3 分钟采集），摘要已写进 devlog，不再需要时删除。
- Raw captures that are worth keeping go under `data/raw/` (gitignored). /
  值得保留的原始采集放进 `data/raw/`（不入库）。

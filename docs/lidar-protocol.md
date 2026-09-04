# STP-23L Serial Protocol / STP-23L 串口协议

Reverse-engineered from captured data on **August 21, 2026**. The public
LDROBOT datasheet documents the electrical interface but **not** the frame
format; everything below was derived from bytes actually produced by this unit.

本文档由 **2026 年 8 月 21 日**实际抓包反推得出。LDROBOT 公开数据手册只提供
电气接口，**没有**帧格式；以下全部内容来自这台模组实际输出的字节。

> **Status / 状态**: frame layout and the distance field are confirmed against
> a tape measure. The checksum algorithm and the failure-mode behaviour of
> `confidence` and `intg` are **not yet confirmed**.
>
> 帧布局和距离字段已用卷尺验证。校验算法、以及 `confidence` 和 `intg` 在
> 失效条件下的行为**尚未确认**。

---

## 1. Link layer / 链路层

| Item / 项目 | Value / 值 |
| --- | --- |
| Baud rate / 波特率 | 230400 |
| Frame format / 帧格式 | 8 data bits, 1 stop bit, no parity, no flow control |
| Direction / 方向 | Module → host only. The module's RX is factory-use and accepts no commands. |
| Supply / 供电 | 4.5–5.5 V, typically 5 V. 33 mA running, 95 mA starting. |
| Logic level / 逻辑电平 | TX is 3.3 V typical, 3.5 V maximum — safe for Raspberry Pi GPIO |
| Range / 量程 | 0.03 – 7.5 m |
| Sampling rate / 采样率 | 120 Hz |

The module transmits continuously from power-on. No initialisation is required.

模组上电后持续发送，不需要任何初始化。

### Verified connection / 已验证的连接方式

Via the bundled USB-serial adapter:

| Item / 项目 | Value / 值 |
| --- | --- |
| USB ID | `1a86:55d4` QinHeng Electronics USB Single Serial |
| Kernel driver / 内核驱动 | `cdc_acm` (in-tree; no vendor driver required) |
| Device node / 设备节点 | `/dev/ttyACM0` |
| Permissions / 权限 | `crw-rw----  root dialout` — the user must be in `dialout` |

**Note / 注意**: the node is `ttyACM0`, not `ttyUSB0`. The adapter declares
itself as a standard CDC device, so no CH34x driver is needed.

### Not yet used: direct GPIO UART / 尚未使用：直连 GPIO 串口

Also possible and likely to be the final on-vehicle wiring, since it removes
the adapter and USB cable from the chassis. Only three wires are needed because
the module's RX is unused:

| Module / 模组 | Raspberry Pi |
| --- | --- |
| P5V | 5 V (physical pin 2 or 4) |
| GND | GND (physical pin 6) |
| TX | GPIO15 / RXD (physical pin 10) |
| RX | not connected / 悬空 |

Before wiring this way, **verify the JST pin order with a multimeter**. The
datasheet numbers the connector's physical positions (1 = TX, 2 = RX, 3 = GND,
4 = P5V); it does not promise which colour goes where, and the two ends of a
JST cable can be reversed. This route also requires the Linux serial console
to be disabled first.

接线前**必须用万用表确认 JST 线序**。手册标注的是接头的物理位置，不保证颜色
对应关系，而 JST 线两端完全可能是反的。此外这条路还需要先关闭串口控制台。

---

## 2. Frame layout / 帧结构

**Total 195 bytes. All multi-byte fields are little-endian.**

**每帧 195 字节，所有多字节字段均为小端。**

| Offset | Size | Content | Observed value |
| --- | --- | --- | --- |
| 0 | 4 | Sync header / 同步头 | `AA AA AA AA` |
| 4 | 2 | Packet type / 包类型 | `00 02` |
| 6 | 2 | Unknown, constant / 未知，恒定 | `00 00` |
| 8 | 2 | Payload length / 负载长度 | `B8 00` = 184 |
| 10 | 180 | 12 measurement points / 12 个测量点 | 15 bytes each |
| 190 | 4 | Timestamp / 时间戳 | uint32, increments |
| 194 | 1 | Checksum / 校验 | **algorithm unknown** |

The length field is self-consistent: 184 = 180 payload + 4 timestamp, i.e. the
span between the length field and the checksum.

长度字段自洽：184 = 180 负载 + 4 时间戳，正好是长度字段到校验之间的跨度。

### Frame rate / 帧率

Measured at 1945 bytes/s ÷ 195 = **9.97 frames/s**. Twelve points per frame at
ten frames per second is the datasheet's 120 Hz sampling rate.

### ⚠️ The twelve points are consecutive time samples, not directions

### ⚠️ 12 个点是连续的时间采样，不是方向

They are twelve measurements of the same direction spanning 100 ms — this is a
single-point rangefinder, not a scanner. Taking the median of a frame is
therefore a 100 ms temporal filter. Median is preferred over minimum, which
would amplify noise spikes.

这是单点测距，不是扫描仪。对一帧取中位数等于做 100 ms 时间窗滤波。
应优先用中位数而非最小值，后者会放大噪声毛刺。

---

## 3. Point structure / 点结构

**15 bytes per point.** Python `struct` format: `<HHIBIH`

| Offset | Size | Type | Field | 300 mm | 600 mm | 1000 mm |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | uint16 | **distance, mm / 距离，毫米** | 369 | 601 | 997 |
| 2 | 2 | uint16 | noise / 噪声 | 37 | 53 | 96 |
| 4 | 4 | uint32 | peak / 峰值 | 1193392 | 1365556 | 1236821 |
| 8 | 1 | uint8 | confidence / 置信度 | 100 | 100 | 100 |
| 9 | 4 | uint32 | intg / 积分次数 | 17842 | 27926 | **40960** |
| 13 | 2 | uint16 | reftof / 参考值 | 434 | 435 | 439 |

```python
import struct
POINT_FMT = "<HHIBIH"   # 15 bytes, no padding
dist, noise, peak, conf, intg, reftof = struct.unpack(POINT_FMT, point_bytes)
```

### Field notes / 字段说明

**`distance`** — the only field validated against a physical measurement.

**`confidence`** — has read exactly 100 (`0x64`) in every condition tested,
which now includes conditions that were **not** successful measurements. On
2026-09-04 it held 100 through readings wrong by more than 200 mm and through a
capture whose frame medians swung 365–557 mm on a stationary target. `zero_pct`
likewise never left 0.0% across all twelve trials.

> [!CAUTION]
> **Do not build the obstacle stop on `confidence` or on a zero count.** Neither
> has been observed to move, including while the module was reporting a
> confidently wrong distance. The driver layer must key its fail-safe off a
> quantity the sensor demonstrably varies; the only such quantity found so far
> is **inter-frame spread**.

在所有测过的条件下都恒为 100，而这些条件现在**已经包含失败的测量**：2026-09-04
的试验中，它在错了 200 mm 以上的读数中保持 100，在目标静止而帧中位数于 365–557 mm
之间摆动的采集中也保持 100。12 次试验里 `zero_pct` 同样从未离开 0.0%。

> [!CAUTION]
> **不要把障碍停车建立在 `confidence` 或零值计数之上。** 两者从未被观察到变化，
> 包括模组正在自信地报出错误距离的时候。驱动层的失效保护必须建立在传感器确实
> 会变化的量上，目前找到的唯一候选是**帧间抖动**。

**`intg`** — the number of laser pulses accumulated for one measurement.
Returned echo power falls roughly with the square of distance, so weak returns
must be averaged over more pulses to lift the signal out of ambient infrared
noise; N accumulations improve signal-to-noise by roughly √N. Higher `intg`
therefore means "this measurement was harder to make".

At 1000 mm all twelve points read exactly 40960 = `0xA000`. Twelve independent
adaptive measurements landing on the same round number indicates a **ceiling**,
not a coincidence.

> [!IMPORTANT]
> **The hypothesis that saturation predicts unreliability was falsified on
> 2026-09-04.** A black target at 160 mm saturated `intg` at 40960 for 100% of
> points while returning a 2 mm spread and +3 mm accuracy. Saturation means the
> echo was weak, and echo strength depends on reflectivity as much as on
> distance — the bench trend across 300/600/1000 mm only looked like a distance
> law because reflectivity was held constant.
>
> A rule of the form "refuse forward motion when `intg` is maxed" would
> therefore stop the rover for any dark object anywhere ahead. Saturation is
> **necessary but not sufficient** for a bad reading, and cannot gate the
> obstacle stop on its own.
>
> Comparing the two saturating cases puts the black target's 905 nm reflectivity
> near 1/40 of white paper. Since detection range scales as the square root of
> reflectivity, dark obstacles should be detectable to roughly 1.2 m against the
> 7.5 m specification — a prediction, not yet measured.

`intg` 是这次测量累加了多少个激光脉冲。回波功率大致按距离平方衰减，弱回波必须
靠多次累加把信号从环境红外噪声里提出来，累加 N 次信噪比约提升 √N 倍。所以
`intg` 越高代表"这次测量越吃力"。1000 mm 时 12 个点全部精确等于 0xA000，说明
撞到了上限。

> [!IMPORTANT]
> **"顶格即不可信"这个假说已于 2026-09-04 被证伪。** 黑色目标在 160 mm 处
> 100% 的点顶格 40960，读数极差却只有 2 mm、误差 +3 mm。顶格只说明回波弱，
> 而回波强弱由反射率和距离共同决定——台面上 300/600/1000 mm 那条趋势之所以
> 看起来像距离规律，只是因为当时反射率固定不变。
>
> 因此"积分顶格就禁止前进"这样的规则，会让小车在前方出现任何深色物体时寸步
> 难行。顶格对于坏读数是**必要不充分**条件，不能单独作为障碍停车的判据。
>
> 对比两个顶格工况，可推出黑色目标在 905 nm 的反射率约为白纸的 1/40。探测
> 距离按反射率开方缩放，因此深色障碍的可探测距离约为 1.2 m，而非手册的
> 7.5 m——这是预测，尚未实测。

**`reftof`** — an internal reference channel. Part of the laser never leaves
the module and strikes the receiver over a fixed-length path, so this value is
constant by design. Its purpose is self-calibration: electronic delays drift
with temperature, and a shift in the reference indicates the main measurement
needs the same correction.

模组内部有一条固定长度的参考光路，一小部分激光不出射直接打到接收端，
所以这个值天生恒定。它的用途是自校准：电子延迟随温度漂移，参考通道一旦变化，
主测量值需要按同样比例修正。

**⚠️ `reftof` reads ≈ 434, which is a plausible distance in millimetres.**
During the first capture the target happened to be about 43 cm away, and the
field was initially mistaken for the distance. See
[`notes/debugging/lidar-reftof-mistaken-for-distance.md`](../notes/debugging/lidar-reftof-mistaken-for-distance.md).

---

## 4. Accuracy / 精度

Bench measurement, target normal to the optical axis, 110 points per distance:

| Reference | Median reading | Error | Spread across 12 points |
| --- | --- | --- | --- |
| 300 mm | 372 mm | **+72 mm** ⚠️ | 11 mm |
| 600 mm | 602 mm | +2 mm | 7 mm |
| 1000 mm | 996 mm | −4 mm | 4 mm |

The 300 mm point is an outlier. A wrong reference point would bias all three
distances equally, and it does not, so the reference distance itself was
probably measured badly. **Re-measure short range with a proper tape once the
bracket is fitted.**

300 mm 那一项是离群值。若是参考点选错，三个距离应偏移相同的量，但并没有，
所以更可能是那次参考距离量得不准。**装上支架后用卷尺重新标定近距。**

---

## 5. Known unknowns / 已知未知

These must be resolved before the driver layer is written. Answers from the
2026-09-04 session are recorded in
[`devlog/2026-09-04-lidar-characterization.md`](devlog/2026-09-04-lidar-characterization.md).

2026-09-04 那次测试的结论记在上述 devlog 中。

| Question / 问题 | Status / 状态 |
| --- | --- |
| What does a true no-echo return? / 真无回波返回什么？ | ⏳ **Open.** Never produced. Every trial so far had a real target in the beam. / **未解决**，至今没有制造出来 |
| Does `confidence` ever leave 100? / 置信度会不会离开 100？ | ✅ **Answered: no.** 100 in all 7,000+ points across 12 trials, including readings wrong by 200 mm. `zero_pct` likewise never left 0.0%. **Neither field can gate the obstacle stop.** / **已回答：不会。** 12 次试验 7000+ 点全部为 100，包括错了 200 mm 的读数；`zero_pct` 同样恒为 0。**两个字段都不能作为障碍停车的判据。** |
| Does `intg` saturation predict bad data? / 积分顶格能否预警？ | ✅ **Answered: no.** A black target at 160 mm saturated `intg` while reading +3 mm accurate. `intg` tracks echo weakness — reflectivity *and* distance — not validity. / **已回答：不能。** 黑色目标在 160 mm 处顶格，读数却准到 +3 mm。积分反映回波强弱（反射率与距离共同决定），不反映有效性。 |
| Checksum algorithm? / 校验算法？ | ⏳ **Open.** Frames still accepted on the 10-byte header and length alone. `data/raw/` now holds twelve captures to work from. / **未解决**，仍按 10 字节帧头加长度接收；`data/raw/` 已有 12 次采集可供离线分析。 |
| Maximum usable range on dark and oblique surfaces? / 深色与斜面的真实量程？ | ⏳ **Open.** 160 mm works on a black target; the limit was not found. Scaling from the saturation comparison predicts ≈1.2 m against the 7.5 m specification — **a prediction, not a measurement.** / **未解决。** 黑色目标 160 mm 可用，上限未找到；由顶格对比外推约 1.2 m，**这是预测不是实测**。 |

### Added by the 2026-09-04 session / 本次新增的已知量

| Property / 性质 | Value / 数值 |
| --- | --- |
| Short-range accuracy, perpendicular / 垂直近距精度 | −2 mm at 300 mm, +3 mm at 160 mm. The August 21 "+72 mm at 300 mm" was a bad reference measurement, not module non-linearity. / 300 mm 处 −2 mm，160 mm 处 +3 mm。8 月 21 日的 +72 mm 是参考距离量错了，不是模组非线性。 |
| **Beam width / 光束宽度** | **≤ 2 mm at 300 mm; divergence ≤ 0.4°.** Measured by occlusion scan. / **300 mm 处 ≤ 2 mm，发散角 ≤ 0.4°**，由遮挡扫描测得。 |
| **Coverage vs chassis / 相对车宽的覆盖率** | **≈1.4% of the 230 mm chassis width at 500 mm ahead.** The sensor finds walls and closed doors; it does not find chair legs, floor cables, or door edges. / **在前方 500 mm 处约占 230 mm 车宽的 1.4%。** 它能发现墙和关着的门，发现不了椅子腿、地上的电线、门边。 |
| Grazing-incidence instability / 掠射角不稳定 | At ~75° the frame-to-frame median swung 365–557 mm (194 mm spread) while `confidence` stayed 100. **Inter-frame spread is currently the only usable degradation signal.** / 约 75° 时帧中位数在 365–557 mm 之间摆动（抖动 194 mm），而置信度仍为 100。**帧间抖动是目前唯一可用的劣化信号。** |
| `reftof` behaviour / 参考通道表现 | 436–439 across all twelve runs, consistent with the bench 434–440. No drift observed. / 12 次全部落在 436–439，与台面 434–440 一致，未见漂移。 |

> [!WARNING]
> **A tilt-error curve measured in this session was published and then retracted.**
> It came from aim-point uncertainty, not from the sensor. Any future trial on a
> tilted target must locate the beam by occlusion scan first — see
> [`../notes/debugging/tilt-error-was-aim-point-error.md`](../notes/debugging/tilt-error-was-aim-point-error.md).
>
> **本次测出的一条斜面误差曲线已被撤回**，那是瞄准点不确定造成的，不是传感器
> 特性。今后任何倾斜目标的试验，必须先用遮挡扫描定出光束落点。

---

## 6. Fail-safe policy / 失效处理原则

**Decided in advance of the measurements, and not contingent on them.**

Any measurement that is unreadable, stale, or ambiguous is treated as
**obstacle present, forward motion refused**.

The alternative — permitting motion when the sensor cannot be trusted — means a
failed sensor silently removes all protection while the rover behaves exactly
as it does when healthy. Same reasoning as the controller disconnect watchdog
added on August 16.

任何读不到、过期或含义不明的测量，一律按**前方有障碍、禁止前进**处理。

反过来的设计意味着传感器失效后小车静默地失去全部保护，而外在表现与正常时
完全一致。这与 8 月 16 日加入的手柄断线看门狗是同一套推理。

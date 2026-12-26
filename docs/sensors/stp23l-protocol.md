<p align="right"><a href="stp23l-protocol.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › STP-23L Serial Protocol</sub>

# STP-23L Serial Protocol

> 🔓 **In short:** the front sensor came without a description of its data. This page explains every part of its messages, worked out by comparing raw data with a tape measure.
>
> <img src="../assets/message.en.svg" alt="One 195-byte message: a start, twelve measurements of 15 bytes, and an end; each measurement begins with the distance" width="100%">

Reverse-engineered from captured data on **August 21, 2026**. The public
LDROBOT datasheet documents the electrical interface but **not** the frame
format; everything below was derived from bytes actually produced by this unit.

> **Status**: frame layout and the distance field are confirmed against
> a tape measure. The checksum algorithm and the failure-mode behaviour of
> `confidence` and `intg` are **not yet confirmed**.

---

## 1. Link layer

| Item | Value |
| --- | --- |
| Baud rate | 230400 |
| Frame format | 8 data bits, 1 stop bit, no parity, no flow control |
| Direction | Module → host only. The module's RX is factory-use and accepts no commands. |
| Supply | 4.5–5.5 V, typically 5 V. 33 mA running, 95 mA starting. |
| Logic level | TX is 3.3 V typical, 3.5 V maximum — safe for Raspberry Pi GPIO |
| Range | 0.03 – 7.5 m |
| Sampling rate | 120 Hz |

The module transmits continuously from power-on. No initialisation is required.

### Verified connection

Via the bundled USB-serial adapter:

| Item | Value |
| --- | --- |
| USB ID | `1a86:55d4` QinHeng Electronics USB Single Serial |
| Kernel driver | `cdc_acm` (in-tree; no vendor driver required) |
| Device node | `/dev/ttyACM0` |
| Permissions | `crw-rw----  root dialout` — the user must be in `dialout` |

**Note**: the node is `ttyACM0`, not `ttyUSB0`. The adapter declares
itself as a standard CDC device, so no CH34x driver is needed.

### Not yet used: direct GPIO UART

Also possible and likely to be the final on-vehicle wiring, since it removes
the adapter and USB cable from the chassis. Only three wires are needed because
the module's RX is unused:

| Module | Raspberry Pi |
| --- | --- |
| P5V | 5 V (physical pin 2 or 4) |
| GND | GND (physical pin 6) |
| TX | GPIO15 / RXD (physical pin 10) |
| RX | not connected |

Before wiring this way, **verify the JST pin order with a multimeter**. The
datasheet numbers the connector's physical positions (1 = TX, 2 = RX, 3 = GND,
4 = P5V); it does not promise which colour goes where, and the two ends of a
JST cable can be reversed. This route also requires the Linux serial console
to be disabled first.

---

## 2. Frame layout

**Total 195 bytes. All multi-byte fields are little-endian.**

| Offset | Size | Content | Observed value |
| --- | --- | --- | --- |
| 0 | 4 | Sync header | `AA AA AA AA` |
| 4 | 2 | Packet type | `00 02` |
| 6 | 2 | Unknown, constant | `00 00` |
| 8 | 2 | Payload length | `B8 00` = 184 |
| 10 | 180 | 12 measurement points | 15 bytes each |
| 190 | 4 | Timestamp | uint32, increments |
| 194 | 1 | Checksum | **algorithm unknown** |

The length field is self-consistent: 184 = 180 payload + 4 timestamp, i.e. the
span between the length field and the checksum.

### Frame rate

Measured at 1945 bytes/s ÷ 195 = **9.97 frames/s**. Twelve points per frame at
ten frames per second is the datasheet's 120 Hz sampling rate.

### ⚠️ The twelve points are consecutive time samples, not directions

They are twelve measurements of the same direction spanning 100 ms — this is a
single-point rangefinder, not a scanner. Taking the median of a frame is
therefore a 100 ms temporal filter. Median is preferred over minimum, which
would amplify noise spikes.

---

## 3. Point structure

**15 bytes per point.** Python `struct` format: `<HHIBIH`

| Offset | Size | Type | Field | 300 mm | 600 mm | 1000 mm |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | uint16 | **distance, mm** | 369 | 601 | 997 |
| 2 | 2 | uint16 | noise | 37 | 53 | 96 |
| 4 | 4 | uint32 | peak | 1193392 | 1365556 | 1236821 |
| 8 | 1 | uint8 | confidence | 100 | 100 | 100 |
| 9 | 4 | uint32 | intg | 17842 | 27926 | **40960** |
| 13 | 2 | uint16 | reftof | 434 | 435 | 439 |

```python
import struct
POINT_FMT = "<HHIBIH"   # 15 bytes, no padding
dist, noise, peak, conf, intg, reftof = struct.unpack(POINT_FMT, point_bytes)
```

### Field notes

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

**`reftof`** — an internal reference channel. Part of the laser never leaves
the module and strikes the receiver over a fixed-length path, so this value is
constant by design. Its purpose is self-calibration: electronic delays drift
with temperature, and a shift in the reference indicates the main measurement
needs the same correction.

**⚠️ `reftof` reads ≈ 434, which is a plausible distance in millimetres.**
During the first capture the target happened to be about 43 cm away, and the
field was initially mistaken for the distance. See
[`docs/journal/pitfalls/lidar-reftof-mistaken-for-distance.md`](../journal/pitfalls/lidar-reftof-mistaken-for-distance.md).

---

## 4. Accuracy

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

---

## 5. Known unknowns

These must be resolved before the driver layer is written. Answers from the
2026-09-04 session are recorded in
[`docs/journal/2026-09-04-lidar-characterization.md`](../journal/2026-09-04-lidar-characterization.md).

| Question | Status |
| --- | --- |
| What does a true no-echo return? | ⏳ **Open.** Never produced. Every trial so far had a real target in the beam. |
| Does `confidence` ever leave 100? | ✅ **Answered: no.** 100 in all 7,000+ points across 12 trials, including readings wrong by 200 mm. `zero_pct` likewise never left 0.0%. **Neither field can gate the obstacle stop.** |
| Does `intg` saturation predict bad data? | ✅ **Answered: no.** A black target at 160 mm saturated `intg` while reading +3 mm accurate. `intg` tracks echo weakness — reflectivity *and* distance — not validity. |
| Checksum algorithm? | ⏳ **Open.** Frames still accepted on the 10-byte header and length alone. `data/raw/` now holds twelve captures to work from. |
| Maximum usable range on dark and oblique surfaces? | ⏳ **Open.** 160 mm works on a black target; the limit was not found. Scaling from the saturation comparison predicts ≈1.2 m against the 7.5 m specification — **a prediction, not a measurement.** |

### Added by the 2026-09-04 session

| Property | Value |
| --- | --- |
| Short-range accuracy, perpendicular | −2 mm at 300 mm, +3 mm at 160 mm. The August 21 "+72 mm at 300 mm" was a bad reference measurement, not module non-linearity. |
| **Beam width** | **≤ 2 mm at 300 mm; divergence ≤ 0.4°.** Measured by occlusion scan. |
| **Coverage vs chassis** | **≈1.4% of the 230 mm chassis width at 500 mm ahead.** The sensor finds walls and closed doors; it does not find chair legs, floor cables, or door edges. |
| Grazing-incidence instability | At ~75° the frame-to-frame median swung 365–557 mm (194 mm spread) while `confidence` stayed 100. **Inter-frame spread is currently the only usable degradation signal.** |
| `reftof` behaviour | 436–439 across all twelve runs, consistent with the bench 434–440. No drift observed. |

> [!WARNING]
> **A tilt-error curve measured in this session was published and then retracted.**
> It came from aim-point uncertainty, not from the sensor. Any future trial on a
> tilted target must locate the beam by occlusion scan first — see
> [`docs/journal/pitfalls/tilt-error-was-aim-point-error.md`](../journal/pitfalls/tilt-error-was-aim-point-error.md).

---

## 6. Fail-safe policy

**Decided in advance of the measurements, and not contingent on them.**

Any measurement that is unreadable, stale, or ambiguous is treated as
**obstacle present, forward motion refused**.

The alternative — permitting motion when the sensor cannot be trusted — means a
failed sensor silently removes all protection while the rover behaves exactly
as it does when healthy. Same reasoning as the controller disconnect watchdog
added on August 16.

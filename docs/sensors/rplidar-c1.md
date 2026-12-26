<p align="right"><a href="rplidar-c1.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › RPLIDAR C1 — Reference and Bring-up Plan</sub>

# RPLIDAR C1 — Reference and Bring-up Plan

> 📡 **In short:** the round scanner on top measures distances all around the car. It is mounted and reports good health; this page holds the confirmed facts and the eight small steps to make it useful.
>
> <img src="../assets/sensors-view.en.svg" alt="From above: the front sensor sees a wall but misses a chair leg to the side; the scanner sees all around but misses a cable on the floor" width="100%">

**Status**: written 2026-09-11, after the first bring-up session. This document
holds what is established about the C1 on this rover and the ordered plan for what
comes next. The session record is the
[journal](../journal/2026-09-10-rplidar-c1-bringup.md).

> [!IMPORTANT]
> **Next session starts at [§6 Step 1](#step-1).** Every step is small, has a
> done-condition, and should be finished and recorded before the next one starts.

| Item | Status |
|---|---|
| Mounted on raised plate at chassis front | ✅ Installed; rigidity and level **not yet checked** |
| Scan plane clears the upper deck | ✅ Side/front photos + no persistent returns at 100–400 mm |
| USB link, permissions, health | ✅ Verified |
| Official SDK built on the Pi | ✅ Built, `ultra_simple` runs |
| Angle convention | ✅ Measured: 0° = chassis front, clockwise |
| 0° versus the driven forward direction | ⏳ Not checked |
| Ranging | ⚠️ Spot-checked at two distances, within ≈ ±15 mm |
| Power margin on the Pi USB port | ⏳ Not measured |
| Own reader (no SDK) | ⏳ Not started |
| Role in the obstacle stop | ❓ Undecided |

---

## 1. Identity and link

All values below were read on the rover on 2026-09-10/11 unless marked as a
vendor figure.

| Property | Value |
|---|---|
| Model | SLAMTEC RPLIDAR C1, serial (UART) version, with USB adapter board |
| Serial number | `A20AE18DC2E699D6C89792F458A9416E` |
| Firmware | 1.02 |
| Hardware revision | 18 |
| Health status | 0 (OK) |
| USB bridge | Silicon Labs CP2102N, USB ID `10c4:ea60` |
| Device node | `/dev/ttyUSB0` (dynamic |
| Stable path | `/dev/serial/by-id/usb-Silicon_Labs_CP2102N_USB_to_UART_Bridge_Controller_98392a99457fef11bd11241cedd322a4-if00-port0` |
| Permissions | node is `root:dialout`, mode `crw-rw----`; user `andy` is in `dialout`, so no `sudo` needed |
| Serial settings | 460800 baud, 8N1 |
| SDK / SDK | `Slamtec/rplidar_sdk`, reports version 2.1.0, cloned to `~/rplidar_sdk` (outside this repository) |

The by-id name contains the **adapter board's** serial number, not the lidar's.
Replacing the adapter changes the by-id name; replacing the lidar does not.

> [!WARNING]
> **Do not reuse the STP-23L constants.** `software/lidar/rover_lidar.py` targets the
> CH9102F adapter (QinHeng `1A86:55D4`, `/dev/ttyACM0`, 230400 baud) and a 195-byte
> frame format. None of that applies to the C1.

### Vendor figures (not measured here)

Range 0.05–12 m; 5 kHz sample rate; scan frequency 8–12 Hz, typically 10 Hz;
angular resolution 0.72° at 10 Hz; 5 V DC supply, about 230 mA typical at 10 Hz;
3.3 V TTL UART; closed-loop motor speed control inside the unit, so there is no
motor-control pin; XH2.54 5-pin connector. A retailer listing gives ±30 mm accuracy;
this has not been checked against the Slamtec datasheet.

---

## 2. Geometry

### Angle convention (measured)

Viewed from above, with "front" meaning the end of the chassis where the C1 plate
overhangs — the same end as the STP-23L mount documented as forward-facing on
2026-08-22:

```text
                 0°  (front)
                      ↑
   270° (left) ←  C1  → 90° (right)
                      ↓
               180°  (rear, Pi end)
```

- **0° points toward the chassis front.** A book 20 cm ahead produced returns
  from ≈333° to ≈32°, centred near 0°; removing only the book removed them.
- **Angles increase clockwise.** A book on the left produced returns at 230–270°,
  centred near 250° (left and slightly rearward, matching its photographed position).
- Many robotics conventions (including ROS `LaserScan`) use counter-clockwise-positive
  angles. Any conversion is deferred until there is code that needs it.

> [!NOTE]
> "Front" here is a chassis end, not yet a verified driving direction. That check
> is [§6 Step 3](#step-3).

### Not yet measured

- Horizontal offset from the C1 rotation centre to the front edge of the chassis,
  and to the chassis centreline.
- Scan-plane height above the floor. The plane sits above the upper deck, so
  anything lower than it — floor cables, feet, low boxes — will not appear.
- Whether the raised plate is level and rigid.

---

## 3. Ranging spot checks

Perpendicular book target in front of the rover. Readings are the nearest
populated 10 mm bin in a narrow sector around 0°. Tape distance = cylinder radius
+ gap from cylinder wall to book face.

| Tape | Sector | Populated bins (count) | Error |
|---:|---|---|---:|
| 325 mm | 340°–20° | 330 (507), 340 (210), 350 (136), 360 (33) | +5 to +14 mm |
| 665 mm | 355°–5° | 650 (97), 660 (182), 670 (6) | −15 to +4 mm |

A third capture with the book on the left (nearest bin 310 mm) is excluded as a
reference: the book was blown over before the tape measurement was taken.

**What this supports:** agreement within roughly ±15 mm at two distances, and no
sign that error grows with distance. **What it does not support:** separating a
fixed offset from a scale error — two points, 10 mm bins, and a tape method with a
few millimetres of uncertainty cannot do that. See [§6 Step 4](#step-4).

---

## 4. How to reproduce

Run on the Pi, in the VS Code **Remote-SSH** terminal (bottom-left shows
`SSH: raspberrypi.local`; open with **View → Terminal** or **Ctrl + `**).
Motor power can stay off — nothing here touches GPIO.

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

Notes from the first session

- Do not let the output scroll in the VS Code terminal: it keeps only the most
  recent lines, and at ~5000 lines per second the header is gone within a second.
  Always redirect to a file.
- The first line of every revolution starts with `S`, which shifts the awk fields
  by one, so that line is silently dropped by the commands above. Harmless for
  sector counts; a real parser must handle it.
- Change **one** thing between a control capture and a test capture, and take them
  back to back. See
  [`docs/journal/pitfalls/c1-baseline-drifted-between-captures.md`](../journal/pitfalls/c1-baseline-drifted-between-captures.md).
- Counts from captures of different lengths are not comparable. Normalise: a
  fully occupied 10° sector holds about 10/360 ≈ 2.8% of all lines.

---

<a id="open-decisions"></a>

## 5. Open decisions

These are recorded, not decided.

1. **What happens to the STP-23L.** During this session its CH9102F adapter stayed
   on the upper deck but was not connected by USB (it did not appear in `lsusb`).
   Keep it as a narrow forward check, or retire it?
2. **Which sensor feeds the Phase 1 obstacle stop.** The C1 covers a full plane
   instead of a 2 mm needle, but its own characterization (offsets, sector choice,
   stale-data behavior) has not been done.
3. **The servo-sweep item** in the roadmap and BOM predates the C1. Whether it is
   dropped has not been decided.
4. **Language for the own reader.** Python first (pyserial is already a dependency),
   then C++ as a deliberate exercise — or C++ from the start.

---

## 6. Plan

Each step: what to do, where, and when it counts as done. Record the result in the
journal or this document before moving on.

<a id="step-1"></a>

### Step 1 — Mechanical checks (no power)

- Press the outer edge of the raised plate: does it flex or wobble?
- Put a phone level app on top of the C1: how far off level?
- Confirm whether the clear protective cap on top of the C1 has been removed
  (the 2026-09-11 top-view photo shows the top without it).
- Remove the loose screw seen on the lower deck near the driver terminals.
- Secure the C1 cable and its adapter board clear of the wheels.

**Done when:** the plate is rigid (add an outer standoff if not), level is recorded
in degrees, and nothing loose remains.

<a id="step-2"></a>

### Step 2 — Measure the geometry

With a tape, from the C1 rotation centre: distance to the chassis front edge,
distance to the chassis centreline, and scan-window height above the floor.

**Done when:** three numbers in millimetres are written into `hardware/README.md`.

<a id="step-3"></a>

### Step 3 — Confirm that 0° is the driven forward direction

Wheels lifted, motor power on, run `python3 software/driving/test_all_motors.py` from the
repository root and watch which way the wheels turn during the forward segment.

**Done when:** it is recorded whether "rover forward" moves toward the C1 end.

<a id="step-4"></a>

### Step 4 — A proper ranging check

Same book-in-front method, but: at least three distances (for example 300, 500 and
1000 mm — use the floor if the desk is too short), three captures each, and report
the **median** of points within ±3° of 0° instead of 10 mm bins.

**Done when:** a table of tape vs median exists, and it is stated whether the error
looks like a fixed offset, a scale error, or neither.

<a id="step-5"></a>

### Step 5 — Power margin

The Pi runs from a USB power bank, and the C1 draws from a Pi USB port. Start a
2–3 minute capture, and in a **second** terminal (click **+** in the terminal panel)
run `vcgencmd get_throttled` a few times.

**Done when:** the value is recorded; `throttled=0x0` means no under-voltage was
flagged.

<a id="step-6"></a>

### Step 6 — Find the port by identity

Write a short Python check that finds the C1 adapter by USB VID/PID (`10c4:ea60`)
instead of assuming `/dev/ttyUSB0` — the same idea as the STP-23L port discovery,
and the same problem as the DualSense `eventX` path.

**Done when:** it prints the right device after unplugging and replugging into a
different USB port.

<a id="step-7"></a>

### Step 7 — First own reader

Using the Slamtec serial protocol document (not the SDK source), request a standard
scan, parse the response descriptor and the per-sample records, and print one
revolution. Compare against `ultra_simple` on the same, unchanged scene.

**Done when:** both tools agree on the book test from Step 4, and the script lives in
`software/lidar/` with the repository's teaching-comment style.

<a id="step-8"></a>

### Step 8 — Sector minimum, still no motors

From each revolution, report the minimum valid distance in a front sector, and
detect when revolutions stop arriving (a stale-data timeout). This is the input an
obstacle stop would use — but no motor is commanded yet.

**Done when:** unplugging the USB cable mid-run is detected and reported within a
stated timeout.

### After Step 8

Return to the Phase 1 obstacle-stop items in [`roadmap.md`](../roadmap.md) — braking
distance at 30% PWM first — with decision 2 in §5 made. Rewriting the Step 7 reader
in C++ can run in parallel as a learning exercise.

### Housekeeping

- `~/c1_object.txt` on the Pi is ~918,000 lines (a 3-minute capture). Its summary is
  in the journal; delete it once no longer needed.
- Raw captures that are worth keeping go under `data/raw/` (gitignored).

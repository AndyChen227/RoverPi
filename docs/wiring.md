# Wiring / 接线

## Verified control map / 已验证控制映射

The six signal rows were physically verified on August 10, 2026. GPIO numbers are
BCM numbers. The driver's control header is 2 × 5 and **all ten pins are wired**:
each row carries one channel's `V`, `P`, `A`, `B` and `G`.

| Driver label | BCM GPIO | Raspberry Pi physical pin | Function | Status |
|---|---:|---:|---|---|
| V (lower row) | — | 17 | Channel 1 control-side logic supply, 3.3 V | Installed; rail not measured |
| P1 / PWM1 | 12 | 32 | Channel 1 speed, left side | Verified |
| A1 / INA1 | 23 | 16 | Channel 1 direction A | Verified |
| B1 / INB1 | 24 | 18 | Channel 1 direction B | Verified |
| G (lower row) | Ground | 34 | Channel 1 control-signal reference | Installed and used in verified tests |
| V (upper row) | — | 1 | Channel 2 control-side logic supply, 3.3 V | Installed; rail not measured |
| P2 / PWM2 | 13 | 33 | Channel 2 speed, right side | Verified |
| A2 / INA2 | 5 | 29 | Channel 2 direction A | Verified |
| B2 / INB2 | 6 | 31 | Channel 2 direction B | Verified |
| G (upper row) | Ground | 39 | Channel 2 control-signal reference | Installed and used in verified tests |

`V` is an **input** to the driver: it powers the control side of the board's
electrical isolation. It is fed from the Pi's two 3.3 V pins, not from the 5 V
pins, and not from the motor supply.

> [!NOTE]
> **Corrected 2026-09-12.** From August 10 until this date, this table listed
> seven wires — the six signals and a single ground at pin 39. The four `V` and
> `G` rows were simply never recorded. The six signal rows are unchanged and
> still match [`tests/rover_pins.py`](../tests/rover_pins.py); the four added
> rows come from the record of the session that plugged them, not from a fresh
> measurement, and the 3.3 V rail has not been checked with a meter. The
> August 7–8 devlog listed "verify the driver logic voltage and
> signal-ground/reference requirements" as a next step, and it was never closed.
>
> **2026-09-12 更正。** 从 8 月 10 日到今天，本表只列了 7 根线——6 根信号加
> 39 号针的一根地，4 根 `V` 与 `G` 从来没有被记录。6 根信号行未改动，仍与
> [`tests/rover_pins.py`](../tests/rover_pins.py) 一致；新增的 4 行来自当初插线
> 那次的记录，不是重新测量的结果，3.3 V 供电也尚未用万用表确认。8 月 7–8 日的
> 日志把"确认驱动板逻辑电平与信号地要求"列为待办，这一条一直没有收尾。

### Direction truth table / 方向真值表

| Rover command | INA1 | INB1 | INA2 | INB2 | Verification |
|---|---|---|---|---|---|
| Stop | off | off | off | off | Verified |
| Forward | off | on | on | off | Verified |
| Backward | on | off | off | on | Verified |
| Spin left | on | off | on | off | Verified |
| Spin right | off | on | off | on | Verified |

Because the left and right motors face opposite directions, their rover-forward input polarities are opposite. Do not replace this table with a generic software `forward` assumption.

左右电机在底盘上的安装方向相反，因此“小车前进”所需的两侧输入极性也相反。左侧前进为 `INA1 off / INB1 on`，右侧前进为 `INA2 on / INB2 off`。不要用通用库中的函数名称替代已实测的电平组合。

## Power boundaries / 电源边界

- The 3S LiPo supplies the motor driver through the protected motor-power path.
- The Raspberry Pi 5 uses a dedicated USB power bank.
- Never bridge the positive rails or connect the 11.1 V LiPo directly to the Pi.
- The control-signal ground/reference must remain consistent with the verified wiring.
- Inspect polarity, exposed conductors, strain relief, and the accessible main switch before testing.

3S LiPo 只为电机侧供电，Raspberry Pi 5 使用独立 USB 充电宝。禁止连接两路正极母线，也禁止把 11.1 V 直接送入树莓派。每次测试前检查极性、裸露导体、线缆固定和总电源开关。

## Validation boundary / 验证边界

All five rows above have now passed low-speed physical tests at 30% PWM. Forward, backward, and stop were verified on August 10, 2026; spin left and spin right were verified in a driving session after that date.

Two separate things had to be confirmed for the turn rows. The first is the *pin combination*: with those four direction inputs, the rover spins in the stated direction — verified in the post–August 10 driving session. The second is *which stick region requests a turn*, which changed on August 16 when absolute horizontal priority was replaced by the dominant-axis rule. That was verified the same day, on the ground. Both halves are now confirmed. See [`tests/README.md`](../tests/README.md).

上表五行的引脚组合均已在 30% PWM 下实测通过。前进、后退、停止于 2026 年 8 月 10 日验证，原地左右转在其后的一次驾驶中验证。

转向行需要分两件事确认。一是**引脚组合**——这四个方向输入确实让小车按预期原地转，已在 8 月 10 日之后的驾驶中验证。二是**摇杆的哪个区域触发转向**，8 月 16 日从"水平轴绝对优先"改为"主导轴优先"，并于当天在地面上验证。两部分现均已确认。

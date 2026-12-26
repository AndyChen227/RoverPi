<p align="right"><a href="control-wiring-recorded-as-seven-wires.zh.md"><img src="../../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../../README.md) › [🧭 Docs](../../README.md) › [📅 Journal](../README.md) › [🐛 Pitfalls](README.md) › A ten-pin connector recorded as seven wires</sub>

# A ten-pin connector recorded as seven wires

> 🧵 **It looked like:** The wiring table seemed complete.<br>
> 💡 **It was:** Ten wires were recorded as seven.

| Date | Part | Cost |
| --- | --- | --- |
| September 12, 2026 | Raspberry Pi → motor driver control wiring | a month of incomplete records, a published README that told the reader to plug in seven wires, and a recovery that depended on a record kept outside this repository |

## What happened

`docs/wiring.md` has listed the control wiring since August 10, 2026 as seven
wires: six signals and one ground at pin 39. On September 11 that table was
expanded into a bilingual README section — still seven wires, now with a
step saying "count exactly seven wires" and "nothing on the power pins".

The next day the control wires were unplugged for an inspection. The driver's
control header is **2 × 5, and all ten pins are wired**: each row carries one
channel's `V`, `P`, `A`, `B` and `G`. Four wires — two 3.3 V logic supplies and
two grounds — had never been written down anywhere in this repository.

They were recovered from the record of the session that originally plugged them,
kept in a different tool. Had that record not existed, the only remaining routes
would have been the vendor's documentation or a meter.

## Why it survived a month, and an audit

**Every wire the software names was recorded. Only the wires it cannot see went
missing.** `tests/rover_pins.py` refers to six pins, and those six were in the
table. `V` and `G` appear in no source file, so no code review, no refactor and
no doc pass ever had a reason to mention them.

The August 18 repository audit compared the documentation against *what the
rover had done*, and the rover drove correctly, so nothing contradicted the
seven-wire table. **A wiring document that produces a working rover is not
thereby a correct wiring document** — the rover was already plugged in, so it
never exercised the document.

The August 7–8 devlog listed "verify the driver logic voltage and
signal-ground/reference requirements" as a next step. It was never done and
never moved into the roadmap, so it left no open checkbox anywhere. A to-do that
lives only in a dated log is not tracked; the log is a record of a day, and
nobody re-reads it looking for unfinished work.

## The rules

1. **Record a connector, not a signal list.** Count the pins on the physical
   connector and account for every one of them, including supply and ground.
   The question "how many pins does this header have, and is each one in the
   table?" would have caught this in one minute, any day for a month.
2. **An unfinished item in a devlog is lost.** If it must happen, it belongs in
   the roadmap where it stays visible as an open box.
3. **Test a wiring document by the task it exists for:** could someone rebuild
   the connection from zero using only this file? That question was never asked
   until the wires were already out.
4. **Working is not the same as documented.** This project's rule is to record
   what physically happened; a month of correct driving says the *rover* is
   right, not that the *record* is.

## Still open

The 3.3 V rail carrying `V` has not been checked with a meter, and the driver's
control-side supply specification was not found in this repository or on the
vendor's product page. The four added rows are recorded history, not a
measurement — see the correction note in
[`hardware/wiring.md`](../../../hardware/wiring.md).

## Related

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  and [`tilt-error-was-aim-point-error.md`](tilt-error-was-aim-point-error.md)
  are the same failure in the other direction: a record that said more than the
  evidence supported. This one said less. Both are the record and the machine
  being allowed to drift apart.

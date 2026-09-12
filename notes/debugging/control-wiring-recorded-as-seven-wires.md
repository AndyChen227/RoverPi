# A ten-pin connector recorded as seven wires

# 十个针的接口，被记成了七根线

**Date / 日期**: September 12, 2026
**Subsystem / 子系统**: Raspberry Pi → motor driver control wiring
**Cost / 代价**: a month of incomplete records, a published README that told the
reader to plug in seven wires, and a recovery that depended on a record kept
outside this repository

---

## 🇬🇧 English

### What happened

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

### Why it survived a month, and an audit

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

### The rules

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

### Still open

The 3.3 V rail carrying `V` has not been checked with a meter, and the driver's
control-side supply specification was not found in this repository or on the
vendor's product page. The four added rows are recorded history, not a
measurement — see the correction note in
[`docs/wiring.md`](../../docs/wiring.md).

### Related

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  and [`tilt-error-was-aim-point-error.md`](tilt-error-was-aim-point-error.md)
  are the same failure in the other direction: a record that said more than the
  evidence supported. This one said less. Both are the record and the machine
  being allowed to drift apart.

---

## 🇨🇳 中文

### 发生了什么

从 2026 年 8 月 10 日起，`docs/wiring.md` 一直把控制接线记成 7 根：6 根信号加
39 号针的 1 根地。9 月 11 日这张表被扩写成 README 里的中英双语章节——仍然是 7 根，
而且新增了一句"数一数正好 7 根"和"电源针上不接线"。

第二天，控制线因为检查被全部拔下。驱动板的控制接口是 **2 × 5，10 个针全部接线**：
每一排是一个通道的 `V`、`P`、`A`、`B`、`G`。其中 4 根——两根 3.3 V 逻辑供电和两根
地——在本仓库里从来没有出现过。

它们是从当初插线那次的记录里找回来的，而那份记录保存在另一个工具里。如果没有它，
剩下的办法只有厂商资料或者万用表。

### 它为什么能活过一个月，还活过一次校对

**凡是软件叫得出名字的线，都被记下来了；只有软件看不见的线丢了。**
`tests/rover_pins.py` 引用 6 个引脚，这 6 个都在表里。`V` 和 `G` 不出现在任何源文件
里，所以任何一次代码复查、重构或文档整理，都没有理由提到它们。

8 月 18 日那次仓库校对，比对的是文档与**小车实际做过的事**，而小车开得好好的，
没有任何东西与"7 根"这张表矛盾。**能让小车跑起来的接线文档，不等于正确的接线文档**
——线当时已经插着，文档从来没有被真正使用过。

8 月 7–8 日的日志把"确认驱动板逻辑电平与信号地要求"列为下一步。这件事没有做，
也没有进路线图，于是任何地方都没有留下一个未勾选的方框。**只写在某一天日志里的待办
等于没有被跟踪**——日志是那一天的记录，没有人会回头翻它找没做完的事。

### 规则

1. **记的是接口，不是信号清单。** 数一数实体接口有几个针，逐个对上，包括供电和地。
   "这个排针有几个针？每个都在表里吗？"——这一个问题在过去一个月的任何一天问出来，
   一分钟就能发现问题。
2. **日志里没做完的事会丢。** 真要做，就放进路线图，在那儿它是一个看得见的空方框。
3. **用接线文档存在的目的来检验它：** 别人能不能只靠这个文件从零把线插回去？
   在线被拔下来之前，没有人问过这个问题。
4. **"能用"不等于"记对了"。** 本项目的规矩是记录物理上真正发生的事；开了一个月没出问题，
   说明**车**是对的，不说明**记录**是对的。

### 仍然挂着

`V` 所在的 3.3 V 供电没有用万用表确认过，驱动板控制侧的供电规格在本仓库和厂商商品页上
都没有找到。新增的 4 行是历史记录，不是测量结果——见
[`docs/wiring.md`](../../docs/wiring.md) 里的更正说明。

### 相关

- [`lidar-reftof-mistaken-for-distance.md`](lidar-reftof-mistaken-for-distance.md)
  和 [`tilt-error-was-aim-point-error.md`](tilt-error-was-aim-point-error.md)
  是同一类错误的另一个方向：记录写得比证据更多。这一次是写得比事实更少。
  两者都是记录与机器之间被允许产生了漂移。
